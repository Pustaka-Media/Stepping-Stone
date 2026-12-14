<h1>Refactoring: Code Smell dan Teknik</h1>

<h2>Daftar Bab Buku 25</h2>

<p><strong>Batas Cakupan:</strong> Refactoring (code smell: long method, god class, duplicate code; teknik: extract method, rename, move; aplikasi: maintainability, tech debt); aplikasi di industri. TIDAK membahas clean code dasar (dibahas di Buku 22)</p>

<details>
<summary><h2>Bab 1: Peta dan kedudukan bahasan: refactoring: Code Smell dan Teknik</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Refactoring: Code Smell dan Teknik" (Bidang Ilmu Komputer, cabang Pemrograman dan Bahasa Pemrograman, kelompok Pola Desain dan Kode Bersih). Isi bab bergerak melalui besaran penentu dan hubungan dasar peta dan kedudukan bahasan buku ini; Mekanisme peta dan kedudukan bahasan buku ini langkah demi langkah; Bukti, data, dan contoh pendukung peta dan kedudukan bahasan buku ini; Penerapan peta dan kedudukan bahasan buku ini pada kasus nyata. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan peta dan kedudukan bahasan: refactoring: Code Smell dan Teknik sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar peta dan kedudukan bahasan buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: refactoring: Code Smell dan Teknik. Pada akhir subbab, pembaca sanggup membedakan peta dari kedudukan bahasan buku ini dan memilih pendekatan yang tepat untuk masing-masing di dalam peta dan kedudukan bahasan: refactoring: Code Smell dan Teknik.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam peta dan kedudukan bahasan: refactoring: Code Smell dan Teknik</li>
    <li>Pokok hubungan dasar peta pada subbab ini</li>
    <li>Pokok kedudukan bahasan buku ini pada subbab ini</li>
    <li>Kerangka: PEP 8 adalah konvensi gaya Python; dimensi hitung terkait: S pada SOLID: satu alasan untuk berubah</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah peta dan kedudukan bahasan buku ini, dibaca persis dalam pakem kelompok Pola Desain dan Kode Bersih: PEP 8 adalah konvensi gaya Python. Pembaca dikenalkan pada kosakata pokoknya — peta; kedudukan bahasan buku ini — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di peta dan kedudukan bahasan: refactoring: Code Smell dan Teknik, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: fungsi yang perlu kata dan saat dijelaskan sudah terlalu besar. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks peta dan kedudukan bahasan buku ini.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada peta dan kedudukan bahasan buku ini, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang peta dan kedudukan bahasan: refactoring: Code Smell dan Teknik yang memuat peta: diketahui dan ditanyakan ditulis lebih dulu, pakem S pada SOLID: satu alasan untuk berubah diterapkan pada peta dan kedudukan bahasan buku ini baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada peta diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada peta dan kedudukan bahasan buku ini, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam peta dan kedudukan bahasan: refactoring: Code Smell dan Teknik. Ruang subbab berikutnya ("Mekanisme peta dan kedudukan bahasan buku ini langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, peta dan kedudukan bahasan buku ini meletakkan bekal bagi seluruh rangkaian peta dan kedudukan bahasan: refactoring: Code Smell dan Teknik. Ke depan, hasilnya diteruskan ke "Mekanisme peta dan kedudukan bahasan buku ini langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Pemrograman dan Bahasa Pemrograman, pokok ini bertumpu pada pakem angka ajaib diganti konstanta bernama dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada peta dan kedudukan bahasan buku ini ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (fungsi yang perlu kata dan saat dijelaskan sudah terlalu besar); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>B. Mekanisme peta dan kedudukan bahasan buku ini langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: refactoring: Code Smell dan Teknik. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai peta — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme peta dalam peta dan kedudukan bahasan: refactoring: Code Smell dan Teknik</li>
    <li>Pokok kedudukan bahasan buku ini langkah demi langkah pada subbab ini</li>
    <li>Kerangka: fungsi yang perlu kata dan saat dijelaskan sudah terlalu besar; kerangka kerja terkait: S pada SOLID: satu alasan untuk berubah</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah peta dan kedudukan bahasan buku ini, dibaca persis dalam pakem kelompok Pola Desain dan Kode Bersih: kode baik: mudah dibaca, dipelihara, diperluas. Unsur istilah yang menyusunnya (peta; kedudukan bahasan buku ini) diurai lebih dulu, sebab kekeliruan pada peta dan kedudukan bahasan: refactoring: Code Smell dan Teknik umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: angka ajaib diganti konstanta bernama. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks peta dan kedudukan bahasan buku ini.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada peta dan kedudukan bahasan buku ini, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang peta dan kedudukan bahasan: refactoring: Code Smell dan Teknik yang memuat peta: diketahui dan ditanyakan ditulis lebih dulu, pakem S pada SOLID: satu alasan untuk berubah diterapkan pada peta dan kedudukan bahasan buku ini baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada peta diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada peta dan kedudukan bahasan buku ini, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam peta dan kedudukan bahasan: refactoring: Code Smell dan Teknik. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar peta dan kedudukan bahasan buku ini") dan subbab berikutnya ("Bukti, data, dan contoh pendukung peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar peta dan kedudukan bahasan buku ini" sebagai bekal masuk; tanpa bekal itu, peta dan kedudukan bahasan buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung peta dan kedudukan bahasan buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Pemrograman dan Bahasa Pemrograman, pokok ini bertumpu pada pakem fungsi yang perlu kata dan saat dijelaskan sudah terlalu besar dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada peta dan kedudukan bahasan buku ini ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (angka ajaib diganti konstanta bernama); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>C. Bukti, data, dan contoh pendukung peta dan kedudukan bahasan buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: refactoring: Code Smell dan Teknik. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil peta dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam peta dan kedudukan bahasan: refactoring: Code Smell dan Teknik</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung peta pada subbab ini</li>
    <li>Kerangka: fungsi yang perlu kata dan saat dijelaskan sudah terlalu besar; dimensi hitung terkait: komentar hanya menjelaskan mengapa, bukan apa</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: peta dan kedudukan bahasan buku ini dipahami mengikuti pakem kelompok Pola Desain dan Kode Bersih — angka ajaib diganti konstanta bernama. Pembaca dikenalkan pada kosakata pokoknya — peta; kedudukan bahasan buku ini — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di peta dan kedudukan bahasan: refactoring: Code Smell dan Teknik, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada peta dan kedudukan bahasan buku ini bertumpu pada pakem kelompok ini: fungsi yang perlu kata dan saat dijelaskan sudah terlalu besar. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal peta dan kedudukan bahasan buku ini dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi peta dan kedudukan bahasan: refactoring: Code Smell dan Teknik diambil kasus yang memuat peta, lalu peta dan kedudukan bahasan buku ini dikerjakan mengikuti pakem PEP 8 adalah konvensi gaya Python sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data peta dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga peta dan kedudukan bahasan buku ini harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam peta dan kedudukan bahasan: refactoring: Code Smell dan Teknik. Ruang subbab sebelumnya ("Mekanisme peta dan kedudukan bahasan buku ini langkah demi langkah") dan subbab berikutnya ("Penerapan peta dan kedudukan bahasan buku ini pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme peta dan kedudukan bahasan buku ini langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, peta dan kedudukan bahasan buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan peta dan kedudukan bahasan buku ini pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Pemrograman dan Bahasa Pemrograman, subbab ini menempati simpul yang menghubungkan peta dan kedudukan bahasan: refactoring: Code Smell dan Teknik dengan pakem komentar hanya menjelaskan mengapa, bukan apa; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>D. Penerapan peta dan kedudukan bahasan buku ini pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: refactoring: Code Smell dan Teknik. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai peta — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan peta dalam peta dan kedudukan bahasan: refactoring: Code Smell dan Teknik</li>
    <li>Pokok kedudukan bahasan buku ini pada kasus nyata pada subbab ini</li>
    <li>Kerangka: komentar hanya menjelaskan mengapa, bukan apa; dimensi hitung terkait: angka ajaib diganti konstanta bernama</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti peta dan kedudukan bahasan buku ini sebagaimana dirumuskan pakem kelompok Pola Desain dan Kode Bersih: PEP 8 adalah konvensi gaya Python. Istilah penyusunnya — peta; kedudukan bahasan buku ini — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam peta dan kedudukan bahasan: refactoring: Code Smell dan Teknik. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur peta dan kedudukan bahasan buku ini diringkas oleh pakem kelompok berikut: fungsi yang perlu kata dan saat dijelaskan sudah terlalu besar. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi peta dan kedudukan bahasan buku ini pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus peta dari awal sampai akhir: rumusan soal, penerapan pakem S pada SOLID: satu alasan untuk berubah pada peta dan kedudukan bahasan buku ini, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data peta yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang peta dan kedudukan bahasan buku ini dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam peta dan kedudukan bahasan: refactoring: Code Smell dan Teknik. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung peta dan kedudukan bahasan buku ini") dan subbab berikutnya ("Batas keabsahan dan kegagalan model peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung peta dan kedudukan bahasan buku ini" sebagai bekal masuk; tanpa bekal itu, peta dan kedudukan bahasan buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model peta dan kedudukan bahasan buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Pemrograman dan Bahasa Pemrograman ditopang oleh pakem komentar hanya menjelaskan mengapa, bukan apa; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil peta dan kedudukan bahasan buku ini sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada peta dan kedudukan bahasan buku ini rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam peta dan kedudukan bahasan: refactoring: Code Smell dan Teknik. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem fungsi yang perlu kata dan saat dijelaskan sudah terlalu besar, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>E. Batas keabsahan dan kegagalan model peta dan kedudukan bahasan buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: refactoring: Code Smell dan Teknik. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai peta — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam peta dan kedudukan bahasan: refactoring: Code Smell dan Teknik</li>
    <li>Pokok kegagalan model peta pada subbab ini</li>
    <li>Pokok kedudukan bahasan buku ini pada subbab ini</li>
    <li>Kerangka: S pada SOLID: satu alasan untuk berubah; kerangka kerja terkait: angka ajaib diganti konstanta bernama</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti peta dan kedudukan bahasan buku ini sebagaimana dirumuskan pakem kelompok Pola Desain dan Kode Bersih: S pada SOLID: satu alasan untuk berubah. Unsur istilah yang menyusunnya (peta; kedudukan bahasan buku ini) diurai lebih dulu, sebab kekeliruan pada peta dan kedudukan bahasan: refactoring: Code Smell dan Teknik umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur peta dan kedudukan bahasan buku ini diringkas oleh pakem kelompok berikut: PEP 8 adalah konvensi gaya Python. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi peta dan kedudukan bahasan buku ini pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus peta dari awal sampai akhir: rumusan soal, penerapan pakem kode baik: mudah dibaca, dipelihara, diperluas pada peta dan kedudukan bahasan buku ini, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data peta yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang peta dan kedudukan bahasan buku ini dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam peta dan kedudukan bahasan: refactoring: Code Smell dan Teknik. Ruang subbab sebelumnya ("Penerapan peta dan kedudukan bahasan buku ini pada kasus nyata") dan subbab berikutnya ("Sejarah singkat pemahaman tentang peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan peta dan kedudukan bahasan buku ini pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, peta dan kedudukan bahasan buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang peta dan kedudukan bahasan buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Pemrograman dan Bahasa Pemrograman ditopang oleh pakem komentar hanya menjelaskan mengapa, bukan apa; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil peta dan kedudukan bahasan buku ini sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>F. Sejarah singkat pemahaman tentang peta dan kedudukan bahasan buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: refactoring: Code Smell dan Teknik. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok peta tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang peta dalam peta dan kedudukan bahasan: refactoring: Code Smell dan Teknik</li>
    <li>Pokok kedudukan bahasan buku ini pada subbab ini</li>
    <li>Kerangka: kode baik: mudah dibaca, dipelihara, diperluas; kerangka kerja terkait: S pada SOLID: satu alasan untuk berubah</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah peta dan kedudukan bahasan buku ini, dibaca persis dalam pakem kelompok Pola Desain dan Kode Bersih: fungsi yang perlu kata dan saat dijelaskan sudah terlalu besar. Unsur istilah yang menyusunnya (peta; kedudukan bahasan buku ini) diurai lebih dulu, sebab kekeliruan pada peta dan kedudukan bahasan: refactoring: Code Smell dan Teknik umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: angka ajaib diganti konstanta bernama. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks peta dan kedudukan bahasan buku ini.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada peta dan kedudukan bahasan buku ini, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang peta dan kedudukan bahasan: refactoring: Code Smell dan Teknik yang memuat peta: diketahui dan ditanyakan ditulis lebih dulu, pakem S pada SOLID: satu alasan untuk berubah diterapkan pada peta dan kedudukan bahasan buku ini baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada peta diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada peta dan kedudukan bahasan buku ini, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam peta dan kedudukan bahasan: refactoring: Code Smell dan Teknik. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model peta dan kedudukan bahasan buku ini") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model peta dan kedudukan bahasan buku ini" sebagai bekal masuk; tanpa bekal itu, peta dan kedudukan bahasan buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan peta dan kedudukan bahasan buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Pemrograman dan Bahasa Pemrograman, pokok ini bertumpu pada pakem komentar hanya menjelaskan mengapa, bukan apa dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>G. Teknik pengukuran yang terkait dengan peta dan kedudukan bahasan buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: refactoring: Code Smell dan Teknik. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil peta dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan peta dalam peta dan kedudukan bahasan: refactoring: Code Smell dan Teknik</li>
    <li>Pokok kedudukan bahasan buku ini pada subbab ini</li>
    <li>Kerangka: komentar hanya menjelaskan mengapa, bukan apa; kerangka kerja terkait: kode baik: mudah dibaca, dipelihara, diperluas</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti peta dan kedudukan bahasan buku ini sebagaimana dirumuskan pakem kelompok Pola Desain dan Kode Bersih: komentar hanya menjelaskan mengapa, bukan apa. Unsur istilah yang menyusunnya (peta; kedudukan bahasan buku ini) diurai lebih dulu, sebab kekeliruan pada peta dan kedudukan bahasan: refactoring: Code Smell dan Teknik umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur peta dan kedudukan bahasan buku ini diringkas oleh pakem kelompok berikut: S pada SOLID: satu alasan untuk berubah. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi peta dan kedudukan bahasan buku ini pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus peta dari awal sampai akhir: rumusan soal, penerapan pakem angka ajaib diganti konstanta bernama pada peta dan kedudukan bahasan buku ini, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data peta yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang peta dan kedudukan bahasan buku ini dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam peta dan kedudukan bahasan: refactoring: Code Smell dan Teknik. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang peta dan kedudukan bahasan buku ini" sebagai bekal masuk; tanpa bekal itu, peta dan kedudukan bahasan buku ini kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal peta dan kedudukan bahasan: refactoring: Code Smell dan Teknik untuk dipakai pada bab berikutnya, "Teknik analisis terkait aplikasi: maintainability, tech debt)". Kedudukan subbab ini pada cabang Pemrograman dan Bahasa Pemrograman ditopang oleh pakem kode baik: mudah dibaca, dipelihara, diperluas; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil peta dan kedudukan bahasan buku ini sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada peta dan kedudukan bahasan buku ini rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam peta dan kedudukan bahasan: refactoring: Code Smell dan Teknik. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem S pada SOLID: satu alasan untuk berubah, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

</details>

<details>
<summary><h2>Bab 2: Teknik analisis terkait aplikasi: maintainability, tech debt)</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Refactoring: Code Smell dan Teknik" (Bidang Ilmu Komputer, cabang Pemrograman dan Bahasa Pemrograman, kelompok Pola Desain dan Kode Bersih). Isi bab bergerak melalui pengertian aplikasi: maintainability, tech debt) dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar aplikasi: maintainability, tech debt); Batas keabsahan dan kegagalan model aplikasi: maintainability, tech debt); Salah tafsir yang lazim mengenai aplikasi: maintainability, tech debt). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan teknik analisis terkait aplikasi: maintainability, tech debt) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian aplikasi: maintainability, tech debt) dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi: maintainability, tech debt) secara tepat dalam rangkaian teknik analisis terkait aplikasi: maintainability, tech debt). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai aplikasi: maintainability — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian aplikasi: maintainability dalam teknik analisis terkait aplikasi: maintainability, tech debt)</li>
    <li>Pokok tech debt) pada subbab ini</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: angka ajaib diganti konstanta bernama; kerangka kerja terkait: S pada SOLID: satu alasan untuk berubah</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi: maintainability, tech debt) dipahami mengikuti pakem kelompok Pola Desain dan Kode Bersih — PEP 8 adalah konvensi gaya Python. Pembaca dikenalkan pada kosakata pokoknya — aplikasi: maintainability; tech debt) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di teknik analisis terkait aplikasi: maintainability, tech debt), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi: maintainability, tech debt) bertumpu pada pakem kelompok ini: kode baik: mudah dibaca, dipelihara, diperluas. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi: maintainability, tech debt) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi teknik analisis terkait aplikasi: maintainability, tech debt) diambil kasus yang memuat aplikasi: maintainability, lalu aplikasi: maintainability, tech debt) dikerjakan mengikuti pakem angka ajaib diganti konstanta bernama sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi: maintainability dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi: maintainability, tech debt) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini teknik analisis terkait aplikasi: maintainability, tech debt) dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar aplikasi: maintainability, tech debt)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, aplikasi: maintainability, tech debt) meletakkan bekal bagi seluruh rangkaian teknik analisis terkait aplikasi: maintainability, tech debt). Ke depan, hasilnya diteruskan ke "Besaran penentu dan hubungan dasar aplikasi: maintainability, tech debt)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Pemrograman dan Bahasa Pemrograman, subbab ini menempati simpul yang menghubungkan teknik analisis terkait aplikasi: maintainability, tech debt) dengan pakem komentar hanya menjelaskan mengapa, bukan apa; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar aplikasi: maintainability, tech debt)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi: maintainability, tech debt) secara tepat dalam rangkaian teknik analisis terkait aplikasi: maintainability, tech debt). Pada akhir subbab, pembaca sanggup membedakan aplikasi: maintainability dari tech debt) dan memilih pendekatan yang tepat untuk masing-masing di dalam teknik analisis terkait aplikasi: maintainability, tech debt).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam teknik analisis terkait aplikasi: maintainability, tech debt)</li>
    <li>Pokok hubungan dasar aplikasi: maintainability pada subbab ini</li>
    <li>Pokok tech debt) pada subbab ini</li>
    <li>Kerangka: angka ajaib diganti konstanta bernama; dimensi hitung terkait: komentar hanya menjelaskan mengapa, bukan apa</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aplikasi: maintainability, tech debt) sebagaimana dirumuskan pakem kelompok Pola Desain dan Kode Bersih: PEP 8 adalah konvensi gaya Python. Unsur istilah yang menyusunnya (aplikasi: maintainability; tech debt)) diurai lebih dulu, sebab kekeliruan pada teknik analisis terkait aplikasi: maintainability, tech debt) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aplikasi: maintainability, tech debt) diringkas oleh pakem kelompok berikut: angka ajaib diganti konstanta bernama. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aplikasi: maintainability, tech debt) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aplikasi: maintainability dari awal sampai akhir: rumusan soal, penerapan pakem S pada SOLID: satu alasan untuk berubah pada aplikasi: maintainability, tech debt), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aplikasi: maintainability yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aplikasi: maintainability, tech debt) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam teknik analisis terkait aplikasi: maintainability, tech debt). Ruang subbab sebelumnya ("Pengertian aplikasi: maintainability, tech debt) dan kedudukannya dalam bab ini") dan subbab berikutnya ("Batas keabsahan dan kegagalan model aplikasi: maintainability, tech debt)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian aplikasi: maintainability, tech debt) dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, aplikasi: maintainability, tech debt) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model aplikasi: maintainability, tech debt)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Pemrograman dan Bahasa Pemrograman ditopang oleh pakem fungsi yang perlu kata dan saat dijelaskan sudah terlalu besar; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aplikasi: maintainability, tech debt) sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada aplikasi: maintainability, tech debt) rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam teknik analisis terkait aplikasi: maintainability, tech debt). Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem angka ajaib diganti konstanta bernama, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>C. Batas keabsahan dan kegagalan model aplikasi: maintainability, tech debt)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi: maintainability, tech debt) secara tepat dalam rangkaian teknik analisis terkait aplikasi: maintainability, tech debt). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai aplikasi: maintainability — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam teknik analisis terkait aplikasi: maintainability, tech debt)</li>
    <li>Pokok kegagalan model aplikasi: maintainability pada subbab ini</li>
    <li>Pokok tech debt) pada subbab ini</li>
    <li>Kerangka: kode baik: mudah dibaca, dipelihara, diperluas; dimensi hitung terkait: PEP 8 adalah konvensi gaya Python</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aplikasi: maintainability, tech debt) sebagaimana dirumuskan pakem kelompok Pola Desain dan Kode Bersih: PEP 8 adalah konvensi gaya Python. Unsur istilah yang menyusunnya (aplikasi: maintainability; tech debt)) diurai lebih dulu, sebab kekeliruan pada teknik analisis terkait aplikasi: maintainability, tech debt) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aplikasi: maintainability, tech debt) diringkas oleh pakem kelompok berikut: komentar hanya menjelaskan mengapa, bukan apa. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aplikasi: maintainability, tech debt) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aplikasi: maintainability dari awal sampai akhir: rumusan soal, penerapan pakem fungsi yang perlu kata dan saat dijelaskan sudah terlalu besar pada aplikasi: maintainability, tech debt), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aplikasi: maintainability yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aplikasi: maintainability, tech debt) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini teknik analisis terkait aplikasi: maintainability, tech debt) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar aplikasi: maintainability, tech debt)") dan subbab berikutnya ("Salah tafsir yang lazim mengenai aplikasi: maintainability, tech debt)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar aplikasi: maintainability, tech debt)" sebagai bekal masuk; tanpa bekal itu, aplikasi: maintainability, tech debt) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai aplikasi: maintainability, tech debt)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Pemrograman dan Bahasa Pemrograman ditopang oleh pakem kode baik: mudah dibaca, dipelihara, diperluas; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aplikasi: maintainability, tech debt) sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>D. Salah tafsir yang lazim mengenai aplikasi: maintainability, tech debt)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi: maintainability, tech debt) secara tepat dalam rangkaian teknik analisis terkait aplikasi: maintainability, tech debt). Pada akhir subbab, pembaca sanggup membedakan aplikasi: maintainability dari tech debt) dan memilih pendekatan yang tepat untuk masing-masing di dalam teknik analisis terkait aplikasi: maintainability, tech debt).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai aplikasi: maintainability dalam teknik analisis terkait aplikasi: maintainability, tech debt)</li>
    <li>Pokok tech debt) pada subbab ini</li>
    <li>Kerangka: komentar hanya menjelaskan mengapa, bukan apa; dimensi hitung terkait: PEP 8 adalah konvensi gaya Python</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aplikasi: maintainability, tech debt) sebagaimana dirumuskan pakem kelompok Pola Desain dan Kode Bersih: komentar hanya menjelaskan mengapa, bukan apa. Unsur istilah yang menyusunnya (aplikasi: maintainability; tech debt)) diurai lebih dulu, sebab kekeliruan pada teknik analisis terkait aplikasi: maintainability, tech debt) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aplikasi: maintainability, tech debt) diringkas oleh pakem kelompok berikut: PEP 8 adalah konvensi gaya Python. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aplikasi: maintainability, tech debt) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aplikasi: maintainability dari awal sampai akhir: rumusan soal, penerapan pakem angka ajaib diganti konstanta bernama pada aplikasi: maintainability, tech debt), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aplikasi: maintainability yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aplikasi: maintainability, tech debt) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam teknik analisis terkait aplikasi: maintainability, tech debt). Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model aplikasi: maintainability, tech debt)") dan subbab berikutnya ("Pertanyaan terbuka terkait aplikasi: maintainability, tech debt)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model aplikasi: maintainability, tech debt)" sebagai bekal masuk; tanpa bekal itu, aplikasi: maintainability, tech debt) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait aplikasi: maintainability, tech debt)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Pemrograman dan Bahasa Pemrograman ditopang oleh pakem kode baik: mudah dibaca, dipelihara, diperluas; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aplikasi: maintainability, tech debt) sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada aplikasi: maintainability, tech debt) rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam teknik analisis terkait aplikasi: maintainability, tech debt). Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem PEP 8 adalah konvensi gaya Python, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>E. Pertanyaan terbuka terkait aplikasi: maintainability, tech debt)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi: maintainability, tech debt) secara tepat dalam rangkaian teknik analisis terkait aplikasi: maintainability, tech debt). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok aplikasi: maintainability tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait aplikasi: maintainability dalam teknik analisis terkait aplikasi: maintainability, tech debt)</li>
    <li>Pokok tech debt) pada subbab ini</li>
    <li>Kerangka: angka ajaib diganti konstanta bernama; kerangka kerja terkait: PEP 8 adalah konvensi gaya Python</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi: maintainability, tech debt) dipahami mengikuti pakem kelompok Pola Desain dan Kode Bersih — PEP 8 adalah konvensi gaya Python. Pembaca dikenalkan pada kosakata pokoknya — aplikasi: maintainability; tech debt) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di teknik analisis terkait aplikasi: maintainability, tech debt), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi: maintainability, tech debt) bertumpu pada pakem kelompok ini: komentar hanya menjelaskan mengapa, bukan apa. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi: maintainability, tech debt) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi teknik analisis terkait aplikasi: maintainability, tech debt) diambil kasus yang memuat aplikasi: maintainability, lalu aplikasi: maintainability, tech debt) dikerjakan mengikuti pakem fungsi yang perlu kata dan saat dijelaskan sudah terlalu besar sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi: maintainability dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi: maintainability, tech debt) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam teknik analisis terkait aplikasi: maintainability, tech debt). Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai aplikasi: maintainability, tech debt)") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam aplikasi: maintainability, tech debt)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai aplikasi: maintainability, tech debt)" sebagai bekal masuk; tanpa bekal itu, aplikasi: maintainability, tech debt) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam aplikasi: maintainability, tech debt)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Pemrograman dan Bahasa Pemrograman, subbab ini menempati simpul yang menghubungkan teknik analisis terkait aplikasi: maintainability, tech debt) dengan pakem angka ajaib diganti konstanta bernama; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>F. Perbandingan dengan pendekatan lain dalam aplikasi: maintainability, tech debt)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi: maintainability, tech debt) secara tepat dalam rangkaian teknik analisis terkait aplikasi: maintainability, tech debt). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai aplikasi: maintainability — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam aplikasi: maintainability dalam teknik analisis terkait aplikasi: maintainability, tech debt)</li>
    <li>Pokok tech debt) pada subbab ini</li>
    <li>Kerangka: angka ajaib diganti konstanta bernama; dimensi hitung terkait: kode baik: mudah dibaca, dipelihara, diperluas</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi: maintainability, tech debt) dipahami mengikuti pakem kelompok Pola Desain dan Kode Bersih — S pada SOLID: satu alasan untuk berubah. Istilah penyusunnya — aplikasi: maintainability; tech debt) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam teknik analisis terkait aplikasi: maintainability, tech debt). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi: maintainability, tech debt) bertumpu pada pakem kelompok ini: komentar hanya menjelaskan mengapa, bukan apa. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi: maintainability, tech debt) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi teknik analisis terkait aplikasi: maintainability, tech debt) diambil kasus yang memuat aplikasi: maintainability, lalu aplikasi: maintainability, tech debt) dikerjakan mengikuti pakem PEP 8 adalah konvensi gaya Python sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi: maintainability dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi: maintainability, tech debt) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam teknik analisis terkait aplikasi: maintainability, tech debt). Ruang subbab sebelumnya ("Pertanyaan terbuka terkait aplikasi: maintainability, tech debt)") dan subbab berikutnya ("Sintesis sementara mengenai aplikasi: maintainability, tech debt)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait aplikasi: maintainability, tech debt)" sebagai bekal masuk; tanpa bekal itu, aplikasi: maintainability, tech debt) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai aplikasi: maintainability, tech debt)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Pemrograman dan Bahasa Pemrograman, subbab ini menempati simpul yang menghubungkan teknik analisis terkait aplikasi: maintainability, tech debt) dengan pakem angka ajaib diganti konstanta bernama; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>G. Sintesis sementara mengenai aplikasi: maintainability, tech debt)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi: maintainability, tech debt) secara tepat dalam rangkaian teknik analisis terkait aplikasi: maintainability, tech debt). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai aplikasi: maintainability — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai aplikasi: maintainability dalam teknik analisis terkait aplikasi: maintainability, tech debt)</li>
    <li>Pokok tech debt) pada subbab ini</li>
    <li>Kerangka: fungsi yang perlu kata dan saat dijelaskan sudah terlalu besar; dimensi hitung terkait: PEP 8 adalah konvensi gaya Python</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi: maintainability, tech debt) dipahami mengikuti pakem kelompok Pola Desain dan Kode Bersih — kode baik: mudah dibaca, dipelihara, diperluas. Unsur istilah yang menyusunnya (aplikasi: maintainability; tech debt)) diurai lebih dulu, sebab kekeliruan pada teknik analisis terkait aplikasi: maintainability, tech debt) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi: maintainability, tech debt) bertumpu pada pakem kelompok ini: PEP 8 adalah konvensi gaya Python. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi: maintainability, tech debt) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi teknik analisis terkait aplikasi: maintainability, tech debt) diambil kasus yang memuat aplikasi: maintainability, lalu aplikasi: maintainability, tech debt) dikerjakan mengikuti pakem komentar hanya menjelaskan mengapa, bukan apa sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi: maintainability dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi: maintainability, tech debt) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam teknik analisis terkait aplikasi: maintainability, tech debt). Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam aplikasi: maintainability, tech debt)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Perbandingan dengan pendekatan lain dalam aplikasi: maintainability, tech debt)" sebagai bekal masuk; tanpa bekal itu, aplikasi: maintainability, tech debt) kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal teknik analisis terkait aplikasi: maintainability, tech debt) untuk dipakai pada bab berikutnya, "Keterkaitan aplikasi di industri dengan bahasan lain di buku ini". Dalam susunan cabang Pemrograman dan Bahasa Pemrograman, subbab ini menempati simpul yang menghubungkan teknik analisis terkait aplikasi: maintainability, tech debt) dengan pakem fungsi yang perlu kata dan saat dijelaskan sudah terlalu besar; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 3: Keterkaitan aplikasi di industri dengan bahasan lain di buku ini</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Refactoring: Code Smell dan Teknik" (Bidang Ilmu Komputer, cabang Pemrograman dan Bahasa Pemrograman, kelompok Pola Desain dan Kode Bersih). Isi bab bergerak melalui pengertian aplikasi di industri dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar aplikasi di industri; Mekanisme aplikasi di industri langkah demi langkah; Batas keabsahan dan kegagalan model aplikasi di industri. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan keterkaitan aplikasi di industri dengan bahasan lain di buku ini sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian aplikasi di industri dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi di industri secara tepat dalam rangkaian keterkaitan aplikasi di industri dengan bahasan lain di buku ini. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai aplikasi di industri — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian aplikasi di industri dalam keterkaitan aplikasi di industri dengan bahasan lain di buku ini</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: fungsi yang perlu kata dan saat dijelaskan sudah terlalu besar; dimensi hitung terkait: angka ajaib diganti konstanta bernama</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aplikasi di industri sebagaimana dirumuskan pakem kelompok Pola Desain dan Kode Bersih: S pada SOLID: satu alasan untuk berubah. Pembaca dikenalkan pada kosakata pokoknya — aplikasi di industri — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di keterkaitan aplikasi di industri dengan bahasan lain di buku ini, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aplikasi di industri diringkas oleh pakem kelompok berikut: fungsi yang perlu kata dan saat dijelaskan sudah terlalu besar. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aplikasi di industri pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aplikasi di industri dari awal sampai akhir: rumusan soal, penerapan pakem komentar hanya menjelaskan mengapa, bukan apa pada aplikasi di industri, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aplikasi di industri yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aplikasi di industri dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam keterkaitan aplikasi di industri dengan bahasan lain di buku ini. Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar aplikasi di industri") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, aplikasi di industri meletakkan bekal bagi seluruh rangkaian keterkaitan aplikasi di industri dengan bahasan lain di buku ini. Ke depan, hasilnya diteruskan ke "Besaran penentu dan hubungan dasar aplikasi di industri", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Pemrograman dan Bahasa Pemrograman ditopang oleh pakem PEP 8 adalah konvensi gaya Python; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aplikasi di industri sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar aplikasi di industri</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi di industri secara tepat dalam rangkaian keterkaitan aplikasi di industri dengan bahasan lain di buku ini. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai aplikasi di industri — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam keterkaitan aplikasi di industri dengan bahasan lain di buku ini</li>
    <li>Pokok hubungan dasar aplikasi di industri pada subbab ini</li>
    <li>Kerangka: fungsi yang perlu kata dan saat dijelaskan sudah terlalu besar; kerangka kerja terkait: kode baik: mudah dibaca, dipelihara, diperluas</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi di industri, dibaca persis dalam pakem kelompok Pola Desain dan Kode Bersih: komentar hanya menjelaskan mengapa, bukan apa. Istilah penyusunnya — aplikasi di industri — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam keterkaitan aplikasi di industri dengan bahasan lain di buku ini. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: fungsi yang perlu kata dan saat dijelaskan sudah terlalu besar. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi di industri.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi di industri, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang keterkaitan aplikasi di industri dengan bahasan lain di buku ini yang memuat aplikasi di industri: diketahui dan ditanyakan ditulis lebih dulu, pakem angka ajaib diganti konstanta bernama diterapkan pada aplikasi di industri baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi di industri diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi di industri, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam keterkaitan aplikasi di industri dengan bahasan lain di buku ini. Ruang subbab sebelumnya ("Pengertian aplikasi di industri dan kedudukannya dalam bab ini") dan subbab berikutnya ("Mekanisme aplikasi di industri langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian aplikasi di industri dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, aplikasi di industri kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Mekanisme aplikasi di industri langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Pemrograman dan Bahasa Pemrograman, pokok ini bertumpu pada pakem S pada SOLID: satu alasan untuk berubah dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada aplikasi di industri ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (fungsi yang perlu kata dan saat dijelaskan sudah terlalu besar); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>C. Mekanisme aplikasi di industri langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi di industri secara tepat dalam rangkaian keterkaitan aplikasi di industri dengan bahasan lain di buku ini. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok aplikasi di industri tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme aplikasi di industri langkah demi langkah dalam keterkaitan aplikasi di industri dengan bahasan lain di buku ini</li>
    <li>Kerangka: S pada SOLID: satu alasan untuk berubah; kerangka kerja terkait: angka ajaib diganti konstanta bernama</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aplikasi di industri sebagaimana dirumuskan pakem kelompok Pola Desain dan Kode Bersih: kode baik: mudah dibaca, dipelihara, diperluas. Istilah penyusunnya — aplikasi di industri — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam keterkaitan aplikasi di industri dengan bahasan lain di buku ini. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aplikasi di industri diringkas oleh pakem kelompok berikut: komentar hanya menjelaskan mengapa, bukan apa. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aplikasi di industri pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aplikasi di industri dari awal sampai akhir: rumusan soal, penerapan pakem PEP 8 adalah konvensi gaya Python pada aplikasi di industri, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aplikasi di industri yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aplikasi di industri dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini keterkaitan aplikasi di industri dengan bahasan lain di buku ini dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar aplikasi di industri") dan subbab berikutnya ("Batas keabsahan dan kegagalan model aplikasi di industri") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar aplikasi di industri" sebagai bekal masuk; tanpa bekal itu, aplikasi di industri kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model aplikasi di industri", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Pemrograman dan Bahasa Pemrograman ditopang oleh pakem angka ajaib diganti konstanta bernama; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aplikasi di industri sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada aplikasi di industri rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam keterkaitan aplikasi di industri dengan bahasan lain di buku ini. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem komentar hanya menjelaskan mengapa, bukan apa, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>D. Batas keabsahan dan kegagalan model aplikasi di industri</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi di industri secara tepat dalam rangkaian keterkaitan aplikasi di industri dengan bahasan lain di buku ini. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok aplikasi di industri tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam keterkaitan aplikasi di industri dengan bahasan lain di buku ini</li>
    <li>Pokok kegagalan model aplikasi di industri pada subbab ini</li>
    <li>Kerangka: komentar hanya menjelaskan mengapa, bukan apa; dimensi hitung terkait: S pada SOLID: satu alasan untuk berubah</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi di industri dipahami mengikuti pakem kelompok Pola Desain dan Kode Bersih — angka ajaib diganti konstanta bernama. Pembaca dikenalkan pada kosakata pokoknya — aplikasi di industri — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di keterkaitan aplikasi di industri dengan bahasan lain di buku ini, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi di industri bertumpu pada pakem kelompok ini: PEP 8 adalah konvensi gaya Python. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi di industri dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi keterkaitan aplikasi di industri dengan bahasan lain di buku ini diambil kasus yang memuat aplikasi di industri, lalu aplikasi di industri dikerjakan mengikuti pakem komentar hanya menjelaskan mengapa, bukan apa sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi di industri dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi di industri harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini keterkaitan aplikasi di industri dengan bahasan lain di buku ini dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Mekanisme aplikasi di industri langkah demi langkah") dan subbab berikutnya ("Salah tafsir yang lazim mengenai aplikasi di industri") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme aplikasi di industri langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, aplikasi di industri kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai aplikasi di industri", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Pemrograman dan Bahasa Pemrograman, subbab ini menempati simpul yang menghubungkan keterkaitan aplikasi di industri dengan bahasan lain di buku ini dengan pakem S pada SOLID: satu alasan untuk berubah; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>E. Salah tafsir yang lazim mengenai aplikasi di industri</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi di industri secara tepat dalam rangkaian keterkaitan aplikasi di industri dengan bahasan lain di buku ini. Pada akhir subbab, pembaca sanggup membedakan aplikasi di industri dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam keterkaitan aplikasi di industri dengan bahasan lain di buku ini.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai aplikasi di industri dalam keterkaitan aplikasi di industri dengan bahasan lain di buku ini</li>
    <li>Kerangka: kode baik: mudah dibaca, dipelihara, diperluas; dimensi hitung terkait: angka ajaib diganti konstanta bernama</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi di industri dipahami mengikuti pakem kelompok Pola Desain dan Kode Bersih — angka ajaib diganti konstanta bernama. Pembaca dikenalkan pada kosakata pokoknya — aplikasi di industri — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di keterkaitan aplikasi di industri dengan bahasan lain di buku ini, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi di industri bertumpu pada pakem kelompok ini: kode baik: mudah dibaca, dipelihara, diperluas. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi di industri dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi keterkaitan aplikasi di industri dengan bahasan lain di buku ini diambil kasus yang memuat aplikasi di industri, lalu aplikasi di industri dikerjakan mengikuti pakem S pada SOLID: satu alasan untuk berubah sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi di industri dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi di industri harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini keterkaitan aplikasi di industri dengan bahasan lain di buku ini dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model aplikasi di industri") dan subbab berikutnya ("Sejarah singkat pemahaman tentang aplikasi di industri") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model aplikasi di industri" sebagai bekal masuk; tanpa bekal itu, aplikasi di industri kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang aplikasi di industri", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Pemrograman dan Bahasa Pemrograman, subbab ini menempati simpul yang menghubungkan keterkaitan aplikasi di industri dengan bahasan lain di buku ini dengan pakem fungsi yang perlu kata dan saat dijelaskan sudah terlalu besar; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada aplikasi di industri, kekeliruan khas pembaca adalah tertukar antara aplikasi di industri dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>F. Sejarah singkat pemahaman tentang aplikasi di industri</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi di industri secara tepat dalam rangkaian keterkaitan aplikasi di industri dengan bahasan lain di buku ini. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok aplikasi di industri tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang aplikasi di industri dalam keterkaitan aplikasi di industri dengan bahasan lain di buku ini</li>
    <li>Kerangka: komentar hanya menjelaskan mengapa, bukan apa; dimensi hitung terkait: angka ajaib diganti konstanta bernama</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi di industri dipahami mengikuti pakem kelompok Pola Desain dan Kode Bersih — kode baik: mudah dibaca, dipelihara, diperluas. Istilah penyusunnya — aplikasi di industri — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam keterkaitan aplikasi di industri dengan bahasan lain di buku ini. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi di industri bertumpu pada pakem kelompok ini: fungsi yang perlu kata dan saat dijelaskan sudah terlalu besar. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi di industri dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi keterkaitan aplikasi di industri dengan bahasan lain di buku ini diambil kasus yang memuat aplikasi di industri, lalu aplikasi di industri dikerjakan mengikuti pakem komentar hanya menjelaskan mengapa, bukan apa sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi di industri dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi di industri harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam keterkaitan aplikasi di industri dengan bahasan lain di buku ini. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai aplikasi di industri") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam aplikasi di industri") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai aplikasi di industri" sebagai bekal masuk; tanpa bekal itu, aplikasi di industri kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam aplikasi di industri", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Pemrograman dan Bahasa Pemrograman, subbab ini menempati simpul yang menghubungkan keterkaitan aplikasi di industri dengan bahasan lain di buku ini dengan pakem angka ajaib diganti konstanta bernama; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>G. Perbandingan dengan pendekatan lain dalam aplikasi di industri</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi di industri secara tepat dalam rangkaian keterkaitan aplikasi di industri dengan bahasan lain di buku ini. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai aplikasi di industri — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam aplikasi di industri dalam keterkaitan aplikasi di industri dengan bahasan lain di buku ini</li>
    <li>Kerangka: S pada SOLID: satu alasan untuk berubah; kerangka kerja terkait: fungsi yang perlu kata dan saat dijelaskan sudah terlalu besar</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi di industri, dibaca persis dalam pakem kelompok Pola Desain dan Kode Bersih: S pada SOLID: satu alasan untuk berubah. Pembaca dikenalkan pada kosakata pokoknya — aplikasi di industri — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di keterkaitan aplikasi di industri dengan bahasan lain di buku ini, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: komentar hanya menjelaskan mengapa, bukan apa. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi di industri.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi di industri, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang keterkaitan aplikasi di industri dengan bahasan lain di buku ini yang memuat aplikasi di industri: diketahui dan ditanyakan ditulis lebih dulu, pakem fungsi yang perlu kata dan saat dijelaskan sudah terlalu besar diterapkan pada aplikasi di industri baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi di industri diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi di industri, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam keterkaitan aplikasi di industri dengan bahasan lain di buku ini. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang aplikasi di industri") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang aplikasi di industri" sebagai bekal masuk; tanpa bekal itu, aplikasi di industri kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal keterkaitan aplikasi di industri dengan bahasan lain di buku ini untuk dipakai pada bab berikutnya, "Model teoretis untuk refactoring (code smell: long method, god class, duplicate code". Pada peta cabang Pemrograman dan Bahasa Pemrograman, pokok ini bertumpu pada pakem PEP 8 adalah konvensi gaya Python dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 4: Model teoretis untuk refactoring (code smell: long method, god class, duplicate code</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Refactoring: Code Smell dan Teknik" (Bidang Ilmu Komputer, cabang Pemrograman dan Bahasa Pemrograman, kelompok Pola Desain dan Kode Bersih). Isi bab bergerak melalui batas keabsahan dan kegagalan model refactoring (code smell: long method, god class, duplicate code; Pertanyaan terbuka terkait refactoring (code smell: long method, god class, duplicate code; Sejarah singkat pemahaman tentang refactoring (code smell: long method, god class, duplicate code; Teknik pengukuran yang terkait dengan refactoring (code smell: long method, god class, duplicate code. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan model teoretis untuk refactoring (code smell: long method, god class, duplicate code sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Batas keabsahan dan kegagalan model refactoring (code smell: long method, god class, duplicate code</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan refactoring (code smell: long method, god class, duplicate code secara tepat dalam rangkaian model teoretis untuk refactoring (code smell: long method, god class, duplicate code. Pada akhir subbab, pembaca sanggup membedakan refactoring (code smell: long method dari god class dan memilih pendekatan yang tepat untuk masing-masing di dalam model teoretis untuk refactoring (code smell: long method, god class, duplicate code.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam model teoretis untuk refactoring (code smell: long method, god class, duplicate code</li>
    <li>Pokok kegagalan model refactoring (code smell: long method pada subbab ini</li>
    <li>Pokok god class pada subbab ini</li>
    <li>Kerangka: kode baik: mudah dibaca, dipelihara, diperluas; dimensi hitung terkait: angka ajaib diganti konstanta bernama</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah refactoring (code smell: long method, god class, duplicate code, dibaca persis dalam pakem kelompok Pola Desain dan Kode Bersih: fungsi yang perlu kata dan saat dijelaskan sudah terlalu besar. Istilah penyusunnya — refactoring (code smell: long method; god class; duplicate code — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam model teoretis untuk refactoring (code smell: long method, god class, duplicate code. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: PEP 8 adalah konvensi gaya Python. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks refactoring (code smell: long method, god class, duplicate code.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada refactoring (code smell: long method, god class, duplicate code, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang model teoretis untuk refactoring (code smell: long method, god class, duplicate code yang memuat refactoring (code smell: long method: diketahui dan ditanyakan ditulis lebih dulu, pakem S pada SOLID: satu alasan untuk berubah diterapkan pada refactoring (code smell: long method, god class, duplicate code baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada refactoring (code smell: long method diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada refactoring (code smell: long method, god class, duplicate code, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam model teoretis untuk refactoring (code smell: long method, god class, duplicate code. Ruang subbab berikutnya ("Pertanyaan terbuka terkait refactoring (code smell: long method, god class, duplicate code") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, refactoring (code smell: long method, god class, duplicate code meletakkan bekal bagi seluruh rangkaian model teoretis untuk refactoring (code smell: long method, god class, duplicate code. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait refactoring (code smell: long method, god class, duplicate code", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Pemrograman dan Bahasa Pemrograman, pokok ini bertumpu pada pakem komentar hanya menjelaskan mengapa, bukan apa dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>B. Pertanyaan terbuka terkait refactoring (code smell: long method, god class, duplicate code</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan refactoring (code smell: long method, god class, duplicate code secara tepat dalam rangkaian model teoretis untuk refactoring (code smell: long method, god class, duplicate code. Pada akhir subbab, pembaca sanggup membedakan refactoring (code smell: long method dari god class dan memilih pendekatan yang tepat untuk masing-masing di dalam model teoretis untuk refactoring (code smell: long method, god class, duplicate code.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait refactoring (code smell: long method dalam model teoretis untuk refactoring (code smell: long method, god class, duplicate code</li>
    <li>Pokok god class pada subbab ini</li>
    <li>Pokok duplicate code pada subbab ini</li>
    <li>Kerangka: angka ajaib diganti konstanta bernama; dimensi hitung terkait: fungsi yang perlu kata dan saat dijelaskan sudah terlalu besar</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti refactoring (code smell: long method, god class, duplicate code sebagaimana dirumuskan pakem kelompok Pola Desain dan Kode Bersih: komentar hanya menjelaskan mengapa, bukan apa. Istilah penyusunnya — refactoring (code smell: long method; god class; duplicate code — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam model teoretis untuk refactoring (code smell: long method, god class, duplicate code. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur refactoring (code smell: long method, god class, duplicate code diringkas oleh pakem kelompok berikut: PEP 8 adalah konvensi gaya Python. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi refactoring (code smell: long method, god class, duplicate code pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus refactoring (code smell: long method dari awal sampai akhir: rumusan soal, penerapan pakem S pada SOLID: satu alasan untuk berubah pada refactoring (code smell: long method, god class, duplicate code, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data refactoring (code smell: long method yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang refactoring (code smell: long method, god class, duplicate code dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam model teoretis untuk refactoring (code smell: long method, god class, duplicate code. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model refactoring (code smell: long method, god class, duplicate code") dan subbab berikutnya ("Sejarah singkat pemahaman tentang refactoring (code smell: long method, god class, duplicate code") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model refactoring (code smell: long method, god class, duplicate code" sebagai bekal masuk; tanpa bekal itu, refactoring (code smell: long method, god class, duplicate code kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang refactoring (code smell: long method, god class, duplicate code", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Pemrograman dan Bahasa Pemrograman ditopang oleh pakem angka ajaib diganti konstanta bernama; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil refactoring (code smell: long method, god class, duplicate code sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>C. Sejarah singkat pemahaman tentang refactoring (code smell: long method, god class, duplicate code</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan refactoring (code smell: long method, god class, duplicate code secara tepat dalam rangkaian model teoretis untuk refactoring (code smell: long method, god class, duplicate code. Pada akhir subbab, pembaca sanggup membedakan refactoring (code smell: long method dari god class dan memilih pendekatan yang tepat untuk masing-masing di dalam model teoretis untuk refactoring (code smell: long method, god class, duplicate code.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang refactoring (code smell: long method dalam model teoretis untuk refactoring (code smell: long method, god class, duplicate code</li>
    <li>Pokok god class pada subbab ini</li>
    <li>Pokok duplicate code pada subbab ini</li>
    <li>Kerangka: angka ajaib diganti konstanta bernama; kerangka kerja terkait: komentar hanya menjelaskan mengapa, bukan apa</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah refactoring (code smell: long method, god class, duplicate code, dibaca persis dalam pakem kelompok Pola Desain dan Kode Bersih: fungsi yang perlu kata dan saat dijelaskan sudah terlalu besar. Istilah penyusunnya — refactoring (code smell: long method; god class; duplicate code — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam model teoretis untuk refactoring (code smell: long method, god class, duplicate code. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: kode baik: mudah dibaca, dipelihara, diperluas. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks refactoring (code smell: long method, god class, duplicate code.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada refactoring (code smell: long method, god class, duplicate code, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang model teoretis untuk refactoring (code smell: long method, god class, duplicate code yang memuat refactoring (code smell: long method: diketahui dan ditanyakan ditulis lebih dulu, pakem komentar hanya menjelaskan mengapa, bukan apa diterapkan pada refactoring (code smell: long method, god class, duplicate code baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada refactoring (code smell: long method diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada refactoring (code smell: long method, god class, duplicate code, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam model teoretis untuk refactoring (code smell: long method, god class, duplicate code. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait refactoring (code smell: long method, god class, duplicate code") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan refactoring (code smell: long method, god class, duplicate code") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait refactoring (code smell: long method, god class, duplicate code" sebagai bekal masuk; tanpa bekal itu, refactoring (code smell: long method, god class, duplicate code kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan refactoring (code smell: long method, god class, duplicate code", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Pemrograman dan Bahasa Pemrograman, pokok ini bertumpu pada pakem S pada SOLID: satu alasan untuk berubah dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>D. Teknik pengukuran yang terkait dengan refactoring (code smell: long method, god class, duplicate code</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan refactoring (code smell: long method, god class, duplicate code secara tepat dalam rangkaian model teoretis untuk refactoring (code smell: long method, god class, duplicate code. Pada akhir subbab, pembaca sanggup membedakan refactoring (code smell: long method dari god class dan memilih pendekatan yang tepat untuk masing-masing di dalam model teoretis untuk refactoring (code smell: long method, god class, duplicate code.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan refactoring (code smell: long method dalam model teoretis untuk refactoring (code smell: long method, god class, duplicate code</li>
    <li>Pokok god class pada subbab ini</li>
    <li>Pokok duplicate code pada subbab ini</li>
    <li>Kerangka: komentar hanya menjelaskan mengapa, bukan apa; dimensi hitung terkait: fungsi yang perlu kata dan saat dijelaskan sudah terlalu besar</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti refactoring (code smell: long method, god class, duplicate code sebagaimana dirumuskan pakem kelompok Pola Desain dan Kode Bersih: PEP 8 adalah konvensi gaya Python. Istilah penyusunnya — refactoring (code smell: long method; god class; duplicate code — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam model teoretis untuk refactoring (code smell: long method, god class, duplicate code. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur refactoring (code smell: long method, god class, duplicate code diringkas oleh pakem kelompok berikut: angka ajaib diganti konstanta bernama. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi refactoring (code smell: long method, god class, duplicate code pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus refactoring (code smell: long method dari awal sampai akhir: rumusan soal, penerapan pakem komentar hanya menjelaskan mengapa, bukan apa pada refactoring (code smell: long method, god class, duplicate code, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data refactoring (code smell: long method yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang refactoring (code smell: long method, god class, duplicate code dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini model teoretis untuk refactoring (code smell: long method, god class, duplicate code dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang refactoring (code smell: long method, god class, duplicate code") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam refactoring (code smell: long method, god class, duplicate code") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang refactoring (code smell: long method, god class, duplicate code" sebagai bekal masuk; tanpa bekal itu, refactoring (code smell: long method, god class, duplicate code kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam refactoring (code smell: long method, god class, duplicate code", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Pemrograman dan Bahasa Pemrograman ditopang oleh pakem kode baik: mudah dibaca, dipelihara, diperluas; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil refactoring (code smell: long method, god class, duplicate code sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada refactoring (code smell: long method, god class, duplicate code rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam model teoretis untuk refactoring (code smell: long method, god class, duplicate code. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem angka ajaib diganti konstanta bernama, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>E. Perbandingan dengan pendekatan lain dalam refactoring (code smell: long method, god class, duplicate code</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan refactoring (code smell: long method, god class, duplicate code secara tepat dalam rangkaian model teoretis untuk refactoring (code smell: long method, god class, duplicate code. Pada akhir subbab, pembaca sanggup membedakan refactoring (code smell: long method dari god class dan memilih pendekatan yang tepat untuk masing-masing di dalam model teoretis untuk refactoring (code smell: long method, god class, duplicate code.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam refactoring (code smell: long method dalam model teoretis untuk refactoring (code smell: long method, god class, duplicate code</li>
    <li>Pokok god class pada subbab ini</li>
    <li>Pokok duplicate code pada subbab ini</li>
    <li>Kerangka: kode baik: mudah dibaca, dipelihara, diperluas; dimensi hitung terkait: angka ajaib diganti konstanta bernama</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti refactoring (code smell: long method, god class, duplicate code sebagaimana dirumuskan pakem kelompok Pola Desain dan Kode Bersih: komentar hanya menjelaskan mengapa, bukan apa. Unsur istilah yang menyusunnya (refactoring (code smell: long method; god class; duplicate code) diurai lebih dulu, sebab kekeliruan pada model teoretis untuk refactoring (code smell: long method, god class, duplicate code umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur refactoring (code smell: long method, god class, duplicate code diringkas oleh pakem kelompok berikut: angka ajaib diganti konstanta bernama. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi refactoring (code smell: long method, god class, duplicate code pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus refactoring (code smell: long method dari awal sampai akhir: rumusan soal, penerapan pakem fungsi yang perlu kata dan saat dijelaskan sudah terlalu besar pada refactoring (code smell: long method, god class, duplicate code, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data refactoring (code smell: long method yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang refactoring (code smell: long method, god class, duplicate code dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam model teoretis untuk refactoring (code smell: long method, god class, duplicate code. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan refactoring (code smell: long method, god class, duplicate code") dan subbab berikutnya ("Sintesis sementara mengenai refactoring (code smell: long method, god class, duplicate code") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan refactoring (code smell: long method, god class, duplicate code" sebagai bekal masuk; tanpa bekal itu, refactoring (code smell: long method, god class, duplicate code kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai refactoring (code smell: long method, god class, duplicate code", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Pemrograman dan Bahasa Pemrograman ditopang oleh pakem kode baik: mudah dibaca, dipelihara, diperluas; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil refactoring (code smell: long method, god class, duplicate code sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>F. Sintesis sementara mengenai refactoring (code smell: long method, god class, duplicate code</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan refactoring (code smell: long method, god class, duplicate code secara tepat dalam rangkaian model teoretis untuk refactoring (code smell: long method, god class, duplicate code. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil refactoring (code smell: long method dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai refactoring (code smell: long method dalam model teoretis untuk refactoring (code smell: long method, god class, duplicate code</li>
    <li>Pokok god class pada subbab ini</li>
    <li>Pokok duplicate code pada subbab ini</li>
    <li>Kerangka: komentar hanya menjelaskan mengapa, bukan apa; dimensi hitung terkait: angka ajaib diganti konstanta bernama</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti refactoring (code smell: long method, god class, duplicate code sebagaimana dirumuskan pakem kelompok Pola Desain dan Kode Bersih: kode baik: mudah dibaca, dipelihara, diperluas. Unsur istilah yang menyusunnya (refactoring (code smell: long method; god class; duplicate code) diurai lebih dulu, sebab kekeliruan pada model teoretis untuk refactoring (code smell: long method, god class, duplicate code umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur refactoring (code smell: long method, god class, duplicate code diringkas oleh pakem kelompok berikut: komentar hanya menjelaskan mengapa, bukan apa. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi refactoring (code smell: long method, god class, duplicate code pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus refactoring (code smell: long method dari awal sampai akhir: rumusan soal, penerapan pakem fungsi yang perlu kata dan saat dijelaskan sudah terlalu besar pada refactoring (code smell: long method, god class, duplicate code, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data refactoring (code smell: long method yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang refactoring (code smell: long method, god class, duplicate code dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam model teoretis untuk refactoring (code smell: long method, god class, duplicate code. Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam refactoring (code smell: long method, god class, duplicate code") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Perbandingan dengan pendekatan lain dalam refactoring (code smell: long method, god class, duplicate code" sebagai bekal masuk; tanpa bekal itu, refactoring (code smell: long method, god class, duplicate code kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal model teoretis untuk refactoring (code smell: long method, god class, duplicate code untuk dipakai pada bab berikutnya, "Contoh penerapan gagasan refactoring (code smell: long method, god class, duplicate code". Kedudukan subbab ini pada cabang Pemrograman dan Bahasa Pemrograman ditopang oleh pakem angka ajaib diganti konstanta bernama; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil refactoring (code smell: long method, god class, duplicate code sebagai bahan mentahnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 5: Contoh penerapan gagasan refactoring (code smell: long method, god class, duplicate code</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Refactoring: Code Smell dan Teknik" (Bidang Ilmu Komputer, cabang Pemrograman dan Bahasa Pemrograman, kelompok Pola Desain dan Kode Bersih). Isi bab bergerak melalui besaran penentu dan hubungan dasar refactoring (code smell: long method, god class, duplicate code; Mekanisme refactoring (code smell: long method, god class, duplicate code langkah demi langkah; Batas keabsahan dan kegagalan model refactoring (code smell: long method, god class, duplicate code; Pertanyaan terbuka terkait refactoring (code smell: long method, god class, duplicate code. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan contoh penerapan gagasan refactoring (code smell: long method, god class, duplicate code sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar refactoring (code smell: long method, god class, duplicate code</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan refactoring (code smell: long method, god class, duplicate code secara tepat dalam rangkaian contoh penerapan gagasan refactoring (code smell: long method, god class, duplicate code. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok refactoring (code smell: long method tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam contoh penerapan gagasan refactoring (code smell: long method, god class, duplicate code</li>
    <li>Pokok hubungan dasar refactoring (code smell: long method pada subbab ini</li>
    <li>Pokok god class pada subbab ini</li>
    <li>Kerangka: kode baik: mudah dibaca, dipelihara, diperluas; dimensi hitung terkait: komentar hanya menjelaskan mengapa, bukan apa</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: refactoring (code smell: long method, god class, duplicate code dipahami mengikuti pakem kelompok Pola Desain dan Kode Bersih — kode baik: mudah dibaca, dipelihara, diperluas. Unsur istilah yang menyusunnya (refactoring (code smell: long method; god class; duplicate code) diurai lebih dulu, sebab kekeliruan pada contoh penerapan gagasan refactoring (code smell: long method, god class, duplicate code umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada refactoring (code smell: long method, god class, duplicate code bertumpu pada pakem kelompok ini: PEP 8 adalah konvensi gaya Python. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal refactoring (code smell: long method, god class, duplicate code dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi contoh penerapan gagasan refactoring (code smell: long method, god class, duplicate code diambil kasus yang memuat refactoring (code smell: long method, lalu refactoring (code smell: long method, god class, duplicate code dikerjakan mengikuti pakem fungsi yang perlu kata dan saat dijelaskan sudah terlalu besar sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data refactoring (code smell: long method dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga refactoring (code smell: long method, god class, duplicate code harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini contoh penerapan gagasan refactoring (code smell: long method, god class, duplicate code dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Mekanisme refactoring (code smell: long method, god class, duplicate code langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, refactoring (code smell: long method, god class, duplicate code meletakkan bekal bagi seluruh rangkaian contoh penerapan gagasan refactoring (code smell: long method, god class, duplicate code. Ke depan, hasilnya diteruskan ke "Mekanisme refactoring (code smell: long method, god class, duplicate code langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Pemrograman dan Bahasa Pemrograman, subbab ini menempati simpul yang menghubungkan contoh penerapan gagasan refactoring (code smell: long method, god class, duplicate code dengan pakem angka ajaib diganti konstanta bernama; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada refactoring (code smell: long method, god class, duplicate code, kekeliruan khas pembaca adalah tertukar antara refactoring (code smell: long method dan god class, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>B. Mekanisme refactoring (code smell: long method, god class, duplicate code langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan refactoring (code smell: long method, god class, duplicate code secara tepat dalam rangkaian contoh penerapan gagasan refactoring (code smell: long method, god class, duplicate code. Pada akhir subbab, pembaca sanggup membedakan refactoring (code smell: long method dari god class dan memilih pendekatan yang tepat untuk masing-masing di dalam contoh penerapan gagasan refactoring (code smell: long method, god class, duplicate code.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme refactoring (code smell: long method dalam contoh penerapan gagasan refactoring (code smell: long method, god class, duplicate code</li>
    <li>Pokok god class pada subbab ini</li>
    <li>Pokok duplicate code langkah demi langkah pada subbab ini</li>
    <li>Kerangka: S pada SOLID: satu alasan untuk berubah; dimensi hitung terkait: PEP 8 adalah konvensi gaya Python</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti refactoring (code smell: long method, god class, duplicate code sebagaimana dirumuskan pakem kelompok Pola Desain dan Kode Bersih: angka ajaib diganti konstanta bernama. Istilah penyusunnya — refactoring (code smell: long method; god class; duplicate code — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam contoh penerapan gagasan refactoring (code smell: long method, god class, duplicate code. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur refactoring (code smell: long method, god class, duplicate code diringkas oleh pakem kelompok berikut: fungsi yang perlu kata dan saat dijelaskan sudah terlalu besar. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi refactoring (code smell: long method, god class, duplicate code pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus refactoring (code smell: long method dari awal sampai akhir: rumusan soal, penerapan pakem komentar hanya menjelaskan mengapa, bukan apa pada refactoring (code smell: long method, god class, duplicate code, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data refactoring (code smell: long method yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang refactoring (code smell: long method, god class, duplicate code dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini contoh penerapan gagasan refactoring (code smell: long method, god class, duplicate code dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar refactoring (code smell: long method, god class, duplicate code") dan subbab berikutnya ("Batas keabsahan dan kegagalan model refactoring (code smell: long method, god class, duplicate code") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar refactoring (code smell: long method, god class, duplicate code" sebagai bekal masuk; tanpa bekal itu, refactoring (code smell: long method, god class, duplicate code kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model refactoring (code smell: long method, god class, duplicate code", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Pemrograman dan Bahasa Pemrograman ditopang oleh pakem S pada SOLID: satu alasan untuk berubah; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil refactoring (code smell: long method, god class, duplicate code sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada refactoring (code smell: long method, god class, duplicate code rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam contoh penerapan gagasan refactoring (code smell: long method, god class, duplicate code. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem fungsi yang perlu kata dan saat dijelaskan sudah terlalu besar, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>C. Batas keabsahan dan kegagalan model refactoring (code smell: long method, god class, duplicate code</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan refactoring (code smell: long method, god class, duplicate code secara tepat dalam rangkaian contoh penerapan gagasan refactoring (code smell: long method, god class, duplicate code. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai refactoring (code smell: long method — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam contoh penerapan gagasan refactoring (code smell: long method, god class, duplicate code</li>
    <li>Pokok kegagalan model refactoring (code smell: long method pada subbab ini</li>
    <li>Pokok god class pada subbab ini</li>
    <li>Kerangka: PEP 8 adalah konvensi gaya Python; dimensi hitung terkait: fungsi yang perlu kata dan saat dijelaskan sudah terlalu besar</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti refactoring (code smell: long method, god class, duplicate code sebagaimana dirumuskan pakem kelompok Pola Desain dan Kode Bersih: komentar hanya menjelaskan mengapa, bukan apa. Istilah penyusunnya — refactoring (code smell: long method; god class; duplicate code — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam contoh penerapan gagasan refactoring (code smell: long method, god class, duplicate code. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur refactoring (code smell: long method, god class, duplicate code diringkas oleh pakem kelompok berikut: fungsi yang perlu kata dan saat dijelaskan sudah terlalu besar. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi refactoring (code smell: long method, god class, duplicate code pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus refactoring (code smell: long method dari awal sampai akhir: rumusan soal, penerapan pakem S pada SOLID: satu alasan untuk berubah pada refactoring (code smell: long method, god class, duplicate code, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data refactoring (code smell: long method yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang refactoring (code smell: long method, god class, duplicate code dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini contoh penerapan gagasan refactoring (code smell: long method, god class, duplicate code dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Mekanisme refactoring (code smell: long method, god class, duplicate code langkah demi langkah") dan subbab berikutnya ("Pertanyaan terbuka terkait refactoring (code smell: long method, god class, duplicate code") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme refactoring (code smell: long method, god class, duplicate code langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, refactoring (code smell: long method, god class, duplicate code kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait refactoring (code smell: long method, god class, duplicate code", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Pemrograman dan Bahasa Pemrograman ditopang oleh pakem PEP 8 adalah konvensi gaya Python; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil refactoring (code smell: long method, god class, duplicate code sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>D. Pertanyaan terbuka terkait refactoring (code smell: long method, god class, duplicate code</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan refactoring (code smell: long method, god class, duplicate code secara tepat dalam rangkaian contoh penerapan gagasan refactoring (code smell: long method, god class, duplicate code. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil refactoring (code smell: long method dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait refactoring (code smell: long method dalam contoh penerapan gagasan refactoring (code smell: long method, god class, duplicate code</li>
    <li>Pokok god class pada subbab ini</li>
    <li>Pokok duplicate code pada subbab ini</li>
    <li>Kerangka: S pada SOLID: satu alasan untuk berubah; dimensi hitung terkait: fungsi yang perlu kata dan saat dijelaskan sudah terlalu besar</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: refactoring (code smell: long method, god class, duplicate code dipahami mengikuti pakem kelompok Pola Desain dan Kode Bersih — fungsi yang perlu kata dan saat dijelaskan sudah terlalu besar. Istilah penyusunnya — refactoring (code smell: long method; god class; duplicate code — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam contoh penerapan gagasan refactoring (code smell: long method, god class, duplicate code. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada refactoring (code smell: long method, god class, duplicate code bertumpu pada pakem kelompok ini: PEP 8 adalah konvensi gaya Python. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal refactoring (code smell: long method, god class, duplicate code dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi contoh penerapan gagasan refactoring (code smell: long method, god class, duplicate code diambil kasus yang memuat refactoring (code smell: long method, lalu refactoring (code smell: long method, god class, duplicate code dikerjakan mengikuti pakem kode baik: mudah dibaca, dipelihara, diperluas sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data refactoring (code smell: long method dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga refactoring (code smell: long method, god class, duplicate code harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam contoh penerapan gagasan refactoring (code smell: long method, god class, duplicate code. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model refactoring (code smell: long method, god class, duplicate code") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan refactoring (code smell: long method, god class, duplicate code") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model refactoring (code smell: long method, god class, duplicate code" sebagai bekal masuk; tanpa bekal itu, refactoring (code smell: long method, god class, duplicate code kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan refactoring (code smell: long method, god class, duplicate code", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Pemrograman dan Bahasa Pemrograman, subbab ini menempati simpul yang menghubungkan contoh penerapan gagasan refactoring (code smell: long method, god class, duplicate code dengan pakem angka ajaib diganti konstanta bernama; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>E. Teknik pengukuran yang terkait dengan refactoring (code smell: long method, god class, duplicate code</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan refactoring (code smell: long method, god class, duplicate code secara tepat dalam rangkaian contoh penerapan gagasan refactoring (code smell: long method, god class, duplicate code. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok refactoring (code smell: long method tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan refactoring (code smell: long method dalam contoh penerapan gagasan refactoring (code smell: long method, god class, duplicate code</li>
    <li>Pokok god class pada subbab ini</li>
    <li>Pokok duplicate code pada subbab ini</li>
    <li>Kerangka: komentar hanya menjelaskan mengapa, bukan apa; kerangka kerja terkait: fungsi yang perlu kata dan saat dijelaskan sudah terlalu besar</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti refactoring (code smell: long method, god class, duplicate code sebagaimana dirumuskan pakem kelompok Pola Desain dan Kode Bersih: komentar hanya menjelaskan mengapa, bukan apa. Istilah penyusunnya — refactoring (code smell: long method; god class; duplicate code — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam contoh penerapan gagasan refactoring (code smell: long method, god class, duplicate code. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur refactoring (code smell: long method, god class, duplicate code diringkas oleh pakem kelompok berikut: kode baik: mudah dibaca, dipelihara, diperluas. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi refactoring (code smell: long method, god class, duplicate code pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus refactoring (code smell: long method dari awal sampai akhir: rumusan soal, penerapan pakem fungsi yang perlu kata dan saat dijelaskan sudah terlalu besar pada refactoring (code smell: long method, god class, duplicate code, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data refactoring (code smell: long method yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang refactoring (code smell: long method, god class, duplicate code dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini contoh penerapan gagasan refactoring (code smell: long method, god class, duplicate code dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait refactoring (code smell: long method, god class, duplicate code") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam refactoring (code smell: long method, god class, duplicate code") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait refactoring (code smell: long method, god class, duplicate code" sebagai bekal masuk; tanpa bekal itu, refactoring (code smell: long method, god class, duplicate code kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam refactoring (code smell: long method, god class, duplicate code", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Pemrograman dan Bahasa Pemrograman ditopang oleh pakem PEP 8 adalah konvensi gaya Python; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil refactoring (code smell: long method, god class, duplicate code sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada refactoring (code smell: long method, god class, duplicate code rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam contoh penerapan gagasan refactoring (code smell: long method, god class, duplicate code. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem kode baik: mudah dibaca, dipelihara, diperluas, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>F. Perbandingan dengan pendekatan lain dalam refactoring (code smell: long method, god class, duplicate code</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan refactoring (code smell: long method, god class, duplicate code secara tepat dalam rangkaian contoh penerapan gagasan refactoring (code smell: long method, god class, duplicate code. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok refactoring (code smell: long method tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam refactoring (code smell: long method dalam contoh penerapan gagasan refactoring (code smell: long method, god class, duplicate code</li>
    <li>Pokok god class pada subbab ini</li>
    <li>Pokok duplicate code pada subbab ini</li>
    <li>Kerangka: fungsi yang perlu kata dan saat dijelaskan sudah terlalu besar; kerangka kerja terkait: S pada SOLID: satu alasan untuk berubah</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah refactoring (code smell: long method, god class, duplicate code, dibaca persis dalam pakem kelompok Pola Desain dan Kode Bersih: komentar hanya menjelaskan mengapa, bukan apa. Unsur istilah yang menyusunnya (refactoring (code smell: long method; god class; duplicate code) diurai lebih dulu, sebab kekeliruan pada contoh penerapan gagasan refactoring (code smell: long method, god class, duplicate code umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: angka ajaib diganti konstanta bernama. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks refactoring (code smell: long method, god class, duplicate code.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada refactoring (code smell: long method, god class, duplicate code, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang contoh penerapan gagasan refactoring (code smell: long method, god class, duplicate code yang memuat refactoring (code smell: long method: diketahui dan ditanyakan ditulis lebih dulu, pakem fungsi yang perlu kata dan saat dijelaskan sudah terlalu besar diterapkan pada refactoring (code smell: long method, god class, duplicate code baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada refactoring (code smell: long method diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada refactoring (code smell: long method, god class, duplicate code, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini contoh penerapan gagasan refactoring (code smell: long method, god class, duplicate code dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan refactoring (code smell: long method, god class, duplicate code") dan subbab berikutnya ("Sintesis sementara mengenai refactoring (code smell: long method, god class, duplicate code") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan refactoring (code smell: long method, god class, duplicate code" sebagai bekal masuk; tanpa bekal itu, refactoring (code smell: long method, god class, duplicate code kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai refactoring (code smell: long method, god class, duplicate code", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Pemrograman dan Bahasa Pemrograman, pokok ini bertumpu pada pakem kode baik: mudah dibaca, dipelihara, diperluas dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>G. Sintesis sementara mengenai refactoring (code smell: long method, god class, duplicate code</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan refactoring (code smell: long method, god class, duplicate code secara tepat dalam rangkaian contoh penerapan gagasan refactoring (code smell: long method, god class, duplicate code. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai refactoring (code smell: long method — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai refactoring (code smell: long method dalam contoh penerapan gagasan refactoring (code smell: long method, god class, duplicate code</li>
    <li>Pokok god class pada subbab ini</li>
    <li>Pokok duplicate code pada subbab ini</li>
    <li>Kerangka: PEP 8 adalah konvensi gaya Python; dimensi hitung terkait: fungsi yang perlu kata dan saat dijelaskan sudah terlalu besar</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah refactoring (code smell: long method, god class, duplicate code, dibaca persis dalam pakem kelompok Pola Desain dan Kode Bersih: S pada SOLID: satu alasan untuk berubah. Unsur istilah yang menyusunnya (refactoring (code smell: long method; god class; duplicate code) diurai lebih dulu, sebab kekeliruan pada contoh penerapan gagasan refactoring (code smell: long method, god class, duplicate code umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: kode baik: mudah dibaca, dipelihara, diperluas. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks refactoring (code smell: long method, god class, duplicate code.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada refactoring (code smell: long method, god class, duplicate code, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang contoh penerapan gagasan refactoring (code smell: long method, god class, duplicate code yang memuat refactoring (code smell: long method: diketahui dan ditanyakan ditulis lebih dulu, pakem komentar hanya menjelaskan mengapa, bukan apa diterapkan pada refactoring (code smell: long method, god class, duplicate code baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada refactoring (code smell: long method diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada refactoring (code smell: long method, god class, duplicate code, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini contoh penerapan gagasan refactoring (code smell: long method, god class, duplicate code dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam refactoring (code smell: long method, god class, duplicate code") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Perbandingan dengan pendekatan lain dalam refactoring (code smell: long method, god class, duplicate code" sebagai bekal masuk; tanpa bekal itu, refactoring (code smell: long method, god class, duplicate code kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal contoh penerapan gagasan refactoring (code smell: long method, god class, duplicate code untuk dipakai pada bab berikutnya, "Besaran dan hubungan kunci pada refactoring (code smell: long method, god class, duplicate code". Pada peta cabang Pemrograman dan Bahasa Pemrograman, pokok ini bertumpu pada pakem fungsi yang perlu kata dan saat dijelaskan sudah terlalu besar dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 6: Besaran dan hubungan kunci pada refactoring (code smell: long method, god class, duplicate code</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Refactoring: Code Smell dan Teknik" (Bidang Ilmu Komputer, cabang Pemrograman dan Bahasa Pemrograman, kelompok Pola Desain dan Kode Bersih). Isi bab bergerak melalui besaran penentu dan hubungan dasar refactoring (code smell: long method, god class, duplicate code; Mekanisme refactoring (code smell: long method, god class, duplicate code langkah demi langkah; Penerapan refactoring (code smell: long method, god class, duplicate code pada kasus nyata; Teknik pengukuran yang terkait dengan refactoring (code smell: long method, god class, duplicate code. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan besaran dan hubungan kunci pada refactoring (code smell: long method, god class, duplicate code sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar refactoring (code smell: long method, god class, duplicate code</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan refactoring (code smell: long method, god class, duplicate code secara tepat dalam rangkaian besaran dan hubungan kunci pada refactoring (code smell: long method, god class, duplicate code. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai refactoring (code smell: long method — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam besaran dan hubungan kunci pada refactoring (code smell: long method, god class, duplicate code</li>
    <li>Pokok hubungan dasar refactoring (code smell: long method pada subbab ini</li>
    <li>Pokok god class pada subbab ini</li>
    <li>Kerangka: S pada SOLID: satu alasan untuk berubah; kerangka kerja terkait: PEP 8 adalah konvensi gaya Python</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti refactoring (code smell: long method, god class, duplicate code sebagaimana dirumuskan pakem kelompok Pola Desain dan Kode Bersih: S pada SOLID: satu alasan untuk berubah. Unsur istilah yang menyusunnya (refactoring (code smell: long method; god class; duplicate code) diurai lebih dulu, sebab kekeliruan pada besaran dan hubungan kunci pada refactoring (code smell: long method, god class, duplicate code umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur refactoring (code smell: long method, god class, duplicate code diringkas oleh pakem kelompok berikut: fungsi yang perlu kata dan saat dijelaskan sudah terlalu besar. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi refactoring (code smell: long method, god class, duplicate code pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus refactoring (code smell: long method dari awal sampai akhir: rumusan soal, penerapan pakem kode baik: mudah dibaca, dipelihara, diperluas pada refactoring (code smell: long method, god class, duplicate code, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data refactoring (code smell: long method yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang refactoring (code smell: long method, god class, duplicate code dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini besaran dan hubungan kunci pada refactoring (code smell: long method, god class, duplicate code dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Mekanisme refactoring (code smell: long method, god class, duplicate code langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, refactoring (code smell: long method, god class, duplicate code meletakkan bekal bagi seluruh rangkaian besaran dan hubungan kunci pada refactoring (code smell: long method, god class, duplicate code. Ke depan, hasilnya diteruskan ke "Mekanisme refactoring (code smell: long method, god class, duplicate code langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Pemrograman dan Bahasa Pemrograman ditopang oleh pakem angka ajaib diganti konstanta bernama; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil refactoring (code smell: long method, god class, duplicate code sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada refactoring (code smell: long method, god class, duplicate code rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam besaran dan hubungan kunci pada refactoring (code smell: long method, god class, duplicate code. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem fungsi yang perlu kata dan saat dijelaskan sudah terlalu besar, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>B. Mekanisme refactoring (code smell: long method, god class, duplicate code langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan refactoring (code smell: long method, god class, duplicate code secara tepat dalam rangkaian besaran dan hubungan kunci pada refactoring (code smell: long method, god class, duplicate code. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok refactoring (code smell: long method tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme refactoring (code smell: long method dalam besaran dan hubungan kunci pada refactoring (code smell: long method, god class, duplicate code</li>
    <li>Pokok god class pada subbab ini</li>
    <li>Pokok duplicate code langkah demi langkah pada subbab ini</li>
    <li>Kerangka: komentar hanya menjelaskan mengapa, bukan apa; dimensi hitung terkait: S pada SOLID: satu alasan untuk berubah</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: refactoring (code smell: long method, god class, duplicate code dipahami mengikuti pakem kelompok Pola Desain dan Kode Bersih — komentar hanya menjelaskan mengapa, bukan apa. Unsur istilah yang menyusunnya (refactoring (code smell: long method; god class; duplicate code) diurai lebih dulu, sebab kekeliruan pada besaran dan hubungan kunci pada refactoring (code smell: long method, god class, duplicate code umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada refactoring (code smell: long method, god class, duplicate code bertumpu pada pakem kelompok ini: fungsi yang perlu kata dan saat dijelaskan sudah terlalu besar. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal refactoring (code smell: long method, god class, duplicate code dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi besaran dan hubungan kunci pada refactoring (code smell: long method, god class, duplicate code diambil kasus yang memuat refactoring (code smell: long method, lalu refactoring (code smell: long method, god class, duplicate code dikerjakan mengikuti pakem S pada SOLID: satu alasan untuk berubah sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data refactoring (code smell: long method dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga refactoring (code smell: long method, god class, duplicate code harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam besaran dan hubungan kunci pada refactoring (code smell: long method, god class, duplicate code. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar refactoring (code smell: long method, god class, duplicate code") dan subbab berikutnya ("Penerapan refactoring (code smell: long method, god class, duplicate code pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar refactoring (code smell: long method, god class, duplicate code" sebagai bekal masuk; tanpa bekal itu, refactoring (code smell: long method, god class, duplicate code kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan refactoring (code smell: long method, god class, duplicate code pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Pemrograman dan Bahasa Pemrograman, subbab ini menempati simpul yang menghubungkan besaran dan hubungan kunci pada refactoring (code smell: long method, god class, duplicate code dengan pakem PEP 8 adalah konvensi gaya Python; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada refactoring (code smell: long method, god class, duplicate code, kekeliruan khas pembaca adalah tertukar antara refactoring (code smell: long method dan god class, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>C. Penerapan refactoring (code smell: long method, god class, duplicate code pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan refactoring (code smell: long method, god class, duplicate code secara tepat dalam rangkaian besaran dan hubungan kunci pada refactoring (code smell: long method, god class, duplicate code. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok refactoring (code smell: long method tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan refactoring (code smell: long method dalam besaran dan hubungan kunci pada refactoring (code smell: long method, god class, duplicate code</li>
    <li>Pokok god class pada subbab ini</li>
    <li>Pokok duplicate code pada kasus nyata pada subbab ini</li>
    <li>Kerangka: angka ajaib diganti konstanta bernama; kerangka kerja terkait: kode baik: mudah dibaca, dipelihara, diperluas</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: refactoring (code smell: long method, god class, duplicate code dipahami mengikuti pakem kelompok Pola Desain dan Kode Bersih — S pada SOLID: satu alasan untuk berubah. Istilah penyusunnya — refactoring (code smell: long method; god class; duplicate code — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam besaran dan hubungan kunci pada refactoring (code smell: long method, god class, duplicate code. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada refactoring (code smell: long method, god class, duplicate code bertumpu pada pakem kelompok ini: fungsi yang perlu kata dan saat dijelaskan sudah terlalu besar. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal refactoring (code smell: long method, god class, duplicate code dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi besaran dan hubungan kunci pada refactoring (code smell: long method, god class, duplicate code diambil kasus yang memuat refactoring (code smell: long method, lalu refactoring (code smell: long method, god class, duplicate code dikerjakan mengikuti pakem komentar hanya menjelaskan mengapa, bukan apa sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data refactoring (code smell: long method dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga refactoring (code smell: long method, god class, duplicate code harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini besaran dan hubungan kunci pada refactoring (code smell: long method, god class, duplicate code dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Mekanisme refactoring (code smell: long method, god class, duplicate code langkah demi langkah") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan refactoring (code smell: long method, god class, duplicate code") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme refactoring (code smell: long method, god class, duplicate code langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, refactoring (code smell: long method, god class, duplicate code kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan refactoring (code smell: long method, god class, duplicate code", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Pemrograman dan Bahasa Pemrograman, subbab ini menempati simpul yang menghubungkan besaran dan hubungan kunci pada refactoring (code smell: long method, god class, duplicate code dengan pakem kode baik: mudah dibaca, dipelihara, diperluas; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada refactoring (code smell: long method, god class, duplicate code, kekeliruan khas pembaca adalah tertukar antara refactoring (code smell: long method dan god class, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>D. Teknik pengukuran yang terkait dengan refactoring (code smell: long method, god class, duplicate code</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan refactoring (code smell: long method, god class, duplicate code secara tepat dalam rangkaian besaran dan hubungan kunci pada refactoring (code smell: long method, god class, duplicate code. Pada akhir subbab, pembaca sanggup membedakan refactoring (code smell: long method dari god class dan memilih pendekatan yang tepat untuk masing-masing di dalam besaran dan hubungan kunci pada refactoring (code smell: long method, god class, duplicate code.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan refactoring (code smell: long method dalam besaran dan hubungan kunci pada refactoring (code smell: long method, god class, duplicate code</li>
    <li>Pokok god class pada subbab ini</li>
    <li>Pokok duplicate code pada subbab ini</li>
    <li>Kerangka: fungsi yang perlu kata dan saat dijelaskan sudah terlalu besar; kerangka kerja terkait: angka ajaib diganti konstanta bernama</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti refactoring (code smell: long method, god class, duplicate code sebagaimana dirumuskan pakem kelompok Pola Desain dan Kode Bersih: angka ajaib diganti konstanta bernama. Pembaca dikenalkan pada kosakata pokoknya — refactoring (code smell: long method; god class; duplicate code — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di besaran dan hubungan kunci pada refactoring (code smell: long method, god class, duplicate code, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur refactoring (code smell: long method, god class, duplicate code diringkas oleh pakem kelompok berikut: fungsi yang perlu kata dan saat dijelaskan sudah terlalu besar. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi refactoring (code smell: long method, god class, duplicate code pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus refactoring (code smell: long method dari awal sampai akhir: rumusan soal, penerapan pakem S pada SOLID: satu alasan untuk berubah pada refactoring (code smell: long method, god class, duplicate code, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data refactoring (code smell: long method yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang refactoring (code smell: long method, god class, duplicate code dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam besaran dan hubungan kunci pada refactoring (code smell: long method, god class, duplicate code. Ruang subbab sebelumnya ("Penerapan refactoring (code smell: long method, god class, duplicate code pada kasus nyata") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam refactoring (code smell: long method, god class, duplicate code") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan refactoring (code smell: long method, god class, duplicate code pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, refactoring (code smell: long method, god class, duplicate code kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam refactoring (code smell: long method, god class, duplicate code", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Pemrograman dan Bahasa Pemrograman ditopang oleh pakem komentar hanya menjelaskan mengapa, bukan apa; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil refactoring (code smell: long method, god class, duplicate code sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada refactoring (code smell: long method, god class, duplicate code rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam besaran dan hubungan kunci pada refactoring (code smell: long method, god class, duplicate code. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem fungsi yang perlu kata dan saat dijelaskan sudah terlalu besar, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>E. Perbandingan dengan pendekatan lain dalam refactoring (code smell: long method, god class, duplicate code</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan refactoring (code smell: long method, god class, duplicate code secara tepat dalam rangkaian besaran dan hubungan kunci pada refactoring (code smell: long method, god class, duplicate code. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil refactoring (code smell: long method dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam refactoring (code smell: long method dalam besaran dan hubungan kunci pada refactoring (code smell: long method, god class, duplicate code</li>
    <li>Pokok god class pada subbab ini</li>
    <li>Pokok duplicate code pada subbab ini</li>
    <li>Kerangka: komentar hanya menjelaskan mengapa, bukan apa; kerangka kerja terkait: fungsi yang perlu kata dan saat dijelaskan sudah terlalu besar</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah refactoring (code smell: long method, god class, duplicate code, dibaca persis dalam pakem kelompok Pola Desain dan Kode Bersih: angka ajaib diganti konstanta bernama. Unsur istilah yang menyusunnya (refactoring (code smell: long method; god class; duplicate code) diurai lebih dulu, sebab kekeliruan pada besaran dan hubungan kunci pada refactoring (code smell: long method, god class, duplicate code umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: S pada SOLID: satu alasan untuk berubah. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks refactoring (code smell: long method, god class, duplicate code.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada refactoring (code smell: long method, god class, duplicate code, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang besaran dan hubungan kunci pada refactoring (code smell: long method, god class, duplicate code yang memuat refactoring (code smell: long method: diketahui dan ditanyakan ditulis lebih dulu, pakem fungsi yang perlu kata dan saat dijelaskan sudah terlalu besar diterapkan pada refactoring (code smell: long method, god class, duplicate code baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada refactoring (code smell: long method diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada refactoring (code smell: long method, god class, duplicate code, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini besaran dan hubungan kunci pada refactoring (code smell: long method, god class, duplicate code dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan refactoring (code smell: long method, god class, duplicate code") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan refactoring (code smell: long method, god class, duplicate code" sebagai bekal masuk; tanpa bekal itu, refactoring (code smell: long method, god class, duplicate code kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal besaran dan hubungan kunci pada refactoring (code smell: long method, god class, duplicate code untuk dipakai pada bab berikutnya, "Bukti dan data mengenai aplikasi di industri". Pada peta cabang Pemrograman dan Bahasa Pemrograman, pokok ini bertumpu pada pakem komentar hanya menjelaskan mengapa, bukan apa dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 7: Bukti dan data mengenai aplikasi di industri</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Refactoring: Code Smell dan Teknik" (Bidang Ilmu Komputer, cabang Pemrograman dan Bahasa Pemrograman, kelompok Pola Desain dan Kode Bersih). Isi bab bergerak melalui pengertian aplikasi di industri dan kedudukannya dalam bab ini; Penerapan aplikasi di industri pada kasus nyata; Batas keabsahan dan kegagalan model aplikasi di industri; Teknik pengukuran yang terkait dengan aplikasi di industri. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan bukti dan data mengenai aplikasi di industri sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian aplikasi di industri dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi di industri secara tepat dalam rangkaian bukti dan data mengenai aplikasi di industri. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai aplikasi di industri — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian aplikasi di industri dalam bukti dan data mengenai aplikasi di industri</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: angka ajaib diganti konstanta bernama; kerangka kerja terkait: kode baik: mudah dibaca, dipelihara, diperluas</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aplikasi di industri sebagaimana dirumuskan pakem kelompok Pola Desain dan Kode Bersih: S pada SOLID: satu alasan untuk berubah. Pembaca dikenalkan pada kosakata pokoknya — aplikasi di industri — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di bukti dan data mengenai aplikasi di industri, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aplikasi di industri diringkas oleh pakem kelompok berikut: komentar hanya menjelaskan mengapa, bukan apa. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aplikasi di industri pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aplikasi di industri dari awal sampai akhir: rumusan soal, penerapan pakem angka ajaib diganti konstanta bernama pada aplikasi di industri, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aplikasi di industri yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aplikasi di industri dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini bukti dan data mengenai aplikasi di industri dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Penerapan aplikasi di industri pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, aplikasi di industri meletakkan bekal bagi seluruh rangkaian bukti dan data mengenai aplikasi di industri. Ke depan, hasilnya diteruskan ke "Penerapan aplikasi di industri pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Pemrograman dan Bahasa Pemrograman ditopang oleh pakem kode baik: mudah dibaca, dipelihara, diperluas; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aplikasi di industri sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>B. Penerapan aplikasi di industri pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi di industri secara tepat dalam rangkaian bukti dan data mengenai aplikasi di industri. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok aplikasi di industri tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan aplikasi di industri pada kasus nyata dalam bukti dan data mengenai aplikasi di industri</li>
    <li>Kerangka: komentar hanya menjelaskan mengapa, bukan apa; dimensi hitung terkait: angka ajaib diganti konstanta bernama</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi di industri, dibaca persis dalam pakem kelompok Pola Desain dan Kode Bersih: S pada SOLID: satu alasan untuk berubah. Istilah penyusunnya — aplikasi di industri — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam bukti dan data mengenai aplikasi di industri. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: komentar hanya menjelaskan mengapa, bukan apa. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi di industri.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi di industri, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang bukti dan data mengenai aplikasi di industri yang memuat aplikasi di industri: diketahui dan ditanyakan ditulis lebih dulu, pakem kode baik: mudah dibaca, dipelihara, diperluas diterapkan pada aplikasi di industri baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi di industri diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi di industri, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam bukti dan data mengenai aplikasi di industri. Ruang subbab sebelumnya ("Pengertian aplikasi di industri dan kedudukannya dalam bab ini") dan subbab berikutnya ("Batas keabsahan dan kegagalan model aplikasi di industri") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian aplikasi di industri dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, aplikasi di industri kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model aplikasi di industri", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Pemrograman dan Bahasa Pemrograman, pokok ini bertumpu pada pakem angka ajaib diganti konstanta bernama dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada aplikasi di industri ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (komentar hanya menjelaskan mengapa, bukan apa); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>C. Batas keabsahan dan kegagalan model aplikasi di industri</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi di industri secara tepat dalam rangkaian bukti dan data mengenai aplikasi di industri. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok aplikasi di industri tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam bukti dan data mengenai aplikasi di industri</li>
    <li>Pokok kegagalan model aplikasi di industri pada subbab ini</li>
    <li>Kerangka: PEP 8 adalah konvensi gaya Python; dimensi hitung terkait: S pada SOLID: satu alasan untuk berubah</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi di industri dipahami mengikuti pakem kelompok Pola Desain dan Kode Bersih — S pada SOLID: satu alasan untuk berubah. Istilah penyusunnya — aplikasi di industri — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam bukti dan data mengenai aplikasi di industri. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi di industri bertumpu pada pakem kelompok ini: komentar hanya menjelaskan mengapa, bukan apa. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi di industri dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi bukti dan data mengenai aplikasi di industri diambil kasus yang memuat aplikasi di industri, lalu aplikasi di industri dikerjakan mengikuti pakem kode baik: mudah dibaca, dipelihara, diperluas sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi di industri dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi di industri harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam bukti dan data mengenai aplikasi di industri. Ruang subbab sebelumnya ("Penerapan aplikasi di industri pada kasus nyata") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan aplikasi di industri") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan aplikasi di industri pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, aplikasi di industri kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan aplikasi di industri", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Pemrograman dan Bahasa Pemrograman, subbab ini menempati simpul yang menghubungkan bukti dan data mengenai aplikasi di industri dengan pakem angka ajaib diganti konstanta bernama; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>D. Teknik pengukuran yang terkait dengan aplikasi di industri</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi di industri secara tepat dalam rangkaian bukti dan data mengenai aplikasi di industri. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai aplikasi di industri — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan aplikasi di industri dalam bukti dan data mengenai aplikasi di industri</li>
    <li>Kerangka: PEP 8 adalah konvensi gaya Python; kerangka kerja terkait: kode baik: mudah dibaca, dipelihara, diperluas</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi di industri, dibaca persis dalam pakem kelompok Pola Desain dan Kode Bersih: S pada SOLID: satu alasan untuk berubah. Istilah penyusunnya — aplikasi di industri — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam bukti dan data mengenai aplikasi di industri. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: komentar hanya menjelaskan mengapa, bukan apa. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi di industri.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi di industri, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang bukti dan data mengenai aplikasi di industri yang memuat aplikasi di industri: diketahui dan ditanyakan ditulis lebih dulu, pakem angka ajaib diganti konstanta bernama diterapkan pada aplikasi di industri baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi di industri diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi di industri, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam bukti dan data mengenai aplikasi di industri. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model aplikasi di industri") dan subbab berikutnya ("Sintesis sementara mengenai aplikasi di industri") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model aplikasi di industri" sebagai bekal masuk; tanpa bekal itu, aplikasi di industri kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai aplikasi di industri", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Pemrograman dan Bahasa Pemrograman, pokok ini bertumpu pada pakem PEP 8 adalah konvensi gaya Python dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada aplikasi di industri ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (komentar hanya menjelaskan mengapa, bukan apa); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>E. Sintesis sementara mengenai aplikasi di industri</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi di industri secara tepat dalam rangkaian bukti dan data mengenai aplikasi di industri. Pada akhir subbab, pembaca sanggup membedakan aplikasi di industri dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam bukti dan data mengenai aplikasi di industri.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai aplikasi di industri dalam bukti dan data mengenai aplikasi di industri</li>
    <li>Kerangka: angka ajaib diganti konstanta bernama; kerangka kerja terkait: PEP 8 adalah konvensi gaya Python</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi di industri dipahami mengikuti pakem kelompok Pola Desain dan Kode Bersih — S pada SOLID: satu alasan untuk berubah. Unsur istilah yang menyusunnya (aplikasi di industri) diurai lebih dulu, sebab kekeliruan pada bukti dan data mengenai aplikasi di industri umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi di industri bertumpu pada pakem kelompok ini: kode baik: mudah dibaca, dipelihara, diperluas. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi di industri dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi bukti dan data mengenai aplikasi di industri diambil kasus yang memuat aplikasi di industri, lalu aplikasi di industri dikerjakan mengikuti pakem angka ajaib diganti konstanta bernama sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi di industri dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi di industri harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam bukti dan data mengenai aplikasi di industri. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan aplikasi di industri") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan aplikasi di industri" sebagai bekal masuk; tanpa bekal itu, aplikasi di industri kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal bukti dan data mengenai aplikasi di industri untuk dipakai pada bab berikutnya, "Studi kasus: aplikasi di industri pada sistem nyata". Dalam susunan cabang Pemrograman dan Bahasa Pemrograman, subbab ini menempati simpul yang menghubungkan bukti dan data mengenai aplikasi di industri dengan pakem PEP 8 adalah konvensi gaya Python; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 8: Studi kasus: aplikasi di industri pada sistem nyata</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Refactoring: Code Smell dan Teknik" (Bidang Ilmu Komputer, cabang Pemrograman dan Bahasa Pemrograman, kelompok Pola Desain dan Kode Bersih). Isi bab bergerak melalui pengertian aplikasi di industri dan kedudukannya dalam bab ini; Mekanisme aplikasi di industri langkah demi langkah; Bukti, data, dan contoh pendukung aplikasi di industri; Pertanyaan terbuka terkait aplikasi di industri. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan studi kasus: aplikasi di industri pada sistem nyata sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian aplikasi di industri dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi di industri secara tepat dalam rangkaian studi kasus: aplikasi di industri pada sistem nyata. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil aplikasi di industri dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian aplikasi di industri dalam studi kasus: aplikasi di industri pada sistem nyata</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: angka ajaib diganti konstanta bernama; kerangka kerja terkait: fungsi yang perlu kata dan saat dijelaskan sudah terlalu besar</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aplikasi di industri sebagaimana dirumuskan pakem kelompok Pola Desain dan Kode Bersih: komentar hanya menjelaskan mengapa, bukan apa. Unsur istilah yang menyusunnya (aplikasi di industri) diurai lebih dulu, sebab kekeliruan pada studi kasus: aplikasi di industri pada sistem nyata umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aplikasi di industri diringkas oleh pakem kelompok berikut: PEP 8 adalah konvensi gaya Python. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aplikasi di industri pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aplikasi di industri dari awal sampai akhir: rumusan soal, penerapan pakem S pada SOLID: satu alasan untuk berubah pada aplikasi di industri, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aplikasi di industri yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aplikasi di industri dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam studi kasus: aplikasi di industri pada sistem nyata. Ruang subbab berikutnya ("Mekanisme aplikasi di industri langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, aplikasi di industri meletakkan bekal bagi seluruh rangkaian studi kasus: aplikasi di industri pada sistem nyata. Ke depan, hasilnya diteruskan ke "Mekanisme aplikasi di industri langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Pemrograman dan Bahasa Pemrograman ditopang oleh pakem angka ajaib diganti konstanta bernama; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aplikasi di industri sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>B. Mekanisme aplikasi di industri langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi di industri secara tepat dalam rangkaian studi kasus: aplikasi di industri pada sistem nyata. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok aplikasi di industri tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme aplikasi di industri langkah demi langkah dalam studi kasus: aplikasi di industri pada sistem nyata</li>
    <li>Kerangka: kode baik: mudah dibaca, dipelihara, diperluas; kerangka kerja terkait: angka ajaib diganti konstanta bernama</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi di industri, dibaca persis dalam pakem kelompok Pola Desain dan Kode Bersih: angka ajaib diganti konstanta bernama. Istilah penyusunnya — aplikasi di industri — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam studi kasus: aplikasi di industri pada sistem nyata. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: S pada SOLID: satu alasan untuk berubah. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi di industri.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi di industri, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang studi kasus: aplikasi di industri pada sistem nyata yang memuat aplikasi di industri: diketahui dan ditanyakan ditulis lebih dulu, pakem komentar hanya menjelaskan mengapa, bukan apa diterapkan pada aplikasi di industri baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi di industri diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi di industri, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam studi kasus: aplikasi di industri pada sistem nyata. Ruang subbab sebelumnya ("Pengertian aplikasi di industri dan kedudukannya dalam bab ini") dan subbab berikutnya ("Bukti, data, dan contoh pendukung aplikasi di industri") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian aplikasi di industri dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, aplikasi di industri kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung aplikasi di industri", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Pemrograman dan Bahasa Pemrograman, pokok ini bertumpu pada pakem PEP 8 adalah konvensi gaya Python dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada aplikasi di industri ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (S pada SOLID: satu alasan untuk berubah); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>C. Bukti, data, dan contoh pendukung aplikasi di industri</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi di industri secara tepat dalam rangkaian studi kasus: aplikasi di industri pada sistem nyata. Pada akhir subbab, pembaca sanggup membedakan aplikasi di industri dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam studi kasus: aplikasi di industri pada sistem nyata.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam studi kasus: aplikasi di industri pada sistem nyata</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung aplikasi di industri pada subbab ini</li>
    <li>Kerangka: angka ajaib diganti konstanta bernama; kerangka kerja terkait: kode baik: mudah dibaca, dipelihara, diperluas</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi di industri dipahami mengikuti pakem kelompok Pola Desain dan Kode Bersih — fungsi yang perlu kata dan saat dijelaskan sudah terlalu besar. Unsur istilah yang menyusunnya (aplikasi di industri) diurai lebih dulu, sebab kekeliruan pada studi kasus: aplikasi di industri pada sistem nyata umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi di industri bertumpu pada pakem kelompok ini: angka ajaib diganti konstanta bernama. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi di industri dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi studi kasus: aplikasi di industri pada sistem nyata diambil kasus yang memuat aplikasi di industri, lalu aplikasi di industri dikerjakan mengikuti pakem PEP 8 adalah konvensi gaya Python sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi di industri dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi di industri harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam studi kasus: aplikasi di industri pada sistem nyata. Ruang subbab sebelumnya ("Mekanisme aplikasi di industri langkah demi langkah") dan subbab berikutnya ("Pertanyaan terbuka terkait aplikasi di industri") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme aplikasi di industri langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, aplikasi di industri kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait aplikasi di industri", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Pemrograman dan Bahasa Pemrograman, subbab ini menempati simpul yang menghubungkan studi kasus: aplikasi di industri pada sistem nyata dengan pakem komentar hanya menjelaskan mengapa, bukan apa; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>D. Pertanyaan terbuka terkait aplikasi di industri</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi di industri secara tepat dalam rangkaian studi kasus: aplikasi di industri pada sistem nyata. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai aplikasi di industri — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait aplikasi di industri dalam studi kasus: aplikasi di industri pada sistem nyata</li>
    <li>Kerangka: S pada SOLID: satu alasan untuk berubah; dimensi hitung terkait: fungsi yang perlu kata dan saat dijelaskan sudah terlalu besar</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi di industri dipahami mengikuti pakem kelompok Pola Desain dan Kode Bersih — kode baik: mudah dibaca, dipelihara, diperluas. Istilah penyusunnya — aplikasi di industri — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam studi kasus: aplikasi di industri pada sistem nyata. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi di industri bertumpu pada pakem kelompok ini: fungsi yang perlu kata dan saat dijelaskan sudah terlalu besar. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi di industri dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi studi kasus: aplikasi di industri pada sistem nyata diambil kasus yang memuat aplikasi di industri, lalu aplikasi di industri dikerjakan mengikuti pakem komentar hanya menjelaskan mengapa, bukan apa sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi di industri dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi di industri harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini studi kasus: aplikasi di industri pada sistem nyata dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung aplikasi di industri") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan aplikasi di industri") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung aplikasi di industri" sebagai bekal masuk; tanpa bekal itu, aplikasi di industri kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan aplikasi di industri", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Pemrograman dan Bahasa Pemrograman, subbab ini menempati simpul yang menghubungkan studi kasus: aplikasi di industri pada sistem nyata dengan pakem angka ajaib diganti konstanta bernama; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>E. Teknik pengukuran yang terkait dengan aplikasi di industri</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi di industri secara tepat dalam rangkaian studi kasus: aplikasi di industri pada sistem nyata. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok aplikasi di industri tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan aplikasi di industri dalam studi kasus: aplikasi di industri pada sistem nyata</li>
    <li>Kerangka: komentar hanya menjelaskan mengapa, bukan apa; kerangka kerja terkait: PEP 8 adalah konvensi gaya Python</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aplikasi di industri sebagaimana dirumuskan pakem kelompok Pola Desain dan Kode Bersih: kode baik: mudah dibaca, dipelihara, diperluas. Istilah penyusunnya — aplikasi di industri — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam studi kasus: aplikasi di industri pada sistem nyata. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aplikasi di industri diringkas oleh pakem kelompok berikut: PEP 8 adalah konvensi gaya Python. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aplikasi di industri pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aplikasi di industri dari awal sampai akhir: rumusan soal, penerapan pakem fungsi yang perlu kata dan saat dijelaskan sudah terlalu besar pada aplikasi di industri, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aplikasi di industri yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aplikasi di industri dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini studi kasus: aplikasi di industri pada sistem nyata dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait aplikasi di industri") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam aplikasi di industri") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait aplikasi di industri" sebagai bekal masuk; tanpa bekal itu, aplikasi di industri kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam aplikasi di industri", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Pemrograman dan Bahasa Pemrograman ditopang oleh pakem angka ajaib diganti konstanta bernama; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aplikasi di industri sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada aplikasi di industri rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam studi kasus: aplikasi di industri pada sistem nyata. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem PEP 8 adalah konvensi gaya Python, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>F. Perbandingan dengan pendekatan lain dalam aplikasi di industri</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi di industri secara tepat dalam rangkaian studi kasus: aplikasi di industri pada sistem nyata. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil aplikasi di industri dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam aplikasi di industri dalam studi kasus: aplikasi di industri pada sistem nyata</li>
    <li>Kerangka: kode baik: mudah dibaca, dipelihara, diperluas; kerangka kerja terkait: komentar hanya menjelaskan mengapa, bukan apa</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aplikasi di industri sebagaimana dirumuskan pakem kelompok Pola Desain dan Kode Bersih: fungsi yang perlu kata dan saat dijelaskan sudah terlalu besar. Istilah penyusunnya — aplikasi di industri — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam studi kasus: aplikasi di industri pada sistem nyata. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aplikasi di industri diringkas oleh pakem kelompok berikut: angka ajaib diganti konstanta bernama. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aplikasi di industri pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aplikasi di industri dari awal sampai akhir: rumusan soal, penerapan pakem kode baik: mudah dibaca, dipelihara, diperluas pada aplikasi di industri, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aplikasi di industri yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aplikasi di industri dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini studi kasus: aplikasi di industri pada sistem nyata dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan aplikasi di industri") dan subbab berikutnya ("Sintesis sementara mengenai aplikasi di industri") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan aplikasi di industri" sebagai bekal masuk; tanpa bekal itu, aplikasi di industri kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai aplikasi di industri", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Pemrograman dan Bahasa Pemrograman ditopang oleh pakem PEP 8 adalah konvensi gaya Python; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aplikasi di industri sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>G. Sintesis sementara mengenai aplikasi di industri</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi di industri secara tepat dalam rangkaian studi kasus: aplikasi di industri pada sistem nyata. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok aplikasi di industri tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai aplikasi di industri dalam studi kasus: aplikasi di industri pada sistem nyata</li>
    <li>Kerangka: angka ajaib diganti konstanta bernama; kerangka kerja terkait: fungsi yang perlu kata dan saat dijelaskan sudah terlalu besar</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi di industri dipahami mengikuti pakem kelompok Pola Desain dan Kode Bersih — PEP 8 adalah konvensi gaya Python. Istilah penyusunnya — aplikasi di industri — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam studi kasus: aplikasi di industri pada sistem nyata. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi di industri bertumpu pada pakem kelompok ini: fungsi yang perlu kata dan saat dijelaskan sudah terlalu besar. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi di industri dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi studi kasus: aplikasi di industri pada sistem nyata diambil kasus yang memuat aplikasi di industri, lalu aplikasi di industri dikerjakan mengikuti pakem kode baik: mudah dibaca, dipelihara, diperluas sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi di industri dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi di industri harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini studi kasus: aplikasi di industri pada sistem nyata dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam aplikasi di industri") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Perbandingan dengan pendekatan lain dalam aplikasi di industri" sebagai bekal masuk; tanpa bekal itu, aplikasi di industri kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal studi kasus: aplikasi di industri pada sistem nyata untuk dipakai pada bab berikutnya, "Teknik analisis terkait refactoring (code smell: long method, god class, duplicate code". Dalam susunan cabang Pemrograman dan Bahasa Pemrograman, subbab ini menempati simpul yang menghubungkan studi kasus: aplikasi di industri pada sistem nyata dengan pakem komentar hanya menjelaskan mengapa, bukan apa; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 9: Teknik analisis terkait refactoring (code smell: long method, god class, duplicate code</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Refactoring: Code Smell dan Teknik" (Bidang Ilmu Komputer, cabang Pemrograman dan Bahasa Pemrograman, kelompok Pola Desain dan Kode Bersih). Isi bab bergerak melalui besaran penentu dan hubungan dasar refactoring (code smell: long method, god class, duplicate code; Mekanisme refactoring (code smell: long method, god class, duplicate code langkah demi langkah; Penerapan refactoring (code smell: long method, god class, duplicate code pada kasus nyata; Salah tafsir yang lazim mengenai refactoring (code smell: long method, god class, duplicate code. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan teknik analisis terkait refactoring (code smell: long method, god class, duplicate code sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar refactoring (code smell: long method, god class, duplicate code</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan refactoring (code smell: long method, god class, duplicate code secara tepat dalam rangkaian teknik analisis terkait refactoring (code smell: long method, god class, duplicate code. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil refactoring (code smell: long method dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam teknik analisis terkait refactoring (code smell: long method, god class, duplicate code</li>
    <li>Pokok hubungan dasar refactoring (code smell: long method pada subbab ini</li>
    <li>Pokok god class pada subbab ini</li>
    <li>Kerangka: angka ajaib diganti konstanta bernama; kerangka kerja terkait: PEP 8 adalah konvensi gaya Python</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah refactoring (code smell: long method, god class, duplicate code, dibaca persis dalam pakem kelompok Pola Desain dan Kode Bersih: fungsi yang perlu kata dan saat dijelaskan sudah terlalu besar. Pembaca dikenalkan pada kosakata pokoknya — refactoring (code smell: long method; god class; duplicate code — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di teknik analisis terkait refactoring (code smell: long method, god class, duplicate code, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: komentar hanya menjelaskan mengapa, bukan apa. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks refactoring (code smell: long method, god class, duplicate code.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada refactoring (code smell: long method, god class, duplicate code, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang teknik analisis terkait refactoring (code smell: long method, god class, duplicate code yang memuat refactoring (code smell: long method: diketahui dan ditanyakan ditulis lebih dulu, pakem S pada SOLID: satu alasan untuk berubah diterapkan pada refactoring (code smell: long method, god class, duplicate code baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada refactoring (code smell: long method diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada refactoring (code smell: long method, god class, duplicate code, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam teknik analisis terkait refactoring (code smell: long method, god class, duplicate code. Ruang subbab berikutnya ("Mekanisme refactoring (code smell: long method, god class, duplicate code langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, refactoring (code smell: long method, god class, duplicate code meletakkan bekal bagi seluruh rangkaian teknik analisis terkait refactoring (code smell: long method, god class, duplicate code. Ke depan, hasilnya diteruskan ke "Mekanisme refactoring (code smell: long method, god class, duplicate code langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Pemrograman dan Bahasa Pemrograman, pokok ini bertumpu pada pakem angka ajaib diganti konstanta bernama dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada refactoring (code smell: long method, god class, duplicate code ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (komentar hanya menjelaskan mengapa, bukan apa); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>B. Mekanisme refactoring (code smell: long method, god class, duplicate code langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan refactoring (code smell: long method, god class, duplicate code secara tepat dalam rangkaian teknik analisis terkait refactoring (code smell: long method, god class, duplicate code. Pada akhir subbab, pembaca sanggup membedakan refactoring (code smell: long method dari god class dan memilih pendekatan yang tepat untuk masing-masing di dalam teknik analisis terkait refactoring (code smell: long method, god class, duplicate code.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme refactoring (code smell: long method dalam teknik analisis terkait refactoring (code smell: long method, god class, duplicate code</li>
    <li>Pokok god class pada subbab ini</li>
    <li>Pokok duplicate code langkah demi langkah pada subbab ini</li>
    <li>Kerangka: S pada SOLID: satu alasan untuk berubah; dimensi hitung terkait: PEP 8 adalah konvensi gaya Python</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah refactoring (code smell: long method, god class, duplicate code, dibaca persis dalam pakem kelompok Pola Desain dan Kode Bersih: komentar hanya menjelaskan mengapa, bukan apa. Istilah penyusunnya — refactoring (code smell: long method; god class; duplicate code — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam teknik analisis terkait refactoring (code smell: long method, god class, duplicate code. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: S pada SOLID: satu alasan untuk berubah. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks refactoring (code smell: long method, god class, duplicate code.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada refactoring (code smell: long method, god class, duplicate code, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang teknik analisis terkait refactoring (code smell: long method, god class, duplicate code yang memuat refactoring (code smell: long method: diketahui dan ditanyakan ditulis lebih dulu, pakem angka ajaib diganti konstanta bernama diterapkan pada refactoring (code smell: long method, god class, duplicate code baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada refactoring (code smell: long method diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada refactoring (code smell: long method, god class, duplicate code, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam teknik analisis terkait refactoring (code smell: long method, god class, duplicate code. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar refactoring (code smell: long method, god class, duplicate code") dan subbab berikutnya ("Penerapan refactoring (code smell: long method, god class, duplicate code pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar refactoring (code smell: long method, god class, duplicate code" sebagai bekal masuk; tanpa bekal itu, refactoring (code smell: long method, god class, duplicate code kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan refactoring (code smell: long method, god class, duplicate code pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Pemrograman dan Bahasa Pemrograman, pokok ini bertumpu pada pakem fungsi yang perlu kata dan saat dijelaskan sudah terlalu besar dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada refactoring (code smell: long method, god class, duplicate code ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (S pada SOLID: satu alasan untuk berubah); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>C. Penerapan refactoring (code smell: long method, god class, duplicate code pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan refactoring (code smell: long method, god class, duplicate code secara tepat dalam rangkaian teknik analisis terkait refactoring (code smell: long method, god class, duplicate code. Pada akhir subbab, pembaca sanggup membedakan refactoring (code smell: long method dari god class dan memilih pendekatan yang tepat untuk masing-masing di dalam teknik analisis terkait refactoring (code smell: long method, god class, duplicate code.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan refactoring (code smell: long method dalam teknik analisis terkait refactoring (code smell: long method, god class, duplicate code</li>
    <li>Pokok god class pada subbab ini</li>
    <li>Pokok duplicate code pada kasus nyata pada subbab ini</li>
    <li>Kerangka: S pada SOLID: satu alasan untuk berubah; kerangka kerja terkait: fungsi yang perlu kata dan saat dijelaskan sudah terlalu besar</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah refactoring (code smell: long method, god class, duplicate code, dibaca persis dalam pakem kelompok Pola Desain dan Kode Bersih: angka ajaib diganti konstanta bernama. Pembaca dikenalkan pada kosakata pokoknya — refactoring (code smell: long method; god class; duplicate code — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di teknik analisis terkait refactoring (code smell: long method, god class, duplicate code, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: kode baik: mudah dibaca, dipelihara, diperluas. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks refactoring (code smell: long method, god class, duplicate code.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada refactoring (code smell: long method, god class, duplicate code, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang teknik analisis terkait refactoring (code smell: long method, god class, duplicate code yang memuat refactoring (code smell: long method: diketahui dan ditanyakan ditulis lebih dulu, pakem S pada SOLID: satu alasan untuk berubah diterapkan pada refactoring (code smell: long method, god class, duplicate code baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada refactoring (code smell: long method diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada refactoring (code smell: long method, god class, duplicate code, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini teknik analisis terkait refactoring (code smell: long method, god class, duplicate code dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Mekanisme refactoring (code smell: long method, god class, duplicate code langkah demi langkah") dan subbab berikutnya ("Salah tafsir yang lazim mengenai refactoring (code smell: long method, god class, duplicate code") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme refactoring (code smell: long method, god class, duplicate code langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, refactoring (code smell: long method, god class, duplicate code kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai refactoring (code smell: long method, god class, duplicate code", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Pemrograman dan Bahasa Pemrograman, pokok ini bertumpu pada pakem fungsi yang perlu kata dan saat dijelaskan sudah terlalu besar dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada refactoring (code smell: long method, god class, duplicate code ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (kode baik: mudah dibaca, dipelihara, diperluas); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>D. Salah tafsir yang lazim mengenai refactoring (code smell: long method, god class, duplicate code</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan refactoring (code smell: long method, god class, duplicate code secara tepat dalam rangkaian teknik analisis terkait refactoring (code smell: long method, god class, duplicate code. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil refactoring (code smell: long method dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai refactoring (code smell: long method dalam teknik analisis terkait refactoring (code smell: long method, god class, duplicate code</li>
    <li>Pokok god class pada subbab ini</li>
    <li>Pokok duplicate code pada subbab ini</li>
    <li>Kerangka: kode baik: mudah dibaca, dipelihara, diperluas; kerangka kerja terkait: S pada SOLID: satu alasan untuk berubah</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: refactoring (code smell: long method, god class, duplicate code dipahami mengikuti pakem kelompok Pola Desain dan Kode Bersih — kode baik: mudah dibaca, dipelihara, diperluas. Unsur istilah yang menyusunnya (refactoring (code smell: long method; god class; duplicate code) diurai lebih dulu, sebab kekeliruan pada teknik analisis terkait refactoring (code smell: long method, god class, duplicate code umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada refactoring (code smell: long method, god class, duplicate code bertumpu pada pakem kelompok ini: PEP 8 adalah konvensi gaya Python. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal refactoring (code smell: long method, god class, duplicate code dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi teknik analisis terkait refactoring (code smell: long method, god class, duplicate code diambil kasus yang memuat refactoring (code smell: long method, lalu refactoring (code smell: long method, god class, duplicate code dikerjakan mengikuti pakem fungsi yang perlu kata dan saat dijelaskan sudah terlalu besar sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data refactoring (code smell: long method dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga refactoring (code smell: long method, god class, duplicate code harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam teknik analisis terkait refactoring (code smell: long method, god class, duplicate code. Ruang subbab sebelumnya ("Penerapan refactoring (code smell: long method, god class, duplicate code pada kasus nyata") dan subbab berikutnya ("Pertanyaan terbuka terkait refactoring (code smell: long method, god class, duplicate code") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan refactoring (code smell: long method, god class, duplicate code pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, refactoring (code smell: long method, god class, duplicate code kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait refactoring (code smell: long method, god class, duplicate code", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Pemrograman dan Bahasa Pemrograman, subbab ini menempati simpul yang menghubungkan teknik analisis terkait refactoring (code smell: long method, god class, duplicate code dengan pakem S pada SOLID: satu alasan untuk berubah; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada refactoring (code smell: long method, god class, duplicate code, kekeliruan khas pembaca adalah tertukar antara refactoring (code smell: long method dan god class, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>E. Pertanyaan terbuka terkait refactoring (code smell: long method, god class, duplicate code</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan refactoring (code smell: long method, god class, duplicate code secara tepat dalam rangkaian teknik analisis terkait refactoring (code smell: long method, god class, duplicate code. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok refactoring (code smell: long method tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait refactoring (code smell: long method dalam teknik analisis terkait refactoring (code smell: long method, god class, duplicate code</li>
    <li>Pokok god class pada subbab ini</li>
    <li>Pokok duplicate code pada subbab ini</li>
    <li>Kerangka: S pada SOLID: satu alasan untuk berubah; kerangka kerja terkait: PEP 8 adalah konvensi gaya Python</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti refactoring (code smell: long method, god class, duplicate code sebagaimana dirumuskan pakem kelompok Pola Desain dan Kode Bersih: PEP 8 adalah konvensi gaya Python. Pembaca dikenalkan pada kosakata pokoknya — refactoring (code smell: long method; god class; duplicate code — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di teknik analisis terkait refactoring (code smell: long method, god class, duplicate code, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur refactoring (code smell: long method, god class, duplicate code diringkas oleh pakem kelompok berikut: S pada SOLID: satu alasan untuk berubah. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi refactoring (code smell: long method, god class, duplicate code pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus refactoring (code smell: long method dari awal sampai akhir: rumusan soal, penerapan pakem fungsi yang perlu kata dan saat dijelaskan sudah terlalu besar pada refactoring (code smell: long method, god class, duplicate code, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data refactoring (code smell: long method yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang refactoring (code smell: long method, god class, duplicate code dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini teknik analisis terkait refactoring (code smell: long method, god class, duplicate code dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai refactoring (code smell: long method, god class, duplicate code") dan subbab berikutnya ("Sejarah singkat pemahaman tentang refactoring (code smell: long method, god class, duplicate code") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai refactoring (code smell: long method, god class, duplicate code" sebagai bekal masuk; tanpa bekal itu, refactoring (code smell: long method, god class, duplicate code kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang refactoring (code smell: long method, god class, duplicate code", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Pemrograman dan Bahasa Pemrograman ditopang oleh pakem angka ajaib diganti konstanta bernama; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil refactoring (code smell: long method, god class, duplicate code sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>F. Sejarah singkat pemahaman tentang refactoring (code smell: long method, god class, duplicate code</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan refactoring (code smell: long method, god class, duplicate code secara tepat dalam rangkaian teknik analisis terkait refactoring (code smell: long method, god class, duplicate code. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai refactoring (code smell: long method — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang refactoring (code smell: long method dalam teknik analisis terkait refactoring (code smell: long method, god class, duplicate code</li>
    <li>Pokok god class pada subbab ini</li>
    <li>Pokok duplicate code pada subbab ini</li>
    <li>Kerangka: angka ajaib diganti konstanta bernama; dimensi hitung terkait: PEP 8 adalah konvensi gaya Python</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah refactoring (code smell: long method, god class, duplicate code, dibaca persis dalam pakem kelompok Pola Desain dan Kode Bersih: PEP 8 adalah konvensi gaya Python. Pembaca dikenalkan pada kosakata pokoknya — refactoring (code smell: long method; god class; duplicate code — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di teknik analisis terkait refactoring (code smell: long method, god class, duplicate code, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: kode baik: mudah dibaca, dipelihara, diperluas. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks refactoring (code smell: long method, god class, duplicate code.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada refactoring (code smell: long method, god class, duplicate code, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang teknik analisis terkait refactoring (code smell: long method, god class, duplicate code yang memuat refactoring (code smell: long method: diketahui dan ditanyakan ditulis lebih dulu, pakem angka ajaib diganti konstanta bernama diterapkan pada refactoring (code smell: long method, god class, duplicate code baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada refactoring (code smell: long method diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada refactoring (code smell: long method, god class, duplicate code, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam teknik analisis terkait refactoring (code smell: long method, god class, duplicate code. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait refactoring (code smell: long method, god class, duplicate code") dan subbab berikutnya ("Sintesis sementara mengenai refactoring (code smell: long method, god class, duplicate code") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait refactoring (code smell: long method, god class, duplicate code" sebagai bekal masuk; tanpa bekal itu, refactoring (code smell: long method, god class, duplicate code kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai refactoring (code smell: long method, god class, duplicate code", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Pemrograman dan Bahasa Pemrograman, pokok ini bertumpu pada pakem komentar hanya menjelaskan mengapa, bukan apa dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>G. Sintesis sementara mengenai refactoring (code smell: long method, god class, duplicate code</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan refactoring (code smell: long method, god class, duplicate code secara tepat dalam rangkaian teknik analisis terkait refactoring (code smell: long method, god class, duplicate code. Pada akhir subbab, pembaca sanggup membedakan refactoring (code smell: long method dari god class dan memilih pendekatan yang tepat untuk masing-masing di dalam teknik analisis terkait refactoring (code smell: long method, god class, duplicate code.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai refactoring (code smell: long method dalam teknik analisis terkait refactoring (code smell: long method, god class, duplicate code</li>
    <li>Pokok god class pada subbab ini</li>
    <li>Pokok duplicate code pada subbab ini</li>
    <li>Kerangka: angka ajaib diganti konstanta bernama; kerangka kerja terkait: komentar hanya menjelaskan mengapa, bukan apa</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti refactoring (code smell: long method, god class, duplicate code sebagaimana dirumuskan pakem kelompok Pola Desain dan Kode Bersih: S pada SOLID: satu alasan untuk berubah. Pembaca dikenalkan pada kosakata pokoknya — refactoring (code smell: long method; god class; duplicate code — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di teknik analisis terkait refactoring (code smell: long method, god class, duplicate code, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur refactoring (code smell: long method, god class, duplicate code diringkas oleh pakem kelompok berikut: angka ajaib diganti konstanta bernama. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi refactoring (code smell: long method, god class, duplicate code pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus refactoring (code smell: long method dari awal sampai akhir: rumusan soal, penerapan pakem fungsi yang perlu kata dan saat dijelaskan sudah terlalu besar pada refactoring (code smell: long method, god class, duplicate code, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data refactoring (code smell: long method yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang refactoring (code smell: long method, god class, duplicate code dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam teknik analisis terkait refactoring (code smell: long method, god class, duplicate code. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang refactoring (code smell: long method, god class, duplicate code") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang refactoring (code smell: long method, god class, duplicate code" sebagai bekal masuk; tanpa bekal itu, refactoring (code smell: long method, god class, duplicate code kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal teknik analisis terkait refactoring (code smell: long method, god class, duplicate code untuk dipakai pada bab berikutnya, "Bukti dan data mengenai aplikasi: maintainability, tech debt)". Kedudukan subbab ini pada cabang Pemrograman dan Bahasa Pemrograman ditopang oleh pakem komentar hanya menjelaskan mengapa, bukan apa; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil refactoring (code smell: long method, god class, duplicate code sebagai bahan mentahnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 10: Bukti dan data mengenai aplikasi: maintainability, tech debt)</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Refactoring: Code Smell dan Teknik" (Bidang Ilmu Komputer, cabang Pemrograman dan Bahasa Pemrograman, kelompok Pola Desain dan Kode Bersih). Isi bab bergerak melalui pengertian aplikasi: maintainability, tech debt) dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar aplikasi: maintainability, tech debt); Bukti, data, dan contoh pendukung aplikasi: maintainability, tech debt); Penerapan aplikasi: maintainability, tech debt) pada kasus nyata. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan bukti dan data mengenai aplikasi: maintainability, tech debt) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian aplikasi: maintainability, tech debt) dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi: maintainability, tech debt) secara tepat dalam rangkaian bukti dan data mengenai aplikasi: maintainability, tech debt). Pada akhir subbab, pembaca sanggup membedakan aplikasi: maintainability dari tech debt) dan memilih pendekatan yang tepat untuk masing-masing di dalam bukti dan data mengenai aplikasi: maintainability, tech debt).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian aplikasi: maintainability dalam bukti dan data mengenai aplikasi: maintainability, tech debt)</li>
    <li>Pokok tech debt) pada subbab ini</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: S pada SOLID: satu alasan untuk berubah; kerangka kerja terkait: angka ajaib diganti konstanta bernama</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aplikasi: maintainability, tech debt) sebagaimana dirumuskan pakem kelompok Pola Desain dan Kode Bersih: fungsi yang perlu kata dan saat dijelaskan sudah terlalu besar. Istilah penyusunnya — aplikasi: maintainability; tech debt) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam bukti dan data mengenai aplikasi: maintainability, tech debt). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aplikasi: maintainability, tech debt) diringkas oleh pakem kelompok berikut: PEP 8 adalah konvensi gaya Python. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aplikasi: maintainability, tech debt) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aplikasi: maintainability dari awal sampai akhir: rumusan soal, penerapan pakem kode baik: mudah dibaca, dipelihara, diperluas pada aplikasi: maintainability, tech debt), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aplikasi: maintainability yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aplikasi: maintainability, tech debt) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam bukti dan data mengenai aplikasi: maintainability, tech debt). Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar aplikasi: maintainability, tech debt)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, aplikasi: maintainability, tech debt) meletakkan bekal bagi seluruh rangkaian bukti dan data mengenai aplikasi: maintainability, tech debt). Ke depan, hasilnya diteruskan ke "Besaran penentu dan hubungan dasar aplikasi: maintainability, tech debt)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Pemrograman dan Bahasa Pemrograman ditopang oleh pakem komentar hanya menjelaskan mengapa, bukan apa; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aplikasi: maintainability, tech debt) sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar aplikasi: maintainability, tech debt)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi: maintainability, tech debt) secara tepat dalam rangkaian bukti dan data mengenai aplikasi: maintainability, tech debt). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai aplikasi: maintainability — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam bukti dan data mengenai aplikasi: maintainability, tech debt)</li>
    <li>Pokok hubungan dasar aplikasi: maintainability pada subbab ini</li>
    <li>Pokok tech debt) pada subbab ini</li>
    <li>Kerangka: S pada SOLID: satu alasan untuk berubah; dimensi hitung terkait: fungsi yang perlu kata dan saat dijelaskan sudah terlalu besar</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi: maintainability, tech debt) dipahami mengikuti pakem kelompok Pola Desain dan Kode Bersih — fungsi yang perlu kata dan saat dijelaskan sudah terlalu besar. Unsur istilah yang menyusunnya (aplikasi: maintainability; tech debt)) diurai lebih dulu, sebab kekeliruan pada bukti dan data mengenai aplikasi: maintainability, tech debt) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi: maintainability, tech debt) bertumpu pada pakem kelompok ini: PEP 8 adalah konvensi gaya Python. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi: maintainability, tech debt) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi bukti dan data mengenai aplikasi: maintainability, tech debt) diambil kasus yang memuat aplikasi: maintainability, lalu aplikasi: maintainability, tech debt) dikerjakan mengikuti pakem komentar hanya menjelaskan mengapa, bukan apa sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi: maintainability dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi: maintainability, tech debt) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam bukti dan data mengenai aplikasi: maintainability, tech debt). Ruang subbab sebelumnya ("Pengertian aplikasi: maintainability, tech debt) dan kedudukannya dalam bab ini") dan subbab berikutnya ("Bukti, data, dan contoh pendukung aplikasi: maintainability, tech debt)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian aplikasi: maintainability, tech debt) dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, aplikasi: maintainability, tech debt) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung aplikasi: maintainability, tech debt)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Pemrograman dan Bahasa Pemrograman, subbab ini menempati simpul yang menghubungkan bukti dan data mengenai aplikasi: maintainability, tech debt) dengan pakem angka ajaib diganti konstanta bernama; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada aplikasi: maintainability, tech debt), kekeliruan khas pembaca adalah tertukar antara aplikasi: maintainability dan tech debt), serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>C. Bukti, data, dan contoh pendukung aplikasi: maintainability, tech debt)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi: maintainability, tech debt) secara tepat dalam rangkaian bukti dan data mengenai aplikasi: maintainability, tech debt). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok aplikasi: maintainability tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam bukti dan data mengenai aplikasi: maintainability, tech debt)</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung aplikasi: maintainability pada subbab ini</li>
    <li>Kerangka: kode baik: mudah dibaca, dipelihara, diperluas; dimensi hitung terkait: komentar hanya menjelaskan mengapa, bukan apa</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi: maintainability, tech debt) dipahami mengikuti pakem kelompok Pola Desain dan Kode Bersih — angka ajaib diganti konstanta bernama. Unsur istilah yang menyusunnya (aplikasi: maintainability; tech debt)) diurai lebih dulu, sebab kekeliruan pada bukti dan data mengenai aplikasi: maintainability, tech debt) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi: maintainability, tech debt) bertumpu pada pakem kelompok ini: S pada SOLID: satu alasan untuk berubah. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi: maintainability, tech debt) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi bukti dan data mengenai aplikasi: maintainability, tech debt) diambil kasus yang memuat aplikasi: maintainability, lalu aplikasi: maintainability, tech debt) dikerjakan mengikuti pakem fungsi yang perlu kata dan saat dijelaskan sudah terlalu besar sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi: maintainability dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi: maintainability, tech debt) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini bukti dan data mengenai aplikasi: maintainability, tech debt) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar aplikasi: maintainability, tech debt)") dan subbab berikutnya ("Penerapan aplikasi: maintainability, tech debt) pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar aplikasi: maintainability, tech debt)" sebagai bekal masuk; tanpa bekal itu, aplikasi: maintainability, tech debt) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan aplikasi: maintainability, tech debt) pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Pemrograman dan Bahasa Pemrograman, subbab ini menempati simpul yang menghubungkan bukti dan data mengenai aplikasi: maintainability, tech debt) dengan pakem PEP 8 adalah konvensi gaya Python; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>D. Penerapan aplikasi: maintainability, tech debt) pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi: maintainability, tech debt) secara tepat dalam rangkaian bukti dan data mengenai aplikasi: maintainability, tech debt). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil aplikasi: maintainability dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan aplikasi: maintainability dalam bukti dan data mengenai aplikasi: maintainability, tech debt)</li>
    <li>Pokok tech debt) pada kasus nyata pada subbab ini</li>
    <li>Kerangka: S pada SOLID: satu alasan untuk berubah; dimensi hitung terkait: PEP 8 adalah konvensi gaya Python</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi: maintainability, tech debt) dipahami mengikuti pakem kelompok Pola Desain dan Kode Bersih — PEP 8 adalah konvensi gaya Python. Pembaca dikenalkan pada kosakata pokoknya — aplikasi: maintainability; tech debt) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di bukti dan data mengenai aplikasi: maintainability, tech debt), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi: maintainability, tech debt) bertumpu pada pakem kelompok ini: S pada SOLID: satu alasan untuk berubah. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi: maintainability, tech debt) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi bukti dan data mengenai aplikasi: maintainability, tech debt) diambil kasus yang memuat aplikasi: maintainability, lalu aplikasi: maintainability, tech debt) dikerjakan mengikuti pakem kode baik: mudah dibaca, dipelihara, diperluas sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi: maintainability dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi: maintainability, tech debt) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam bukti dan data mengenai aplikasi: maintainability, tech debt). Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung aplikasi: maintainability, tech debt)") dan subbab berikutnya ("Salah tafsir yang lazim mengenai aplikasi: maintainability, tech debt)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung aplikasi: maintainability, tech debt)" sebagai bekal masuk; tanpa bekal itu, aplikasi: maintainability, tech debt) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai aplikasi: maintainability, tech debt)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Pemrograman dan Bahasa Pemrograman, subbab ini menempati simpul yang menghubungkan bukti dan data mengenai aplikasi: maintainability, tech debt) dengan pakem angka ajaib diganti konstanta bernama; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada aplikasi: maintainability, tech debt), kekeliruan khas pembaca adalah tertukar antara aplikasi: maintainability dan tech debt), serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>E. Salah tafsir yang lazim mengenai aplikasi: maintainability, tech debt)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi: maintainability, tech debt) secara tepat dalam rangkaian bukti dan data mengenai aplikasi: maintainability, tech debt). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok aplikasi: maintainability tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai aplikasi: maintainability dalam bukti dan data mengenai aplikasi: maintainability, tech debt)</li>
    <li>Pokok tech debt) pada subbab ini</li>
    <li>Kerangka: S pada SOLID: satu alasan untuk berubah; kerangka kerja terkait: PEP 8 adalah konvensi gaya Python</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi: maintainability, tech debt) dipahami mengikuti pakem kelompok Pola Desain dan Kode Bersih — S pada SOLID: satu alasan untuk berubah. Istilah penyusunnya — aplikasi: maintainability; tech debt) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam bukti dan data mengenai aplikasi: maintainability, tech debt). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi: maintainability, tech debt) bertumpu pada pakem kelompok ini: fungsi yang perlu kata dan saat dijelaskan sudah terlalu besar. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi: maintainability, tech debt) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi bukti dan data mengenai aplikasi: maintainability, tech debt) diambil kasus yang memuat aplikasi: maintainability, lalu aplikasi: maintainability, tech debt) dikerjakan mengikuti pakem angka ajaib diganti konstanta bernama sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi: maintainability dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi: maintainability, tech debt) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam bukti dan data mengenai aplikasi: maintainability, tech debt). Ruang subbab sebelumnya ("Penerapan aplikasi: maintainability, tech debt) pada kasus nyata") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan aplikasi: maintainability, tech debt)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan aplikasi: maintainability, tech debt) pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, aplikasi: maintainability, tech debt) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan aplikasi: maintainability, tech debt)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Pemrograman dan Bahasa Pemrograman, subbab ini menempati simpul yang menghubungkan bukti dan data mengenai aplikasi: maintainability, tech debt) dengan pakem komentar hanya menjelaskan mengapa, bukan apa; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada aplikasi: maintainability, tech debt), kekeliruan khas pembaca adalah tertukar antara aplikasi: maintainability dan tech debt), serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>F. Teknik pengukuran yang terkait dengan aplikasi: maintainability, tech debt)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi: maintainability, tech debt) secara tepat dalam rangkaian bukti dan data mengenai aplikasi: maintainability, tech debt). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok aplikasi: maintainability tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan aplikasi: maintainability dalam bukti dan data mengenai aplikasi: maintainability, tech debt)</li>
    <li>Pokok tech debt) pada subbab ini</li>
    <li>Kerangka: kode baik: mudah dibaca, dipelihara, diperluas; kerangka kerja terkait: fungsi yang perlu kata dan saat dijelaskan sudah terlalu besar</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aplikasi: maintainability, tech debt) sebagaimana dirumuskan pakem kelompok Pola Desain dan Kode Bersih: angka ajaib diganti konstanta bernama. Unsur istilah yang menyusunnya (aplikasi: maintainability; tech debt)) diurai lebih dulu, sebab kekeliruan pada bukti dan data mengenai aplikasi: maintainability, tech debt) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aplikasi: maintainability, tech debt) diringkas oleh pakem kelompok berikut: komentar hanya menjelaskan mengapa, bukan apa. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aplikasi: maintainability, tech debt) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aplikasi: maintainability dari awal sampai akhir: rumusan soal, penerapan pakem fungsi yang perlu kata dan saat dijelaskan sudah terlalu besar pada aplikasi: maintainability, tech debt), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aplikasi: maintainability yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aplikasi: maintainability, tech debt) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini bukti dan data mengenai aplikasi: maintainability, tech debt) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai aplikasi: maintainability, tech debt)") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam aplikasi: maintainability, tech debt)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai aplikasi: maintainability, tech debt)" sebagai bekal masuk; tanpa bekal itu, aplikasi: maintainability, tech debt) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam aplikasi: maintainability, tech debt)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Pemrograman dan Bahasa Pemrograman ditopang oleh pakem kode baik: mudah dibaca, dipelihara, diperluas; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aplikasi: maintainability, tech debt) sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada aplikasi: maintainability, tech debt) rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam bukti dan data mengenai aplikasi: maintainability, tech debt). Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem komentar hanya menjelaskan mengapa, bukan apa, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>G. Perbandingan dengan pendekatan lain dalam aplikasi: maintainability, tech debt)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi: maintainability, tech debt) secara tepat dalam rangkaian bukti dan data mengenai aplikasi: maintainability, tech debt). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil aplikasi: maintainability dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam aplikasi: maintainability dalam bukti dan data mengenai aplikasi: maintainability, tech debt)</li>
    <li>Pokok tech debt) pada subbab ini</li>
    <li>Kerangka: kode baik: mudah dibaca, dipelihara, diperluas; dimensi hitung terkait: S pada SOLID: satu alasan untuk berubah</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi: maintainability, tech debt), dibaca persis dalam pakem kelompok Pola Desain dan Kode Bersih: kode baik: mudah dibaca, dipelihara, diperluas. Pembaca dikenalkan pada kosakata pokoknya — aplikasi: maintainability; tech debt) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di bukti dan data mengenai aplikasi: maintainability, tech debt), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: komentar hanya menjelaskan mengapa, bukan apa. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi: maintainability, tech debt).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi: maintainability, tech debt), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang bukti dan data mengenai aplikasi: maintainability, tech debt) yang memuat aplikasi: maintainability: diketahui dan ditanyakan ditulis lebih dulu, pakem S pada SOLID: satu alasan untuk berubah diterapkan pada aplikasi: maintainability, tech debt) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi: maintainability diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi: maintainability, tech debt), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini bukti dan data mengenai aplikasi: maintainability, tech debt) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan aplikasi: maintainability, tech debt)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan aplikasi: maintainability, tech debt)" sebagai bekal masuk; tanpa bekal itu, aplikasi: maintainability, tech debt) kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal bukti dan data mengenai aplikasi: maintainability, tech debt) untuk dipakai pada bab berikutnya, "Aplikasi di industri". Pada peta cabang Pemrograman dan Bahasa Pemrograman, pokok ini bertumpu pada pakem angka ajaib diganti konstanta bernama dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 11: Aplikasi di industri</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Refactoring: Code Smell dan Teknik" (Bidang Ilmu Komputer, cabang Pemrograman dan Bahasa Pemrograman, kelompok Pola Desain dan Kode Bersih). Isi bab bergerak melalui pengertian aplikasi di industri dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar aplikasi di industri; Bukti, data, dan contoh pendukung aplikasi di industri; Teknik pengukuran yang terkait dengan aplikasi di industri. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan aplikasi di industri sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian aplikasi di industri dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi di industri secara tepat dalam rangkaian aplikasi di industri. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok aplikasi di industri tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian aplikasi di industri dalam aplikasi di industri</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: kode baik: mudah dibaca, dipelihara, diperluas; dimensi hitung terkait: S pada SOLID: satu alasan untuk berubah</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi di industri, dibaca persis dalam pakem kelompok Pola Desain dan Kode Bersih: angka ajaib diganti konstanta bernama. Unsur istilah yang menyusunnya (aplikasi di industri) diurai lebih dulu, sebab kekeliruan pada aplikasi di industri umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: kode baik: mudah dibaca, dipelihara, diperluas. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi di industri.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi di industri, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang aplikasi di industri yang memuat aplikasi di industri: diketahui dan ditanyakan ditulis lebih dulu, pakem fungsi yang perlu kata dan saat dijelaskan sudah terlalu besar diterapkan pada aplikasi di industri baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi di industri diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi di industri, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini aplikasi di industri dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar aplikasi di industri") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, aplikasi di industri meletakkan bekal bagi seluruh rangkaian aplikasi di industri. Ke depan, hasilnya diteruskan ke "Besaran penentu dan hubungan dasar aplikasi di industri", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Pemrograman dan Bahasa Pemrograman, pokok ini bertumpu pada pakem komentar hanya menjelaskan mengapa, bukan apa dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar aplikasi di industri</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi di industri secara tepat dalam rangkaian aplikasi di industri. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai aplikasi di industri — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam aplikasi di industri</li>
    <li>Pokok hubungan dasar aplikasi di industri pada subbab ini</li>
    <li>Kerangka: fungsi yang perlu kata dan saat dijelaskan sudah terlalu besar; kerangka kerja terkait: angka ajaib diganti konstanta bernama</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi di industri, dibaca persis dalam pakem kelompok Pola Desain dan Kode Bersih: PEP 8 adalah konvensi gaya Python. Pembaca dikenalkan pada kosakata pokoknya — aplikasi di industri — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di aplikasi di industri, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: fungsi yang perlu kata dan saat dijelaskan sudah terlalu besar. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi di industri.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi di industri, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang aplikasi di industri yang memuat aplikasi di industri: diketahui dan ditanyakan ditulis lebih dulu, pakem angka ajaib diganti konstanta bernama diterapkan pada aplikasi di industri baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi di industri diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi di industri, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini aplikasi di industri dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pengertian aplikasi di industri dan kedudukannya dalam bab ini") dan subbab berikutnya ("Bukti, data, dan contoh pendukung aplikasi di industri") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian aplikasi di industri dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, aplikasi di industri kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung aplikasi di industri", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Pemrograman dan Bahasa Pemrograman, pokok ini bertumpu pada pakem S pada SOLID: satu alasan untuk berubah dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada aplikasi di industri ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (fungsi yang perlu kata dan saat dijelaskan sudah terlalu besar); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>C. Bukti, data, dan contoh pendukung aplikasi di industri</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi di industri secara tepat dalam rangkaian aplikasi di industri. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai aplikasi di industri — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam aplikasi di industri</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung aplikasi di industri pada subbab ini</li>
    <li>Kerangka: komentar hanya menjelaskan mengapa, bukan apa; kerangka kerja terkait: S pada SOLID: satu alasan untuk berubah</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi di industri, dibaca persis dalam pakem kelompok Pola Desain dan Kode Bersih: PEP 8 adalah konvensi gaya Python. Unsur istilah yang menyusunnya (aplikasi di industri) diurai lebih dulu, sebab kekeliruan pada aplikasi di industri umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: komentar hanya menjelaskan mengapa, bukan apa. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi di industri.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi di industri, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang aplikasi di industri yang memuat aplikasi di industri: diketahui dan ditanyakan ditulis lebih dulu, pakem angka ajaib diganti konstanta bernama diterapkan pada aplikasi di industri baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi di industri diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi di industri, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam aplikasi di industri. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar aplikasi di industri") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan aplikasi di industri") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar aplikasi di industri" sebagai bekal masuk; tanpa bekal itu, aplikasi di industri kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan aplikasi di industri", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Pemrograman dan Bahasa Pemrograman, pokok ini bertumpu pada pakem fungsi yang perlu kata dan saat dijelaskan sudah terlalu besar dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>D. Teknik pengukuran yang terkait dengan aplikasi di industri</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi di industri secara tepat dalam rangkaian aplikasi di industri. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok aplikasi di industri tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan aplikasi di industri dalam aplikasi di industri</li>
    <li>Kerangka: fungsi yang perlu kata dan saat dijelaskan sudah terlalu besar; kerangka kerja terkait: kode baik: mudah dibaca, dipelihara, diperluas</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi di industri, dibaca persis dalam pakem kelompok Pola Desain dan Kode Bersih: PEP 8 adalah konvensi gaya Python. Unsur istilah yang menyusunnya (aplikasi di industri) diurai lebih dulu, sebab kekeliruan pada aplikasi di industri umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: fungsi yang perlu kata dan saat dijelaskan sudah terlalu besar. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi di industri.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi di industri, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang aplikasi di industri yang memuat aplikasi di industri: diketahui dan ditanyakan ditulis lebih dulu, pakem S pada SOLID: satu alasan untuk berubah diterapkan pada aplikasi di industri baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi di industri diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi di industri, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini aplikasi di industri dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung aplikasi di industri") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam aplikasi di industri") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung aplikasi di industri" sebagai bekal masuk; tanpa bekal itu, aplikasi di industri kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam aplikasi di industri", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Pemrograman dan Bahasa Pemrograman, pokok ini bertumpu pada pakem angka ajaib diganti konstanta bernama dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada aplikasi di industri ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (fungsi yang perlu kata dan saat dijelaskan sudah terlalu besar); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>E. Perbandingan dengan pendekatan lain dalam aplikasi di industri</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi di industri secara tepat dalam rangkaian aplikasi di industri. Pada akhir subbab, pembaca sanggup membedakan aplikasi di industri dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam aplikasi di industri.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam aplikasi di industri dalam aplikasi di industri</li>
    <li>Kerangka: angka ajaib diganti konstanta bernama; kerangka kerja terkait: fungsi yang perlu kata dan saat dijelaskan sudah terlalu besar</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aplikasi di industri sebagaimana dirumuskan pakem kelompok Pola Desain dan Kode Bersih: fungsi yang perlu kata dan saat dijelaskan sudah terlalu besar. Istilah penyusunnya — aplikasi di industri — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam aplikasi di industri. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aplikasi di industri diringkas oleh pakem kelompok berikut: angka ajaib diganti konstanta bernama. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aplikasi di industri pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aplikasi di industri dari awal sampai akhir: rumusan soal, penerapan pakem komentar hanya menjelaskan mengapa, bukan apa pada aplikasi di industri, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aplikasi di industri yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aplikasi di industri dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam aplikasi di industri. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan aplikasi di industri") dan subbab berikutnya ("Sintesis sementara mengenai aplikasi di industri") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan aplikasi di industri" sebagai bekal masuk; tanpa bekal itu, aplikasi di industri kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai aplikasi di industri", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Pemrograman dan Bahasa Pemrograman ditopang oleh pakem kode baik: mudah dibaca, dipelihara, diperluas; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aplikasi di industri sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>F. Sintesis sementara mengenai aplikasi di industri</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi di industri secara tepat dalam rangkaian aplikasi di industri. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai aplikasi di industri — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai aplikasi di industri dalam aplikasi di industri</li>
    <li>Kerangka: angka ajaib diganti konstanta bernama; dimensi hitung terkait: kode baik: mudah dibaca, dipelihara, diperluas</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aplikasi di industri sebagaimana dirumuskan pakem kelompok Pola Desain dan Kode Bersih: komentar hanya menjelaskan mengapa, bukan apa. Pembaca dikenalkan pada kosakata pokoknya — aplikasi di industri — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di aplikasi di industri, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aplikasi di industri diringkas oleh pakem kelompok berikut: fungsi yang perlu kata dan saat dijelaskan sudah terlalu besar. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aplikasi di industri pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aplikasi di industri dari awal sampai akhir: rumusan soal, penerapan pakem kode baik: mudah dibaca, dipelihara, diperluas pada aplikasi di industri, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aplikasi di industri yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aplikasi di industri dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam aplikasi di industri. Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam aplikasi di industri") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Perbandingan dengan pendekatan lain dalam aplikasi di industri" sebagai bekal masuk; tanpa bekal itu, aplikasi di industri kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal aplikasi di industri untuk dipakai pada bab berikutnya, "Studi kasus: aplikasi: maintainability, tech debt) pada sistem nyata". Kedudukan subbab ini pada cabang Pemrograman dan Bahasa Pemrograman ditopang oleh pakem angka ajaib diganti konstanta bernama; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aplikasi di industri sebagai bahan mentahnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 12: Studi kasus: aplikasi: maintainability, tech debt) pada sistem nyata</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Refactoring: Code Smell dan Teknik" (Bidang Ilmu Komputer, cabang Pemrograman dan Bahasa Pemrograman, kelompok Pola Desain dan Kode Bersih). Isi bab bergerak melalui pengertian aplikasi: maintainability, tech debt) dan kedudukannya dalam bab ini; Mekanisme aplikasi: maintainability, tech debt) langkah demi langkah; Salah tafsir yang lazim mengenai aplikasi: maintainability, tech debt); Pertanyaan terbuka terkait aplikasi: maintainability, tech debt). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan studi kasus: aplikasi: maintainability, tech debt) pada sistem nyata sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian aplikasi: maintainability, tech debt) dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi: maintainability, tech debt) secara tepat dalam rangkaian studi kasus: aplikasi: maintainability, tech debt) pada sistem nyata. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok aplikasi: maintainability tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian aplikasi: maintainability dalam studi kasus: aplikasi: maintainability, tech debt) pada sistem nyata</li>
    <li>Pokok tech debt) pada subbab ini</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: angka ajaib diganti konstanta bernama; kerangka kerja terkait: PEP 8 adalah konvensi gaya Python</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi: maintainability, tech debt), dibaca persis dalam pakem kelompok Pola Desain dan Kode Bersih: fungsi yang perlu kata dan saat dijelaskan sudah terlalu besar. Pembaca dikenalkan pada kosakata pokoknya — aplikasi: maintainability; tech debt) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di studi kasus: aplikasi: maintainability, tech debt) pada sistem nyata, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: komentar hanya menjelaskan mengapa, bukan apa. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi: maintainability, tech debt).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi: maintainability, tech debt), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang studi kasus: aplikasi: maintainability, tech debt) pada sistem nyata yang memuat aplikasi: maintainability: diketahui dan ditanyakan ditulis lebih dulu, pakem kode baik: mudah dibaca, dipelihara, diperluas diterapkan pada aplikasi: maintainability, tech debt) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi: maintainability diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi: maintainability, tech debt), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini studi kasus: aplikasi: maintainability, tech debt) pada sistem nyata dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Mekanisme aplikasi: maintainability, tech debt) langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, aplikasi: maintainability, tech debt) meletakkan bekal bagi seluruh rangkaian studi kasus: aplikasi: maintainability, tech debt) pada sistem nyata. Ke depan, hasilnya diteruskan ke "Mekanisme aplikasi: maintainability, tech debt) langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Pemrograman dan Bahasa Pemrograman, pokok ini bertumpu pada pakem angka ajaib diganti konstanta bernama dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>B. Mekanisme aplikasi: maintainability, tech debt) langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi: maintainability, tech debt) secara tepat dalam rangkaian studi kasus: aplikasi: maintainability, tech debt) pada sistem nyata. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai aplikasi: maintainability — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme aplikasi: maintainability dalam studi kasus: aplikasi: maintainability, tech debt) pada sistem nyata</li>
    <li>Pokok tech debt) langkah demi langkah pada subbab ini</li>
    <li>Kerangka: komentar hanya menjelaskan mengapa, bukan apa; dimensi hitung terkait: fungsi yang perlu kata dan saat dijelaskan sudah terlalu besar</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi: maintainability, tech debt), dibaca persis dalam pakem kelompok Pola Desain dan Kode Bersih: PEP 8 adalah konvensi gaya Python. Unsur istilah yang menyusunnya (aplikasi: maintainability; tech debt)) diurai lebih dulu, sebab kekeliruan pada studi kasus: aplikasi: maintainability, tech debt) pada sistem nyata umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: kode baik: mudah dibaca, dipelihara, diperluas. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi: maintainability, tech debt).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi: maintainability, tech debt), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang studi kasus: aplikasi: maintainability, tech debt) pada sistem nyata yang memuat aplikasi: maintainability: diketahui dan ditanyakan ditulis lebih dulu, pakem komentar hanya menjelaskan mengapa, bukan apa diterapkan pada aplikasi: maintainability, tech debt) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi: maintainability diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi: maintainability, tech debt), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam studi kasus: aplikasi: maintainability, tech debt) pada sistem nyata. Ruang subbab sebelumnya ("Pengertian aplikasi: maintainability, tech debt) dan kedudukannya dalam bab ini") dan subbab berikutnya ("Salah tafsir yang lazim mengenai aplikasi: maintainability, tech debt)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian aplikasi: maintainability, tech debt) dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, aplikasi: maintainability, tech debt) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai aplikasi: maintainability, tech debt)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Pemrograman dan Bahasa Pemrograman, pokok ini bertumpu pada pakem S pada SOLID: satu alasan untuk berubah dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada aplikasi: maintainability, tech debt) ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (kode baik: mudah dibaca, dipelihara, diperluas); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>C. Salah tafsir yang lazim mengenai aplikasi: maintainability, tech debt)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi: maintainability, tech debt) secara tepat dalam rangkaian studi kasus: aplikasi: maintainability, tech debt) pada sistem nyata. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok aplikasi: maintainability tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai aplikasi: maintainability dalam studi kasus: aplikasi: maintainability, tech debt) pada sistem nyata</li>
    <li>Pokok tech debt) pada subbab ini</li>
    <li>Kerangka: fungsi yang perlu kata dan saat dijelaskan sudah terlalu besar; dimensi hitung terkait: kode baik: mudah dibaca, dipelihara, diperluas</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aplikasi: maintainability, tech debt) sebagaimana dirumuskan pakem kelompok Pola Desain dan Kode Bersih: S pada SOLID: satu alasan untuk berubah. Pembaca dikenalkan pada kosakata pokoknya — aplikasi: maintainability; tech debt) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di studi kasus: aplikasi: maintainability, tech debt) pada sistem nyata, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aplikasi: maintainability, tech debt) diringkas oleh pakem kelompok berikut: komentar hanya menjelaskan mengapa, bukan apa. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aplikasi: maintainability, tech debt) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aplikasi: maintainability dari awal sampai akhir: rumusan soal, penerapan pakem fungsi yang perlu kata dan saat dijelaskan sudah terlalu besar pada aplikasi: maintainability, tech debt), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aplikasi: maintainability yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aplikasi: maintainability, tech debt) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam studi kasus: aplikasi: maintainability, tech debt) pada sistem nyata. Ruang subbab sebelumnya ("Mekanisme aplikasi: maintainability, tech debt) langkah demi langkah") dan subbab berikutnya ("Pertanyaan terbuka terkait aplikasi: maintainability, tech debt)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme aplikasi: maintainability, tech debt) langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, aplikasi: maintainability, tech debt) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait aplikasi: maintainability, tech debt)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Pemrograman dan Bahasa Pemrograman ditopang oleh pakem PEP 8 adalah konvensi gaya Python; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aplikasi: maintainability, tech debt) sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada aplikasi: maintainability, tech debt) rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam studi kasus: aplikasi: maintainability, tech debt) pada sistem nyata. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem komentar hanya menjelaskan mengapa, bukan apa, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>D. Pertanyaan terbuka terkait aplikasi: maintainability, tech debt)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi: maintainability, tech debt) secara tepat dalam rangkaian studi kasus: aplikasi: maintainability, tech debt) pada sistem nyata. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok aplikasi: maintainability tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait aplikasi: maintainability dalam studi kasus: aplikasi: maintainability, tech debt) pada sistem nyata</li>
    <li>Pokok tech debt) pada subbab ini</li>
    <li>Kerangka: fungsi yang perlu kata dan saat dijelaskan sudah terlalu besar; kerangka kerja terkait: angka ajaib diganti konstanta bernama</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi: maintainability, tech debt) dipahami mengikuti pakem kelompok Pola Desain dan Kode Bersih — angka ajaib diganti konstanta bernama. Istilah penyusunnya — aplikasi: maintainability; tech debt) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam studi kasus: aplikasi: maintainability, tech debt) pada sistem nyata. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi: maintainability, tech debt) bertumpu pada pakem kelompok ini: PEP 8 adalah konvensi gaya Python. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi: maintainability, tech debt) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi studi kasus: aplikasi: maintainability, tech debt) pada sistem nyata diambil kasus yang memuat aplikasi: maintainability, lalu aplikasi: maintainability, tech debt) dikerjakan mengikuti pakem komentar hanya menjelaskan mengapa, bukan apa sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi: maintainability dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi: maintainability, tech debt) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam studi kasus: aplikasi: maintainability, tech debt) pada sistem nyata. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai aplikasi: maintainability, tech debt)") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan aplikasi: maintainability, tech debt)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai aplikasi: maintainability, tech debt)" sebagai bekal masuk; tanpa bekal itu, aplikasi: maintainability, tech debt) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan aplikasi: maintainability, tech debt)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Pemrograman dan Bahasa Pemrograman, subbab ini menempati simpul yang menghubungkan studi kasus: aplikasi: maintainability, tech debt) pada sistem nyata dengan pakem S pada SOLID: satu alasan untuk berubah; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>E. Teknik pengukuran yang terkait dengan aplikasi: maintainability, tech debt)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi: maintainability, tech debt) secara tepat dalam rangkaian studi kasus: aplikasi: maintainability, tech debt) pada sistem nyata. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok aplikasi: maintainability tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan aplikasi: maintainability dalam studi kasus: aplikasi: maintainability, tech debt) pada sistem nyata</li>
    <li>Pokok tech debt) pada subbab ini</li>
    <li>Kerangka: angka ajaib diganti konstanta bernama; kerangka kerja terkait: PEP 8 adalah konvensi gaya Python</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi: maintainability, tech debt), dibaca persis dalam pakem kelompok Pola Desain dan Kode Bersih: komentar hanya menjelaskan mengapa, bukan apa. Pembaca dikenalkan pada kosakata pokoknya — aplikasi: maintainability; tech debt) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di studi kasus: aplikasi: maintainability, tech debt) pada sistem nyata, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: kode baik: mudah dibaca, dipelihara, diperluas. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi: maintainability, tech debt).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi: maintainability, tech debt), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang studi kasus: aplikasi: maintainability, tech debt) pada sistem nyata yang memuat aplikasi: maintainability: diketahui dan ditanyakan ditulis lebih dulu, pakem PEP 8 adalah konvensi gaya Python diterapkan pada aplikasi: maintainability, tech debt) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi: maintainability diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi: maintainability, tech debt), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam studi kasus: aplikasi: maintainability, tech debt) pada sistem nyata. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait aplikasi: maintainability, tech debt)") dan subbab berikutnya ("Sintesis sementara mengenai aplikasi: maintainability, tech debt)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait aplikasi: maintainability, tech debt)" sebagai bekal masuk; tanpa bekal itu, aplikasi: maintainability, tech debt) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai aplikasi: maintainability, tech debt)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Pemrograman dan Bahasa Pemrograman, pokok ini bertumpu pada pakem S pada SOLID: satu alasan untuk berubah dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada aplikasi: maintainability, tech debt) ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (kode baik: mudah dibaca, dipelihara, diperluas); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>F. Sintesis sementara mengenai aplikasi: maintainability, tech debt)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi: maintainability, tech debt) secara tepat dalam rangkaian studi kasus: aplikasi: maintainability, tech debt) pada sistem nyata. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai aplikasi: maintainability — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai aplikasi: maintainability dalam studi kasus: aplikasi: maintainability, tech debt) pada sistem nyata</li>
    <li>Pokok tech debt) pada subbab ini</li>
    <li>Kerangka: S pada SOLID: satu alasan untuk berubah; dimensi hitung terkait: angka ajaib diganti konstanta bernama</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aplikasi: maintainability, tech debt) sebagaimana dirumuskan pakem kelompok Pola Desain dan Kode Bersih: kode baik: mudah dibaca, dipelihara, diperluas. Istilah penyusunnya — aplikasi: maintainability; tech debt) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam studi kasus: aplikasi: maintainability, tech debt) pada sistem nyata. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aplikasi: maintainability, tech debt) diringkas oleh pakem kelompok berikut: komentar hanya menjelaskan mengapa, bukan apa. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aplikasi: maintainability, tech debt) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aplikasi: maintainability dari awal sampai akhir: rumusan soal, penerapan pakem angka ajaib diganti konstanta bernama pada aplikasi: maintainability, tech debt), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aplikasi: maintainability yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aplikasi: maintainability, tech debt) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini studi kasus: aplikasi: maintainability, tech debt) pada sistem nyata dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan aplikasi: maintainability, tech debt)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan aplikasi: maintainability, tech debt)" sebagai bekal masuk; tanpa bekal itu, aplikasi: maintainability, tech debt) kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal studi kasus: aplikasi: maintainability, tech debt) pada sistem nyata untuk dipakai pada bab berikutnya, "Bukti dan data mengenai refactoring (code smell: long method, god class, duplicate code". Kedudukan subbab ini pada cabang Pemrograman dan Bahasa Pemrograman ditopang oleh pakem PEP 8 adalah konvensi gaya Python; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aplikasi: maintainability, tech debt) sebagai bahan mentahnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 13: Bukti dan data mengenai refactoring (code smell: long method, god class, duplicate code</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Refactoring: Code Smell dan Teknik" (Bidang Ilmu Komputer, cabang Pemrograman dan Bahasa Pemrograman, kelompok Pola Desain dan Kode Bersih). Isi bab bergerak melalui pengertian refactoring (code smell: long method, god class, duplicate code dan kedudukannya dalam bab ini; Bukti, data, dan contoh pendukung refactoring (code smell: long method, god class, duplicate code; Penerapan refactoring (code smell: long method, god class, duplicate code pada kasus nyata; Batas keabsahan dan kegagalan model refactoring (code smell: long method, god class, duplicate code. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan bukti dan data mengenai refactoring (code smell: long method, god class, duplicate code sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian refactoring (code smell: long method, god class, duplicate code dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan refactoring (code smell: long method, god class, duplicate code secara tepat dalam rangkaian bukti dan data mengenai refactoring (code smell: long method, god class, duplicate code. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil refactoring (code smell: long method dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian refactoring (code smell: long method dalam bukti dan data mengenai refactoring (code smell: long method, god class, duplicate code</li>
    <li>Pokok god class pada subbab ini</li>
    <li>Pokok duplicate code pada subbab ini</li>
    <li>Kerangka: komentar hanya menjelaskan mengapa, bukan apa; kerangka kerja terkait: kode baik: mudah dibaca, dipelihara, diperluas</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: refactoring (code smell: long method, god class, duplicate code dipahami mengikuti pakem kelompok Pola Desain dan Kode Bersih — fungsi yang perlu kata dan saat dijelaskan sudah terlalu besar. Pembaca dikenalkan pada kosakata pokoknya — refactoring (code smell: long method; god class; duplicate code — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di bukti dan data mengenai refactoring (code smell: long method, god class, duplicate code, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada refactoring (code smell: long method, god class, duplicate code bertumpu pada pakem kelompok ini: komentar hanya menjelaskan mengapa, bukan apa. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal refactoring (code smell: long method, god class, duplicate code dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi bukti dan data mengenai refactoring (code smell: long method, god class, duplicate code diambil kasus yang memuat refactoring (code smell: long method, lalu refactoring (code smell: long method, god class, duplicate code dikerjakan mengikuti pakem angka ajaib diganti konstanta bernama sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data refactoring (code smell: long method dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga refactoring (code smell: long method, god class, duplicate code harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam bukti dan data mengenai refactoring (code smell: long method, god class, duplicate code. Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung refactoring (code smell: long method, god class, duplicate code") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, refactoring (code smell: long method, god class, duplicate code meletakkan bekal bagi seluruh rangkaian bukti dan data mengenai refactoring (code smell: long method, god class, duplicate code. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung refactoring (code smell: long method, god class, duplicate code", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Pemrograman dan Bahasa Pemrograman, subbab ini menempati simpul yang menghubungkan bukti dan data mengenai refactoring (code smell: long method, god class, duplicate code dengan pakem S pada SOLID: satu alasan untuk berubah; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung refactoring (code smell: long method, god class, duplicate code</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan refactoring (code smell: long method, god class, duplicate code secara tepat dalam rangkaian bukti dan data mengenai refactoring (code smell: long method, god class, duplicate code. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok refactoring (code smell: long method tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam bukti dan data mengenai refactoring (code smell: long method, god class, duplicate code</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung refactoring (code smell: long method pada subbab ini</li>
    <li>Kerangka: fungsi yang perlu kata dan saat dijelaskan sudah terlalu besar; kerangka kerja terkait: kode baik: mudah dibaca, dipelihara, diperluas</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: refactoring (code smell: long method, god class, duplicate code dipahami mengikuti pakem kelompok Pola Desain dan Kode Bersih — PEP 8 adalah konvensi gaya Python. Unsur istilah yang menyusunnya (refactoring (code smell: long method; god class; duplicate code) diurai lebih dulu, sebab kekeliruan pada bukti dan data mengenai refactoring (code smell: long method, god class, duplicate code umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada refactoring (code smell: long method, god class, duplicate code bertumpu pada pakem kelompok ini: komentar hanya menjelaskan mengapa, bukan apa. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal refactoring (code smell: long method, god class, duplicate code dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi bukti dan data mengenai refactoring (code smell: long method, god class, duplicate code diambil kasus yang memuat refactoring (code smell: long method, lalu refactoring (code smell: long method, god class, duplicate code dikerjakan mengikuti pakem angka ajaib diganti konstanta bernama sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data refactoring (code smell: long method dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga refactoring (code smell: long method, god class, duplicate code harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam bukti dan data mengenai refactoring (code smell: long method, god class, duplicate code. Ruang subbab sebelumnya ("Pengertian refactoring (code smell: long method, god class, duplicate code dan kedudukannya dalam bab ini") dan subbab berikutnya ("Penerapan refactoring (code smell: long method, god class, duplicate code pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian refactoring (code smell: long method, god class, duplicate code dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, refactoring (code smell: long method, god class, duplicate code kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan refactoring (code smell: long method, god class, duplicate code pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Pemrograman dan Bahasa Pemrograman, subbab ini menempati simpul yang menghubungkan bukti dan data mengenai refactoring (code smell: long method, god class, duplicate code dengan pakem kode baik: mudah dibaca, dipelihara, diperluas; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>C. Penerapan refactoring (code smell: long method, god class, duplicate code pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan refactoring (code smell: long method, god class, duplicate code secara tepat dalam rangkaian bukti dan data mengenai refactoring (code smell: long method, god class, duplicate code. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok refactoring (code smell: long method tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan refactoring (code smell: long method dalam bukti dan data mengenai refactoring (code smell: long method, god class, duplicate code</li>
    <li>Pokok god class pada subbab ini</li>
    <li>Pokok duplicate code pada kasus nyata pada subbab ini</li>
    <li>Kerangka: fungsi yang perlu kata dan saat dijelaskan sudah terlalu besar; dimensi hitung terkait: kode baik: mudah dibaca, dipelihara, diperluas</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti refactoring (code smell: long method, god class, duplicate code sebagaimana dirumuskan pakem kelompok Pola Desain dan Kode Bersih: S pada SOLID: satu alasan untuk berubah. Istilah penyusunnya — refactoring (code smell: long method; god class; duplicate code — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam bukti dan data mengenai refactoring (code smell: long method, god class, duplicate code. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur refactoring (code smell: long method, god class, duplicate code diringkas oleh pakem kelompok berikut: fungsi yang perlu kata dan saat dijelaskan sudah terlalu besar. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi refactoring (code smell: long method, god class, duplicate code pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus refactoring (code smell: long method dari awal sampai akhir: rumusan soal, penerapan pakem kode baik: mudah dibaca, dipelihara, diperluas pada refactoring (code smell: long method, god class, duplicate code, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data refactoring (code smell: long method yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang refactoring (code smell: long method, god class, duplicate code dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam bukti dan data mengenai refactoring (code smell: long method, god class, duplicate code. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung refactoring (code smell: long method, god class, duplicate code") dan subbab berikutnya ("Batas keabsahan dan kegagalan model refactoring (code smell: long method, god class, duplicate code") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung refactoring (code smell: long method, god class, duplicate code" sebagai bekal masuk; tanpa bekal itu, refactoring (code smell: long method, god class, duplicate code kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model refactoring (code smell: long method, god class, duplicate code", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Pemrograman dan Bahasa Pemrograman ditopang oleh pakem PEP 8 adalah konvensi gaya Python; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil refactoring (code smell: long method, god class, duplicate code sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada refactoring (code smell: long method, god class, duplicate code rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam bukti dan data mengenai refactoring (code smell: long method, god class, duplicate code. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem fungsi yang perlu kata dan saat dijelaskan sudah terlalu besar, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>D. Batas keabsahan dan kegagalan model refactoring (code smell: long method, god class, duplicate code</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan refactoring (code smell: long method, god class, duplicate code secara tepat dalam rangkaian bukti dan data mengenai refactoring (code smell: long method, god class, duplicate code. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil refactoring (code smell: long method dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam bukti dan data mengenai refactoring (code smell: long method, god class, duplicate code</li>
    <li>Pokok kegagalan model refactoring (code smell: long method pada subbab ini</li>
    <li>Pokok god class pada subbab ini</li>
    <li>Kerangka: PEP 8 adalah konvensi gaya Python; kerangka kerja terkait: kode baik: mudah dibaca, dipelihara, diperluas</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti refactoring (code smell: long method, god class, duplicate code sebagaimana dirumuskan pakem kelompok Pola Desain dan Kode Bersih: angka ajaib diganti konstanta bernama. Unsur istilah yang menyusunnya (refactoring (code smell: long method; god class; duplicate code) diurai lebih dulu, sebab kekeliruan pada bukti dan data mengenai refactoring (code smell: long method, god class, duplicate code umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur refactoring (code smell: long method, god class, duplicate code diringkas oleh pakem kelompok berikut: S pada SOLID: satu alasan untuk berubah. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi refactoring (code smell: long method, god class, duplicate code pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus refactoring (code smell: long method dari awal sampai akhir: rumusan soal, penerapan pakem fungsi yang perlu kata dan saat dijelaskan sudah terlalu besar pada refactoring (code smell: long method, god class, duplicate code, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data refactoring (code smell: long method yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang refactoring (code smell: long method, god class, duplicate code dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam bukti dan data mengenai refactoring (code smell: long method, god class, duplicate code. Ruang subbab sebelumnya ("Penerapan refactoring (code smell: long method, god class, duplicate code pada kasus nyata") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam refactoring (code smell: long method, god class, duplicate code") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan refactoring (code smell: long method, god class, duplicate code pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, refactoring (code smell: long method, god class, duplicate code kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam refactoring (code smell: long method, god class, duplicate code", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Pemrograman dan Bahasa Pemrograman ditopang oleh pakem PEP 8 adalah konvensi gaya Python; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil refactoring (code smell: long method, god class, duplicate code sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>E. Perbandingan dengan pendekatan lain dalam refactoring (code smell: long method, god class, duplicate code</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan refactoring (code smell: long method, god class, duplicate code secara tepat dalam rangkaian bukti dan data mengenai refactoring (code smell: long method, god class, duplicate code. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok refactoring (code smell: long method tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam refactoring (code smell: long method dalam bukti dan data mengenai refactoring (code smell: long method, god class, duplicate code</li>
    <li>Pokok god class pada subbab ini</li>
    <li>Pokok duplicate code pada subbab ini</li>
    <li>Kerangka: angka ajaib diganti konstanta bernama; kerangka kerja terkait: PEP 8 adalah konvensi gaya Python</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: refactoring (code smell: long method, god class, duplicate code dipahami mengikuti pakem kelompok Pola Desain dan Kode Bersih — komentar hanya menjelaskan mengapa, bukan apa. Unsur istilah yang menyusunnya (refactoring (code smell: long method; god class; duplicate code) diurai lebih dulu, sebab kekeliruan pada bukti dan data mengenai refactoring (code smell: long method, god class, duplicate code umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada refactoring (code smell: long method, god class, duplicate code bertumpu pada pakem kelompok ini: PEP 8 adalah konvensi gaya Python. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal refactoring (code smell: long method, god class, duplicate code dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi bukti dan data mengenai refactoring (code smell: long method, god class, duplicate code diambil kasus yang memuat refactoring (code smell: long method, lalu refactoring (code smell: long method, god class, duplicate code dikerjakan mengikuti pakem angka ajaib diganti konstanta bernama sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data refactoring (code smell: long method dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga refactoring (code smell: long method, god class, duplicate code harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam bukti dan data mengenai refactoring (code smell: long method, god class, duplicate code. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model refactoring (code smell: long method, god class, duplicate code") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model refactoring (code smell: long method, god class, duplicate code" sebagai bekal masuk; tanpa bekal itu, refactoring (code smell: long method, god class, duplicate code kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal bukti dan data mengenai refactoring (code smell: long method, god class, duplicate code untuk dipakai pada bab berikutnya, "Batas keabsahan uraian tentang aplikasi di industri". Dalam susunan cabang Pemrograman dan Bahasa Pemrograman, subbab ini menempati simpul yang menghubungkan bukti dan data mengenai refactoring (code smell: long method, god class, duplicate code dengan pakem kode baik: mudah dibaca, dipelihara, diperluas; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 14: Batas keabsahan uraian tentang aplikasi di industri</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Refactoring: Code Smell dan Teknik" (Bidang Ilmu Komputer, cabang Pemrograman dan Bahasa Pemrograman, kelompok Pola Desain dan Kode Bersih). Isi bab bergerak melalui pengertian aplikasi di industri dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar aplikasi di industri; Bukti, data, dan contoh pendukung aplikasi di industri; Penerapan aplikasi di industri pada kasus nyata. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan batas keabsahan uraian tentang aplikasi di industri sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian aplikasi di industri dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi di industri secara tepat dalam rangkaian batas keabsahan uraian tentang aplikasi di industri. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil aplikasi di industri dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian aplikasi di industri dalam batas keabsahan uraian tentang aplikasi di industri</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: S pada SOLID: satu alasan untuk berubah; kerangka kerja terkait: fungsi yang perlu kata dan saat dijelaskan sudah terlalu besar</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aplikasi di industri sebagaimana dirumuskan pakem kelompok Pola Desain dan Kode Bersih: S pada SOLID: satu alasan untuk berubah. Unsur istilah yang menyusunnya (aplikasi di industri) diurai lebih dulu, sebab kekeliruan pada batas keabsahan uraian tentang aplikasi di industri umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aplikasi di industri diringkas oleh pakem kelompok berikut: fungsi yang perlu kata dan saat dijelaskan sudah terlalu besar. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aplikasi di industri pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aplikasi di industri dari awal sampai akhir: rumusan soal, penerapan pakem angka ajaib diganti konstanta bernama pada aplikasi di industri, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aplikasi di industri yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aplikasi di industri dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini batas keabsahan uraian tentang aplikasi di industri dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar aplikasi di industri") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, aplikasi di industri meletakkan bekal bagi seluruh rangkaian batas keabsahan uraian tentang aplikasi di industri. Ke depan, hasilnya diteruskan ke "Besaran penentu dan hubungan dasar aplikasi di industri", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Pemrograman dan Bahasa Pemrograman ditopang oleh pakem PEP 8 adalah konvensi gaya Python; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aplikasi di industri sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar aplikasi di industri</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi di industri secara tepat dalam rangkaian batas keabsahan uraian tentang aplikasi di industri. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok aplikasi di industri tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam batas keabsahan uraian tentang aplikasi di industri</li>
    <li>Pokok hubungan dasar aplikasi di industri pada subbab ini</li>
    <li>Kerangka: PEP 8 adalah konvensi gaya Python; kerangka kerja terkait: S pada SOLID: satu alasan untuk berubah</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aplikasi di industri sebagaimana dirumuskan pakem kelompok Pola Desain dan Kode Bersih: fungsi yang perlu kata dan saat dijelaskan sudah terlalu besar. Istilah penyusunnya — aplikasi di industri — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam batas keabsahan uraian tentang aplikasi di industri. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aplikasi di industri diringkas oleh pakem kelompok berikut: S pada SOLID: satu alasan untuk berubah. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aplikasi di industri pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aplikasi di industri dari awal sampai akhir: rumusan soal, penerapan pakem komentar hanya menjelaskan mengapa, bukan apa pada aplikasi di industri, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aplikasi di industri yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aplikasi di industri dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam batas keabsahan uraian tentang aplikasi di industri. Ruang subbab sebelumnya ("Pengertian aplikasi di industri dan kedudukannya dalam bab ini") dan subbab berikutnya ("Bukti, data, dan contoh pendukung aplikasi di industri") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian aplikasi di industri dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, aplikasi di industri kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung aplikasi di industri", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Pemrograman dan Bahasa Pemrograman ditopang oleh pakem angka ajaib diganti konstanta bernama; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aplikasi di industri sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada aplikasi di industri rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam batas keabsahan uraian tentang aplikasi di industri. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem S pada SOLID: satu alasan untuk berubah, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>C. Bukti, data, dan contoh pendukung aplikasi di industri</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi di industri secara tepat dalam rangkaian batas keabsahan uraian tentang aplikasi di industri. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok aplikasi di industri tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam batas keabsahan uraian tentang aplikasi di industri</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung aplikasi di industri pada subbab ini</li>
    <li>Kerangka: angka ajaib diganti konstanta bernama; kerangka kerja terkait: komentar hanya menjelaskan mengapa, bukan apa</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aplikasi di industri sebagaimana dirumuskan pakem kelompok Pola Desain dan Kode Bersih: S pada SOLID: satu alasan untuk berubah. Unsur istilah yang menyusunnya (aplikasi di industri) diurai lebih dulu, sebab kekeliruan pada batas keabsahan uraian tentang aplikasi di industri umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aplikasi di industri diringkas oleh pakem kelompok berikut: komentar hanya menjelaskan mengapa, bukan apa. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aplikasi di industri pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aplikasi di industri dari awal sampai akhir: rumusan soal, penerapan pakem angka ajaib diganti konstanta bernama pada aplikasi di industri, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aplikasi di industri yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aplikasi di industri dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini batas keabsahan uraian tentang aplikasi di industri dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar aplikasi di industri") dan subbab berikutnya ("Penerapan aplikasi di industri pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar aplikasi di industri" sebagai bekal masuk; tanpa bekal itu, aplikasi di industri kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan aplikasi di industri pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Pemrograman dan Bahasa Pemrograman ditopang oleh pakem kode baik: mudah dibaca, dipelihara, diperluas; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aplikasi di industri sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>D. Penerapan aplikasi di industri pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi di industri secara tepat dalam rangkaian batas keabsahan uraian tentang aplikasi di industri. Pada akhir subbab, pembaca sanggup membedakan aplikasi di industri dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam batas keabsahan uraian tentang aplikasi di industri.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan aplikasi di industri pada kasus nyata dalam batas keabsahan uraian tentang aplikasi di industri</li>
    <li>Kerangka: angka ajaib diganti konstanta bernama; dimensi hitung terkait: PEP 8 adalah konvensi gaya Python</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi di industri dipahami mengikuti pakem kelompok Pola Desain dan Kode Bersih — komentar hanya menjelaskan mengapa, bukan apa. Unsur istilah yang menyusunnya (aplikasi di industri) diurai lebih dulu, sebab kekeliruan pada batas keabsahan uraian tentang aplikasi di industri umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi di industri bertumpu pada pakem kelompok ini: PEP 8 adalah konvensi gaya Python. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi di industri dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi batas keabsahan uraian tentang aplikasi di industri diambil kasus yang memuat aplikasi di industri, lalu aplikasi di industri dikerjakan mengikuti pakem S pada SOLID: satu alasan untuk berubah sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi di industri dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi di industri harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam batas keabsahan uraian tentang aplikasi di industri. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung aplikasi di industri") dan subbab berikutnya ("Batas keabsahan dan kegagalan model aplikasi di industri") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung aplikasi di industri" sebagai bekal masuk; tanpa bekal itu, aplikasi di industri kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model aplikasi di industri", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Pemrograman dan Bahasa Pemrograman, subbab ini menempati simpul yang menghubungkan batas keabsahan uraian tentang aplikasi di industri dengan pakem angka ajaib diganti konstanta bernama; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada aplikasi di industri, kekeliruan khas pembaca adalah tertukar antara aplikasi di industri dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>E. Batas keabsahan dan kegagalan model aplikasi di industri</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi di industri secara tepat dalam rangkaian batas keabsahan uraian tentang aplikasi di industri. Pada akhir subbab, pembaca sanggup membedakan aplikasi di industri dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam batas keabsahan uraian tentang aplikasi di industri.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam batas keabsahan uraian tentang aplikasi di industri</li>
    <li>Pokok kegagalan model aplikasi di industri pada subbab ini</li>
    <li>Kerangka: fungsi yang perlu kata dan saat dijelaskan sudah terlalu besar; dimensi hitung terkait: kode baik: mudah dibaca, dipelihara, diperluas</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi di industri dipahami mengikuti pakem kelompok Pola Desain dan Kode Bersih — komentar hanya menjelaskan mengapa, bukan apa. Pembaca dikenalkan pada kosakata pokoknya — aplikasi di industri — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di batas keabsahan uraian tentang aplikasi di industri, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi di industri bertumpu pada pakem kelompok ini: kode baik: mudah dibaca, dipelihara, diperluas. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi di industri dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi batas keabsahan uraian tentang aplikasi di industri diambil kasus yang memuat aplikasi di industri, lalu aplikasi di industri dikerjakan mengikuti pakem fungsi yang perlu kata dan saat dijelaskan sudah terlalu besar sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi di industri dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi di industri harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam batas keabsahan uraian tentang aplikasi di industri. Ruang subbab sebelumnya ("Penerapan aplikasi di industri pada kasus nyata") dan subbab berikutnya ("Sejarah singkat pemahaman tentang aplikasi di industri") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan aplikasi di industri pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, aplikasi di industri kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang aplikasi di industri", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Pemrograman dan Bahasa Pemrograman, subbab ini menempati simpul yang menghubungkan batas keabsahan uraian tentang aplikasi di industri dengan pakem S pada SOLID: satu alasan untuk berubah; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>F. Sejarah singkat pemahaman tentang aplikasi di industri</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi di industri secara tepat dalam rangkaian batas keabsahan uraian tentang aplikasi di industri. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai aplikasi di industri — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang aplikasi di industri dalam batas keabsahan uraian tentang aplikasi di industri</li>
    <li>Kerangka: S pada SOLID: satu alasan untuk berubah; dimensi hitung terkait: fungsi yang perlu kata dan saat dijelaskan sudah terlalu besar</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aplikasi di industri sebagaimana dirumuskan pakem kelompok Pola Desain dan Kode Bersih: PEP 8 adalah konvensi gaya Python. Istilah penyusunnya — aplikasi di industri — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam batas keabsahan uraian tentang aplikasi di industri. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aplikasi di industri diringkas oleh pakem kelompok berikut: S pada SOLID: satu alasan untuk berubah. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aplikasi di industri pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aplikasi di industri dari awal sampai akhir: rumusan soal, penerapan pakem komentar hanya menjelaskan mengapa, bukan apa pada aplikasi di industri, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aplikasi di industri yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aplikasi di industri dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam batas keabsahan uraian tentang aplikasi di industri. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model aplikasi di industri") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan aplikasi di industri") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model aplikasi di industri" sebagai bekal masuk; tanpa bekal itu, aplikasi di industri kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan aplikasi di industri", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Pemrograman dan Bahasa Pemrograman ditopang oleh pakem kode baik: mudah dibaca, dipelihara, diperluas; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aplikasi di industri sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>G. Teknik pengukuran yang terkait dengan aplikasi di industri</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi di industri secara tepat dalam rangkaian batas keabsahan uraian tentang aplikasi di industri. Pada akhir subbab, pembaca sanggup membedakan aplikasi di industri dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam batas keabsahan uraian tentang aplikasi di industri.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan aplikasi di industri dalam batas keabsahan uraian tentang aplikasi di industri</li>
    <li>Kerangka: fungsi yang perlu kata dan saat dijelaskan sudah terlalu besar; dimensi hitung terkait: angka ajaib diganti konstanta bernama</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi di industri dipahami mengikuti pakem kelompok Pola Desain dan Kode Bersih — kode baik: mudah dibaca, dipelihara, diperluas. Unsur istilah yang menyusunnya (aplikasi di industri) diurai lebih dulu, sebab kekeliruan pada batas keabsahan uraian tentang aplikasi di industri umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi di industri bertumpu pada pakem kelompok ini: fungsi yang perlu kata dan saat dijelaskan sudah terlalu besar. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi di industri dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi batas keabsahan uraian tentang aplikasi di industri diambil kasus yang memuat aplikasi di industri, lalu aplikasi di industri dikerjakan mengikuti pakem S pada SOLID: satu alasan untuk berubah sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi di industri dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi di industri harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini batas keabsahan uraian tentang aplikasi di industri dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang aplikasi di industri") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang aplikasi di industri" sebagai bekal masuk; tanpa bekal itu, aplikasi di industri kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal batas keabsahan uraian tentang aplikasi di industri untuk dipakai pada bab berikutnya, "Besaran dan hubungan kunci pada teknik: extract method, rename, move". Dalam susunan cabang Pemrograman dan Bahasa Pemrograman, subbab ini menempati simpul yang menghubungkan batas keabsahan uraian tentang aplikasi di industri dengan pakem angka ajaib diganti konstanta bernama; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada aplikasi di industri, kekeliruan khas pembaca adalah tertukar antara aplikasi di industri dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 15: Besaran dan hubungan kunci pada teknik: extract method, rename, move</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Refactoring: Code Smell dan Teknik" (Bidang Ilmu Komputer, cabang Pemrograman dan Bahasa Pemrograman, kelompok Pola Desain dan Kode Bersih). Isi bab bergerak melalui besaran penentu dan hubungan dasar teknik: extract method, rename, move; Mekanisme teknik: extract method, rename, move langkah demi langkah; Penerapan teknik: extract method, rename, move pada kasus nyata; Salah tafsir yang lazim mengenai teknik: extract method, rename, move. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan besaran dan hubungan kunci pada teknik: extract method, rename, move sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar teknik: extract method, rename, move</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan teknik: extract method, rename, move secara tepat dalam rangkaian besaran dan hubungan kunci pada teknik: extract method, rename, move. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai teknik: extract method — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam besaran dan hubungan kunci pada teknik: extract method, rename, move</li>
    <li>Pokok hubungan dasar teknik: extract method pada subbab ini</li>
    <li>Pokok rename pada subbab ini</li>
    <li>Kerangka: fungsi yang perlu kata dan saat dijelaskan sudah terlalu besar; dimensi hitung terkait: komentar hanya menjelaskan mengapa, bukan apa</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah teknik: extract method, rename, move, dibaca persis dalam pakem kelompok Pola Desain dan Kode Bersih: S pada SOLID: satu alasan untuk berubah. Unsur istilah yang menyusunnya (teknik: extract method; rename; move) diurai lebih dulu, sebab kekeliruan pada besaran dan hubungan kunci pada teknik: extract method, rename, move umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: angka ajaib diganti konstanta bernama. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks teknik: extract method, rename, move.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada teknik: extract method, rename, move, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang besaran dan hubungan kunci pada teknik: extract method, rename, move yang memuat teknik: extract method: diketahui dan ditanyakan ditulis lebih dulu, pakem kode baik: mudah dibaca, dipelihara, diperluas diterapkan pada teknik: extract method, rename, move baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada teknik: extract method diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada teknik: extract method, rename, move, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam besaran dan hubungan kunci pada teknik: extract method, rename, move. Ruang subbab berikutnya ("Mekanisme teknik: extract method, rename, move langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, teknik: extract method, rename, move meletakkan bekal bagi seluruh rangkaian besaran dan hubungan kunci pada teknik: extract method, rename, move. Ke depan, hasilnya diteruskan ke "Mekanisme teknik: extract method, rename, move langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Pemrograman dan Bahasa Pemrograman, pokok ini bertumpu pada pakem fungsi yang perlu kata dan saat dijelaskan sudah terlalu besar dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada teknik: extract method, rename, move ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (angka ajaib diganti konstanta bernama); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>B. Mekanisme teknik: extract method, rename, move langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan teknik: extract method, rename, move secara tepat dalam rangkaian besaran dan hubungan kunci pada teknik: extract method, rename, move. Pada akhir subbab, pembaca sanggup membedakan teknik: extract method dari rename dan memilih pendekatan yang tepat untuk masing-masing di dalam besaran dan hubungan kunci pada teknik: extract method, rename, move.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme teknik: extract method dalam besaran dan hubungan kunci pada teknik: extract method, rename, move</li>
    <li>Pokok rename pada subbab ini</li>
    <li>Pokok move langkah demi langkah pada subbab ini</li>
    <li>Kerangka: angka ajaib diganti konstanta bernama; dimensi hitung terkait: kode baik: mudah dibaca, dipelihara, diperluas</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti teknik: extract method, rename, move sebagaimana dirumuskan pakem kelompok Pola Desain dan Kode Bersih: PEP 8 adalah konvensi gaya Python. Unsur istilah yang menyusunnya (teknik: extract method; rename; move) diurai lebih dulu, sebab kekeliruan pada besaran dan hubungan kunci pada teknik: extract method, rename, move umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur teknik: extract method, rename, move diringkas oleh pakem kelompok berikut: fungsi yang perlu kata dan saat dijelaskan sudah terlalu besar. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi teknik: extract method, rename, move pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus teknik: extract method dari awal sampai akhir: rumusan soal, penerapan pakem kode baik: mudah dibaca, dipelihara, diperluas pada teknik: extract method, rename, move, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data teknik: extract method yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang teknik: extract method, rename, move dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini besaran dan hubungan kunci pada teknik: extract method, rename, move dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar teknik: extract method, rename, move") dan subbab berikutnya ("Penerapan teknik: extract method, rename, move pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar teknik: extract method, rename, move" sebagai bekal masuk; tanpa bekal itu, teknik: extract method, rename, move kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan teknik: extract method, rename, move pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Pemrograman dan Bahasa Pemrograman ditopang oleh pakem S pada SOLID: satu alasan untuk berubah; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil teknik: extract method, rename, move sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada teknik: extract method, rename, move rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam besaran dan hubungan kunci pada teknik: extract method, rename, move. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem fungsi yang perlu kata dan saat dijelaskan sudah terlalu besar, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>C. Penerapan teknik: extract method, rename, move pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan teknik: extract method, rename, move secara tepat dalam rangkaian besaran dan hubungan kunci pada teknik: extract method, rename, move. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok teknik: extract method tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan teknik: extract method dalam besaran dan hubungan kunci pada teknik: extract method, rename, move</li>
    <li>Pokok rename pada subbab ini</li>
    <li>Pokok move pada kasus nyata pada subbab ini</li>
    <li>Kerangka: PEP 8 adalah konvensi gaya Python; dimensi hitung terkait: angka ajaib diganti konstanta bernama</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah teknik: extract method, rename, move, dibaca persis dalam pakem kelompok Pola Desain dan Kode Bersih: PEP 8 adalah konvensi gaya Python. Istilah penyusunnya — teknik: extract method; rename; move — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam besaran dan hubungan kunci pada teknik: extract method, rename, move. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: fungsi yang perlu kata dan saat dijelaskan sudah terlalu besar. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks teknik: extract method, rename, move.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada teknik: extract method, rename, move, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang besaran dan hubungan kunci pada teknik: extract method, rename, move yang memuat teknik: extract method: diketahui dan ditanyakan ditulis lebih dulu, pakem angka ajaib diganti konstanta bernama diterapkan pada teknik: extract method, rename, move baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada teknik: extract method diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada teknik: extract method, rename, move, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini besaran dan hubungan kunci pada teknik: extract method, rename, move dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Mekanisme teknik: extract method, rename, move langkah demi langkah") dan subbab berikutnya ("Salah tafsir yang lazim mengenai teknik: extract method, rename, move") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme teknik: extract method, rename, move langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, teknik: extract method, rename, move kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai teknik: extract method, rename, move", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Pemrograman dan Bahasa Pemrograman, pokok ini bertumpu pada pakem kode baik: mudah dibaca, dipelihara, diperluas dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada teknik: extract method, rename, move ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (fungsi yang perlu kata dan saat dijelaskan sudah terlalu besar); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>D. Salah tafsir yang lazim mengenai teknik: extract method, rename, move</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan teknik: extract method, rename, move secara tepat dalam rangkaian besaran dan hubungan kunci pada teknik: extract method, rename, move. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai teknik: extract method — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai teknik: extract method dalam besaran dan hubungan kunci pada teknik: extract method, rename, move</li>
    <li>Pokok rename pada subbab ini</li>
    <li>Pokok move pada subbab ini</li>
    <li>Kerangka: fungsi yang perlu kata dan saat dijelaskan sudah terlalu besar; kerangka kerja terkait: komentar hanya menjelaskan mengapa, bukan apa</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: teknik: extract method, rename, move dipahami mengikuti pakem kelompok Pola Desain dan Kode Bersih — PEP 8 adalah konvensi gaya Python. Unsur istilah yang menyusunnya (teknik: extract method; rename; move) diurai lebih dulu, sebab kekeliruan pada besaran dan hubungan kunci pada teknik: extract method, rename, move umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada teknik: extract method, rename, move bertumpu pada pakem kelompok ini: komentar hanya menjelaskan mengapa, bukan apa. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal teknik: extract method, rename, move dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi besaran dan hubungan kunci pada teknik: extract method, rename, move diambil kasus yang memuat teknik: extract method, lalu teknik: extract method, rename, move dikerjakan mengikuti pakem S pada SOLID: satu alasan untuk berubah sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data teknik: extract method dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga teknik: extract method, rename, move harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini besaran dan hubungan kunci pada teknik: extract method, rename, move dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Penerapan teknik: extract method, rename, move pada kasus nyata") dan subbab berikutnya ("Sejarah singkat pemahaman tentang teknik: extract method, rename, move") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan teknik: extract method, rename, move pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, teknik: extract method, rename, move kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang teknik: extract method, rename, move", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Pemrograman dan Bahasa Pemrograman, subbab ini menempati simpul yang menghubungkan besaran dan hubungan kunci pada teknik: extract method, rename, move dengan pakem fungsi yang perlu kata dan saat dijelaskan sudah terlalu besar; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada teknik: extract method, rename, move, kekeliruan khas pembaca adalah tertukar antara teknik: extract method dan rename, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>E. Sejarah singkat pemahaman tentang teknik: extract method, rename, move</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan teknik: extract method, rename, move secara tepat dalam rangkaian besaran dan hubungan kunci pada teknik: extract method, rename, move. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok teknik: extract method tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang teknik: extract method dalam besaran dan hubungan kunci pada teknik: extract method, rename, move</li>
    <li>Pokok rename pada subbab ini</li>
    <li>Pokok move pada subbab ini</li>
    <li>Kerangka: komentar hanya menjelaskan mengapa, bukan apa; kerangka kerja terkait: kode baik: mudah dibaca, dipelihara, diperluas</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti teknik: extract method, rename, move sebagaimana dirumuskan pakem kelompok Pola Desain dan Kode Bersih: PEP 8 adalah konvensi gaya Python. Unsur istilah yang menyusunnya (teknik: extract method; rename; move) diurai lebih dulu, sebab kekeliruan pada besaran dan hubungan kunci pada teknik: extract method, rename, move umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur teknik: extract method, rename, move diringkas oleh pakem kelompok berikut: angka ajaib diganti konstanta bernama. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi teknik: extract method, rename, move pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus teknik: extract method dari awal sampai akhir: rumusan soal, penerapan pakem fungsi yang perlu kata dan saat dijelaskan sudah terlalu besar pada teknik: extract method, rename, move, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data teknik: extract method yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang teknik: extract method, rename, move dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini besaran dan hubungan kunci pada teknik: extract method, rename, move dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai teknik: extract method, rename, move") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan teknik: extract method, rename, move") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai teknik: extract method, rename, move" sebagai bekal masuk; tanpa bekal itu, teknik: extract method, rename, move kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan teknik: extract method, rename, move", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Pemrograman dan Bahasa Pemrograman ditopang oleh pakem S pada SOLID: satu alasan untuk berubah; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil teknik: extract method, rename, move sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>F. Teknik pengukuran yang terkait dengan teknik: extract method, rename, move</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan teknik: extract method, rename, move secara tepat dalam rangkaian besaran dan hubungan kunci pada teknik: extract method, rename, move. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil teknik: extract method dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan teknik: extract method dalam besaran dan hubungan kunci pada teknik: extract method, rename, move</li>
    <li>Pokok rename pada subbab ini</li>
    <li>Pokok move pada subbab ini</li>
    <li>Kerangka: fungsi yang perlu kata dan saat dijelaskan sudah terlalu besar; kerangka kerja terkait: kode baik: mudah dibaca, dipelihara, diperluas</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah teknik: extract method, rename, move, dibaca persis dalam pakem kelompok Pola Desain dan Kode Bersih: S pada SOLID: satu alasan untuk berubah. Pembaca dikenalkan pada kosakata pokoknya — teknik: extract method; rename; move — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di besaran dan hubungan kunci pada teknik: extract method, rename, move, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: komentar hanya menjelaskan mengapa, bukan apa. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks teknik: extract method, rename, move.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada teknik: extract method, rename, move, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang besaran dan hubungan kunci pada teknik: extract method, rename, move yang memuat teknik: extract method: diketahui dan ditanyakan ditulis lebih dulu, pakem kode baik: mudah dibaca, dipelihara, diperluas diterapkan pada teknik: extract method, rename, move baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada teknik: extract method diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada teknik: extract method, rename, move, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini besaran dan hubungan kunci pada teknik: extract method, rename, move dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang teknik: extract method, rename, move") dan subbab berikutnya ("Sintesis sementara mengenai teknik: extract method, rename, move") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang teknik: extract method, rename, move" sebagai bekal masuk; tanpa bekal itu, teknik: extract method, rename, move kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai teknik: extract method, rename, move", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Pemrograman dan Bahasa Pemrograman, pokok ini bertumpu pada pakem angka ajaib diganti konstanta bernama dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada teknik: extract method, rename, move ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (komentar hanya menjelaskan mengapa, bukan apa); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>G. Sintesis sementara mengenai teknik: extract method, rename, move</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan teknik: extract method, rename, move secara tepat dalam rangkaian besaran dan hubungan kunci pada teknik: extract method, rename, move. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok teknik: extract method tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai teknik: extract method dalam besaran dan hubungan kunci pada teknik: extract method, rename, move</li>
    <li>Pokok rename pada subbab ini</li>
    <li>Pokok move pada subbab ini</li>
    <li>Kerangka: angka ajaib diganti konstanta bernama; kerangka kerja terkait: komentar hanya menjelaskan mengapa, bukan apa</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah teknik: extract method, rename, move, dibaca persis dalam pakem kelompok Pola Desain dan Kode Bersih: kode baik: mudah dibaca, dipelihara, diperluas. Pembaca dikenalkan pada kosakata pokoknya — teknik: extract method; rename; move — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di besaran dan hubungan kunci pada teknik: extract method, rename, move, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: komentar hanya menjelaskan mengapa, bukan apa. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks teknik: extract method, rename, move.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada teknik: extract method, rename, move, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang besaran dan hubungan kunci pada teknik: extract method, rename, move yang memuat teknik: extract method: diketahui dan ditanyakan ditulis lebih dulu, pakem angka ajaib diganti konstanta bernama diterapkan pada teknik: extract method, rename, move baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada teknik: extract method diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada teknik: extract method, rename, move, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam besaran dan hubungan kunci pada teknik: extract method, rename, move. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan teknik: extract method, rename, move") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan teknik: extract method, rename, move" sebagai bekal masuk; tanpa bekal itu, teknik: extract method, rename, move kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal besaran dan hubungan kunci pada teknik: extract method, rename, move untuk dipakai pada bab berikutnya, "Parameter penentu dan sensitivitasnya pada refactoring (code smell: long method, god class, duplicate code". Pada peta cabang Pemrograman dan Bahasa Pemrograman, pokok ini bertumpu pada pakem PEP 8 adalah konvensi gaya Python dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 16: Parameter penentu dan sensitivitasnya pada refactoring (code smell: long method, god class, duplicate code</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Refactoring: Code Smell dan Teknik" (Bidang Ilmu Komputer, cabang Pemrograman dan Bahasa Pemrograman, kelompok Pola Desain dan Kode Bersih). Isi bab bergerak melalui pengertian refactoring (code smell: long method, god class, duplicate code dan kedudukannya dalam bab ini; Penerapan refactoring (code smell: long method, god class, duplicate code pada kasus nyata; Batas keabsahan dan kegagalan model refactoring (code smell: long method, god class, duplicate code; Sejarah singkat pemahaman tentang refactoring (code smell: long method, god class, duplicate code. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan parameter penentu dan sensitivitasnya pada refactoring (code smell: long method, god class, duplicate code sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian refactoring (code smell: long method, god class, duplicate code dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan refactoring (code smell: long method, god class, duplicate code secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada refactoring (code smell: long method, god class, duplicate code. Pada akhir subbab, pembaca sanggup membedakan refactoring (code smell: long method dari god class dan memilih pendekatan yang tepat untuk masing-masing di dalam parameter penentu dan sensitivitasnya pada refactoring (code smell: long method, god class, duplicate code.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian refactoring (code smell: long method dalam parameter penentu dan sensitivitasnya pada refactoring (code smell: long method, god class, duplicate code</li>
    <li>Pokok god class pada subbab ini</li>
    <li>Pokok duplicate code pada subbab ini</li>
    <li>Kerangka: fungsi yang perlu kata dan saat dijelaskan sudah terlalu besar; dimensi hitung terkait: komentar hanya menjelaskan mengapa, bukan apa</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti refactoring (code smell: long method, god class, duplicate code sebagaimana dirumuskan pakem kelompok Pola Desain dan Kode Bersih: komentar hanya menjelaskan mengapa, bukan apa. Pembaca dikenalkan pada kosakata pokoknya — refactoring (code smell: long method; god class; duplicate code — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di parameter penentu dan sensitivitasnya pada refactoring (code smell: long method, god class, duplicate code, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur refactoring (code smell: long method, god class, duplicate code diringkas oleh pakem kelompok berikut: kode baik: mudah dibaca, dipelihara, diperluas. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi refactoring (code smell: long method, god class, duplicate code pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus refactoring (code smell: long method dari awal sampai akhir: rumusan soal, penerapan pakem S pada SOLID: satu alasan untuk berubah pada refactoring (code smell: long method, god class, duplicate code, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data refactoring (code smell: long method yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang refactoring (code smell: long method, god class, duplicate code dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam parameter penentu dan sensitivitasnya pada refactoring (code smell: long method, god class, duplicate code. Ruang subbab berikutnya ("Penerapan refactoring (code smell: long method, god class, duplicate code pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, refactoring (code smell: long method, god class, duplicate code meletakkan bekal bagi seluruh rangkaian parameter penentu dan sensitivitasnya pada refactoring (code smell: long method, god class, duplicate code. Ke depan, hasilnya diteruskan ke "Penerapan refactoring (code smell: long method, god class, duplicate code pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Pemrograman dan Bahasa Pemrograman ditopang oleh pakem PEP 8 adalah konvensi gaya Python; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil refactoring (code smell: long method, god class, duplicate code sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>B. Penerapan refactoring (code smell: long method, god class, duplicate code pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan refactoring (code smell: long method, god class, duplicate code secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada refactoring (code smell: long method, god class, duplicate code. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok refactoring (code smell: long method tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan refactoring (code smell: long method dalam parameter penentu dan sensitivitasnya pada refactoring (code smell: long method, god class, duplicate code</li>
    <li>Pokok god class pada subbab ini</li>
    <li>Pokok duplicate code pada kasus nyata pada subbab ini</li>
    <li>Kerangka: komentar hanya menjelaskan mengapa, bukan apa; dimensi hitung terkait: fungsi yang perlu kata dan saat dijelaskan sudah terlalu besar</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti refactoring (code smell: long method, god class, duplicate code sebagaimana dirumuskan pakem kelompok Pola Desain dan Kode Bersih: angka ajaib diganti konstanta bernama. Unsur istilah yang menyusunnya (refactoring (code smell: long method; god class; duplicate code) diurai lebih dulu, sebab kekeliruan pada parameter penentu dan sensitivitasnya pada refactoring (code smell: long method, god class, duplicate code umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur refactoring (code smell: long method, god class, duplicate code diringkas oleh pakem kelompok berikut: komentar hanya menjelaskan mengapa, bukan apa. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi refactoring (code smell: long method, god class, duplicate code pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus refactoring (code smell: long method dari awal sampai akhir: rumusan soal, penerapan pakem S pada SOLID: satu alasan untuk berubah pada refactoring (code smell: long method, god class, duplicate code, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data refactoring (code smell: long method yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang refactoring (code smell: long method, god class, duplicate code dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam parameter penentu dan sensitivitasnya pada refactoring (code smell: long method, god class, duplicate code. Ruang subbab sebelumnya ("Pengertian refactoring (code smell: long method, god class, duplicate code dan kedudukannya dalam bab ini") dan subbab berikutnya ("Batas keabsahan dan kegagalan model refactoring (code smell: long method, god class, duplicate code") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian refactoring (code smell: long method, god class, duplicate code dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, refactoring (code smell: long method, god class, duplicate code kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model refactoring (code smell: long method, god class, duplicate code", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Pemrograman dan Bahasa Pemrograman ditopang oleh pakem PEP 8 adalah konvensi gaya Python; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil refactoring (code smell: long method, god class, duplicate code sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada refactoring (code smell: long method, god class, duplicate code rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam parameter penentu dan sensitivitasnya pada refactoring (code smell: long method, god class, duplicate code. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem komentar hanya menjelaskan mengapa, bukan apa, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>C. Batas keabsahan dan kegagalan model refactoring (code smell: long method, god class, duplicate code</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan refactoring (code smell: long method, god class, duplicate code secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada refactoring (code smell: long method, god class, duplicate code. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok refactoring (code smell: long method tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam parameter penentu dan sensitivitasnya pada refactoring (code smell: long method, god class, duplicate code</li>
    <li>Pokok kegagalan model refactoring (code smell: long method pada subbab ini</li>
    <li>Pokok god class pada subbab ini</li>
    <li>Kerangka: PEP 8 adalah konvensi gaya Python; dimensi hitung terkait: S pada SOLID: satu alasan untuk berubah</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti refactoring (code smell: long method, god class, duplicate code sebagaimana dirumuskan pakem kelompok Pola Desain dan Kode Bersih: fungsi yang perlu kata dan saat dijelaskan sudah terlalu besar. Pembaca dikenalkan pada kosakata pokoknya — refactoring (code smell: long method; god class; duplicate code — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di parameter penentu dan sensitivitasnya pada refactoring (code smell: long method, god class, duplicate code, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur refactoring (code smell: long method, god class, duplicate code diringkas oleh pakem kelompok berikut: komentar hanya menjelaskan mengapa, bukan apa. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi refactoring (code smell: long method, god class, duplicate code pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus refactoring (code smell: long method dari awal sampai akhir: rumusan soal, penerapan pakem angka ajaib diganti konstanta bernama pada refactoring (code smell: long method, god class, duplicate code, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data refactoring (code smell: long method yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang refactoring (code smell: long method, god class, duplicate code dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini parameter penentu dan sensitivitasnya pada refactoring (code smell: long method, god class, duplicate code dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Penerapan refactoring (code smell: long method, god class, duplicate code pada kasus nyata") dan subbab berikutnya ("Sejarah singkat pemahaman tentang refactoring (code smell: long method, god class, duplicate code") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan refactoring (code smell: long method, god class, duplicate code pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, refactoring (code smell: long method, god class, duplicate code kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang refactoring (code smell: long method, god class, duplicate code", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Pemrograman dan Bahasa Pemrograman ditopang oleh pakem S pada SOLID: satu alasan untuk berubah; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil refactoring (code smell: long method, god class, duplicate code sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>D. Sejarah singkat pemahaman tentang refactoring (code smell: long method, god class, duplicate code</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan refactoring (code smell: long method, god class, duplicate code secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada refactoring (code smell: long method, god class, duplicate code. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai refactoring (code smell: long method — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang refactoring (code smell: long method dalam parameter penentu dan sensitivitasnya pada refactoring (code smell: long method, god class, duplicate code</li>
    <li>Pokok god class pada subbab ini</li>
    <li>Pokok duplicate code pada subbab ini</li>
    <li>Kerangka: komentar hanya menjelaskan mengapa, bukan apa; dimensi hitung terkait: kode baik: mudah dibaca, dipelihara, diperluas</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: refactoring (code smell: long method, god class, duplicate code dipahami mengikuti pakem kelompok Pola Desain dan Kode Bersih — PEP 8 adalah konvensi gaya Python. Istilah penyusunnya — refactoring (code smell: long method; god class; duplicate code — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam parameter penentu dan sensitivitasnya pada refactoring (code smell: long method, god class, duplicate code. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada refactoring (code smell: long method, god class, duplicate code bertumpu pada pakem kelompok ini: komentar hanya menjelaskan mengapa, bukan apa. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal refactoring (code smell: long method, god class, duplicate code dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi parameter penentu dan sensitivitasnya pada refactoring (code smell: long method, god class, duplicate code diambil kasus yang memuat refactoring (code smell: long method, lalu refactoring (code smell: long method, god class, duplicate code dikerjakan mengikuti pakem kode baik: mudah dibaca, dipelihara, diperluas sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data refactoring (code smell: long method dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga refactoring (code smell: long method, god class, duplicate code harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam parameter penentu dan sensitivitasnya pada refactoring (code smell: long method, god class, duplicate code. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model refactoring (code smell: long method, god class, duplicate code") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan refactoring (code smell: long method, god class, duplicate code") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model refactoring (code smell: long method, god class, duplicate code" sebagai bekal masuk; tanpa bekal itu, refactoring (code smell: long method, god class, duplicate code kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan refactoring (code smell: long method, god class, duplicate code", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Pemrograman dan Bahasa Pemrograman, subbab ini menempati simpul yang menghubungkan parameter penentu dan sensitivitasnya pada refactoring (code smell: long method, god class, duplicate code dengan pakem angka ajaib diganti konstanta bernama; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>E. Teknik pengukuran yang terkait dengan refactoring (code smell: long method, god class, duplicate code</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan refactoring (code smell: long method, god class, duplicate code secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada refactoring (code smell: long method, god class, duplicate code. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai refactoring (code smell: long method — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan refactoring (code smell: long method dalam parameter penentu dan sensitivitasnya pada refactoring (code smell: long method, god class, duplicate code</li>
    <li>Pokok god class pada subbab ini</li>
    <li>Pokok duplicate code pada subbab ini</li>
    <li>Kerangka: komentar hanya menjelaskan mengapa, bukan apa; kerangka kerja terkait: kode baik: mudah dibaca, dipelihara, diperluas</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah refactoring (code smell: long method, god class, duplicate code, dibaca persis dalam pakem kelompok Pola Desain dan Kode Bersih: PEP 8 adalah konvensi gaya Python. Unsur istilah yang menyusunnya (refactoring (code smell: long method; god class; duplicate code) diurai lebih dulu, sebab kekeliruan pada parameter penentu dan sensitivitasnya pada refactoring (code smell: long method, god class, duplicate code umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: S pada SOLID: satu alasan untuk berubah. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks refactoring (code smell: long method, god class, duplicate code.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada refactoring (code smell: long method, god class, duplicate code, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang parameter penentu dan sensitivitasnya pada refactoring (code smell: long method, god class, duplicate code yang memuat refactoring (code smell: long method: diketahui dan ditanyakan ditulis lebih dulu, pakem angka ajaib diganti konstanta bernama diterapkan pada refactoring (code smell: long method, god class, duplicate code baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada refactoring (code smell: long method diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada refactoring (code smell: long method, god class, duplicate code, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam parameter penentu dan sensitivitasnya pada refactoring (code smell: long method, god class, duplicate code. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang refactoring (code smell: long method, god class, duplicate code") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang refactoring (code smell: long method, god class, duplicate code" sebagai bekal masuk; tanpa bekal itu, refactoring (code smell: long method, god class, duplicate code kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal parameter penentu dan sensitivitasnya pada refactoring (code smell: long method, god class, duplicate code untuk dipakai pada bab berikutnya, "Teknik analisis terkait teknik: extract method, rename, move". Pada peta cabang Pemrograman dan Bahasa Pemrograman, pokok ini bertumpu pada pakem komentar hanya menjelaskan mengapa, bukan apa dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada refactoring (code smell: long method, god class, duplicate code ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (S pada SOLID: satu alasan untuk berubah); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

</details>

<details>
<summary><h2>Bab 17: Teknik analisis terkait teknik: extract method, rename, move</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Refactoring: Code Smell dan Teknik" (Bidang Ilmu Komputer, cabang Pemrograman dan Bahasa Pemrograman, kelompok Pola Desain dan Kode Bersih). Isi bab bergerak melalui pengertian teknik: extract method, rename, move dan kedudukannya dalam bab ini; Mekanisme teknik: extract method, rename, move langkah demi langkah; Bukti, data, dan contoh pendukung teknik: extract method, rename, move; Salah tafsir yang lazim mengenai teknik: extract method, rename, move. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan teknik analisis terkait teknik: extract method, rename, move sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian teknik: extract method, rename, move dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan teknik: extract method, rename, move secara tepat dalam rangkaian teknik analisis terkait teknik: extract method, rename, move. Pada akhir subbab, pembaca sanggup membedakan teknik: extract method dari rename dan memilih pendekatan yang tepat untuk masing-masing di dalam teknik analisis terkait teknik: extract method, rename, move.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian teknik: extract method dalam teknik analisis terkait teknik: extract method, rename, move</li>
    <li>Pokok rename pada subbab ini</li>
    <li>Pokok move pada subbab ini</li>
    <li>Kerangka: kode baik: mudah dibaca, dipelihara, diperluas; dimensi hitung terkait: fungsi yang perlu kata dan saat dijelaskan sudah terlalu besar</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: teknik: extract method, rename, move dipahami mengikuti pakem kelompok Pola Desain dan Kode Bersih — komentar hanya menjelaskan mengapa, bukan apa. Unsur istilah yang menyusunnya (teknik: extract method; rename; move) diurai lebih dulu, sebab kekeliruan pada teknik analisis terkait teknik: extract method, rename, move umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada teknik: extract method, rename, move bertumpu pada pakem kelompok ini: fungsi yang perlu kata dan saat dijelaskan sudah terlalu besar. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal teknik: extract method, rename, move dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi teknik analisis terkait teknik: extract method, rename, move diambil kasus yang memuat teknik: extract method, lalu teknik: extract method, rename, move dikerjakan mengikuti pakem angka ajaib diganti konstanta bernama sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data teknik: extract method dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga teknik: extract method, rename, move harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam teknik analisis terkait teknik: extract method, rename, move. Ruang subbab berikutnya ("Mekanisme teknik: extract method, rename, move langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, teknik: extract method, rename, move meletakkan bekal bagi seluruh rangkaian teknik analisis terkait teknik: extract method, rename, move. Ke depan, hasilnya diteruskan ke "Mekanisme teknik: extract method, rename, move langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Pemrograman dan Bahasa Pemrograman, subbab ini menempati simpul yang menghubungkan teknik analisis terkait teknik: extract method, rename, move dengan pakem S pada SOLID: satu alasan untuk berubah; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>B. Mekanisme teknik: extract method, rename, move langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan teknik: extract method, rename, move secara tepat dalam rangkaian teknik analisis terkait teknik: extract method, rename, move. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai teknik: extract method — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme teknik: extract method dalam teknik analisis terkait teknik: extract method, rename, move</li>
    <li>Pokok rename pada subbab ini</li>
    <li>Pokok move langkah demi langkah pada subbab ini</li>
    <li>Kerangka: fungsi yang perlu kata dan saat dijelaskan sudah terlalu besar; kerangka kerja terkait: S pada SOLID: satu alasan untuk berubah</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti teknik: extract method, rename, move sebagaimana dirumuskan pakem kelompok Pola Desain dan Kode Bersih: komentar hanya menjelaskan mengapa, bukan apa. Unsur istilah yang menyusunnya (teknik: extract method; rename; move) diurai lebih dulu, sebab kekeliruan pada teknik analisis terkait teknik: extract method, rename, move umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur teknik: extract method, rename, move diringkas oleh pakem kelompok berikut: kode baik: mudah dibaca, dipelihara, diperluas. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi teknik: extract method, rename, move pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus teknik: extract method dari awal sampai akhir: rumusan soal, penerapan pakem angka ajaib diganti konstanta bernama pada teknik: extract method, rename, move, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data teknik: extract method yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang teknik: extract method, rename, move dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini teknik analisis terkait teknik: extract method, rename, move dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pengertian teknik: extract method, rename, move dan kedudukannya dalam bab ini") dan subbab berikutnya ("Bukti, data, dan contoh pendukung teknik: extract method, rename, move") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian teknik: extract method, rename, move dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, teknik: extract method, rename, move kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung teknik: extract method, rename, move", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Pemrograman dan Bahasa Pemrograman ditopang oleh pakem fungsi yang perlu kata dan saat dijelaskan sudah terlalu besar; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil teknik: extract method, rename, move sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada teknik: extract method, rename, move rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam teknik analisis terkait teknik: extract method, rename, move. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem kode baik: mudah dibaca, dipelihara, diperluas, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>C. Bukti, data, dan contoh pendukung teknik: extract method, rename, move</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan teknik: extract method, rename, move secara tepat dalam rangkaian teknik analisis terkait teknik: extract method, rename, move. Pada akhir subbab, pembaca sanggup membedakan teknik: extract method dari rename dan memilih pendekatan yang tepat untuk masing-masing di dalam teknik analisis terkait teknik: extract method, rename, move.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam teknik analisis terkait teknik: extract method, rename, move</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung teknik: extract method pada subbab ini</li>
    <li>Kerangka: PEP 8 adalah konvensi gaya Python; dimensi hitung terkait: angka ajaib diganti konstanta bernama</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti teknik: extract method, rename, move sebagaimana dirumuskan pakem kelompok Pola Desain dan Kode Bersih: angka ajaib diganti konstanta bernama. Pembaca dikenalkan pada kosakata pokoknya — teknik: extract method; rename; move — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di teknik analisis terkait teknik: extract method, rename, move, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur teknik: extract method, rename, move diringkas oleh pakem kelompok berikut: kode baik: mudah dibaca, dipelihara, diperluas. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi teknik: extract method, rename, move pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus teknik: extract method dari awal sampai akhir: rumusan soal, penerapan pakem S pada SOLID: satu alasan untuk berubah pada teknik: extract method, rename, move, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data teknik: extract method yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang teknik: extract method, rename, move dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini teknik analisis terkait teknik: extract method, rename, move dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Mekanisme teknik: extract method, rename, move langkah demi langkah") dan subbab berikutnya ("Salah tafsir yang lazim mengenai teknik: extract method, rename, move") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme teknik: extract method, rename, move langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, teknik: extract method, rename, move kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai teknik: extract method, rename, move", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Pemrograman dan Bahasa Pemrograman ditopang oleh pakem fungsi yang perlu kata dan saat dijelaskan sudah terlalu besar; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil teknik: extract method, rename, move sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>D. Salah tafsir yang lazim mengenai teknik: extract method, rename, move</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan teknik: extract method, rename, move secara tepat dalam rangkaian teknik analisis terkait teknik: extract method, rename, move. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil teknik: extract method dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai teknik: extract method dalam teknik analisis terkait teknik: extract method, rename, move</li>
    <li>Pokok rename pada subbab ini</li>
    <li>Pokok move pada subbab ini</li>
    <li>Kerangka: komentar hanya menjelaskan mengapa, bukan apa; dimensi hitung terkait: fungsi yang perlu kata dan saat dijelaskan sudah terlalu besar</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: teknik: extract method, rename, move dipahami mengikuti pakem kelompok Pola Desain dan Kode Bersih — fungsi yang perlu kata dan saat dijelaskan sudah terlalu besar. Pembaca dikenalkan pada kosakata pokoknya — teknik: extract method; rename; move — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di teknik analisis terkait teknik: extract method, rename, move, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada teknik: extract method, rename, move bertumpu pada pakem kelompok ini: angka ajaib diganti konstanta bernama. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal teknik: extract method, rename, move dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi teknik analisis terkait teknik: extract method, rename, move diambil kasus yang memuat teknik: extract method, lalu teknik: extract method, rename, move dikerjakan mengikuti pakem PEP 8 adalah konvensi gaya Python sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data teknik: extract method dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga teknik: extract method, rename, move harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini teknik analisis terkait teknik: extract method, rename, move dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung teknik: extract method, rename, move") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam teknik: extract method, rename, move") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung teknik: extract method, rename, move" sebagai bekal masuk; tanpa bekal itu, teknik: extract method, rename, move kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam teknik: extract method, rename, move", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Pemrograman dan Bahasa Pemrograman, subbab ini menempati simpul yang menghubungkan teknik analisis terkait teknik: extract method, rename, move dengan pakem komentar hanya menjelaskan mengapa, bukan apa; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada teknik: extract method, rename, move, kekeliruan khas pembaca adalah tertukar antara teknik: extract method dan rename, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>E. Perbandingan dengan pendekatan lain dalam teknik: extract method, rename, move</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan teknik: extract method, rename, move secara tepat dalam rangkaian teknik analisis terkait teknik: extract method, rename, move. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil teknik: extract method dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam teknik: extract method dalam teknik analisis terkait teknik: extract method, rename, move</li>
    <li>Pokok rename pada subbab ini</li>
    <li>Pokok move pada subbab ini</li>
    <li>Kerangka: kode baik: mudah dibaca, dipelihara, diperluas; dimensi hitung terkait: fungsi yang perlu kata dan saat dijelaskan sudah terlalu besar</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti teknik: extract method, rename, move sebagaimana dirumuskan pakem kelompok Pola Desain dan Kode Bersih: komentar hanya menjelaskan mengapa, bukan apa. Pembaca dikenalkan pada kosakata pokoknya — teknik: extract method; rename; move — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di teknik analisis terkait teknik: extract method, rename, move, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur teknik: extract method, rename, move diringkas oleh pakem kelompok berikut: S pada SOLID: satu alasan untuk berubah. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi teknik: extract method, rename, move pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus teknik: extract method dari awal sampai akhir: rumusan soal, penerapan pakem angka ajaib diganti konstanta bernama pada teknik: extract method, rename, move, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data teknik: extract method yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang teknik: extract method, rename, move dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam teknik analisis terkait teknik: extract method, rename, move. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai teknik: extract method, rename, move") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai teknik: extract method, rename, move" sebagai bekal masuk; tanpa bekal itu, teknik: extract method, rename, move kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal teknik analisis terkait teknik: extract method, rename, move untuk dipakai pada bab berikutnya, "Model teoretis untuk aplikasi: maintainability, tech debt)". Kedudukan subbab ini pada cabang Pemrograman dan Bahasa Pemrograman ditopang oleh pakem PEP 8 adalah konvensi gaya Python; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil teknik: extract method, rename, move sebagai bahan mentahnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 18: Model teoretis untuk aplikasi: maintainability, tech debt)</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Refactoring: Code Smell dan Teknik" (Bidang Ilmu Komputer, cabang Pemrograman dan Bahasa Pemrograman, kelompok Pola Desain dan Kode Bersih). Isi bab bergerak melalui pengertian aplikasi: maintainability, tech debt) dan kedudukannya dalam bab ini; Pertanyaan terbuka terkait aplikasi: maintainability, tech debt); Sejarah singkat pemahaman tentang aplikasi: maintainability, tech debt); Teknik pengukuran yang terkait dengan aplikasi: maintainability, tech debt). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan model teoretis untuk aplikasi: maintainability, tech debt) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian aplikasi: maintainability, tech debt) dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi: maintainability, tech debt) secara tepat dalam rangkaian model teoretis untuk aplikasi: maintainability, tech debt). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok aplikasi: maintainability tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian aplikasi: maintainability dalam model teoretis untuk aplikasi: maintainability, tech debt)</li>
    <li>Pokok tech debt) pada subbab ini</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: angka ajaib diganti konstanta bernama; kerangka kerja terkait: PEP 8 adalah konvensi gaya Python</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aplikasi: maintainability, tech debt) sebagaimana dirumuskan pakem kelompok Pola Desain dan Kode Bersih: fungsi yang perlu kata dan saat dijelaskan sudah terlalu besar. Istilah penyusunnya — aplikasi: maintainability; tech debt) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam model teoretis untuk aplikasi: maintainability, tech debt). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aplikasi: maintainability, tech debt) diringkas oleh pakem kelompok berikut: kode baik: mudah dibaca, dipelihara, diperluas. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aplikasi: maintainability, tech debt) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aplikasi: maintainability dari awal sampai akhir: rumusan soal, penerapan pakem S pada SOLID: satu alasan untuk berubah pada aplikasi: maintainability, tech debt), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aplikasi: maintainability yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aplikasi: maintainability, tech debt) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam model teoretis untuk aplikasi: maintainability, tech debt). Ruang subbab berikutnya ("Pertanyaan terbuka terkait aplikasi: maintainability, tech debt)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, aplikasi: maintainability, tech debt) meletakkan bekal bagi seluruh rangkaian model teoretis untuk aplikasi: maintainability, tech debt). Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait aplikasi: maintainability, tech debt)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Pemrograman dan Bahasa Pemrograman ditopang oleh pakem PEP 8 adalah konvensi gaya Python; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aplikasi: maintainability, tech debt) sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>B. Pertanyaan terbuka terkait aplikasi: maintainability, tech debt)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi: maintainability, tech debt) secara tepat dalam rangkaian model teoretis untuk aplikasi: maintainability, tech debt). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai aplikasi: maintainability — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait aplikasi: maintainability dalam model teoretis untuk aplikasi: maintainability, tech debt)</li>
    <li>Pokok tech debt) pada subbab ini</li>
    <li>Kerangka: angka ajaib diganti konstanta bernama; dimensi hitung terkait: komentar hanya menjelaskan mengapa, bukan apa</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi: maintainability, tech debt) dipahami mengikuti pakem kelompok Pola Desain dan Kode Bersih — S pada SOLID: satu alasan untuk berubah. Unsur istilah yang menyusunnya (aplikasi: maintainability; tech debt)) diurai lebih dulu, sebab kekeliruan pada model teoretis untuk aplikasi: maintainability, tech debt) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi: maintainability, tech debt) bertumpu pada pakem kelompok ini: komentar hanya menjelaskan mengapa, bukan apa. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi: maintainability, tech debt) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi model teoretis untuk aplikasi: maintainability, tech debt) diambil kasus yang memuat aplikasi: maintainability, lalu aplikasi: maintainability, tech debt) dikerjakan mengikuti pakem kode baik: mudah dibaca, dipelihara, diperluas sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi: maintainability dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi: maintainability, tech debt) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam model teoretis untuk aplikasi: maintainability, tech debt). Ruang subbab sebelumnya ("Pengertian aplikasi: maintainability, tech debt) dan kedudukannya dalam bab ini") dan subbab berikutnya ("Sejarah singkat pemahaman tentang aplikasi: maintainability, tech debt)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian aplikasi: maintainability, tech debt) dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, aplikasi: maintainability, tech debt) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang aplikasi: maintainability, tech debt)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Pemrograman dan Bahasa Pemrograman, subbab ini menempati simpul yang menghubungkan model teoretis untuk aplikasi: maintainability, tech debt) dengan pakem fungsi yang perlu kata dan saat dijelaskan sudah terlalu besar; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>C. Sejarah singkat pemahaman tentang aplikasi: maintainability, tech debt)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi: maintainability, tech debt) secara tepat dalam rangkaian model teoretis untuk aplikasi: maintainability, tech debt). Pada akhir subbab, pembaca sanggup membedakan aplikasi: maintainability dari tech debt) dan memilih pendekatan yang tepat untuk masing-masing di dalam model teoretis untuk aplikasi: maintainability, tech debt).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang aplikasi: maintainability dalam model teoretis untuk aplikasi: maintainability, tech debt)</li>
    <li>Pokok tech debt) pada subbab ini</li>
    <li>Kerangka: kode baik: mudah dibaca, dipelihara, diperluas; dimensi hitung terkait: S pada SOLID: satu alasan untuk berubah</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi: maintainability, tech debt), dibaca persis dalam pakem kelompok Pola Desain dan Kode Bersih: kode baik: mudah dibaca, dipelihara, diperluas. Unsur istilah yang menyusunnya (aplikasi: maintainability; tech debt)) diurai lebih dulu, sebab kekeliruan pada model teoretis untuk aplikasi: maintainability, tech debt) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: fungsi yang perlu kata dan saat dijelaskan sudah terlalu besar. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi: maintainability, tech debt).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi: maintainability, tech debt), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang model teoretis untuk aplikasi: maintainability, tech debt) yang memuat aplikasi: maintainability: diketahui dan ditanyakan ditulis lebih dulu, pakem S pada SOLID: satu alasan untuk berubah diterapkan pada aplikasi: maintainability, tech debt) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi: maintainability diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi: maintainability, tech debt), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini model teoretis untuk aplikasi: maintainability, tech debt) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait aplikasi: maintainability, tech debt)") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan aplikasi: maintainability, tech debt)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait aplikasi: maintainability, tech debt)" sebagai bekal masuk; tanpa bekal itu, aplikasi: maintainability, tech debt) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan aplikasi: maintainability, tech debt)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Pemrograman dan Bahasa Pemrograman, pokok ini bertumpu pada pakem angka ajaib diganti konstanta bernama dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>D. Teknik pengukuran yang terkait dengan aplikasi: maintainability, tech debt)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi: maintainability, tech debt) secara tepat dalam rangkaian model teoretis untuk aplikasi: maintainability, tech debt). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok aplikasi: maintainability tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan aplikasi: maintainability dalam model teoretis untuk aplikasi: maintainability, tech debt)</li>
    <li>Pokok tech debt) pada subbab ini</li>
    <li>Kerangka: komentar hanya menjelaskan mengapa, bukan apa; dimensi hitung terkait: PEP 8 adalah konvensi gaya Python</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi: maintainability, tech debt), dibaca persis dalam pakem kelompok Pola Desain dan Kode Bersih: kode baik: mudah dibaca, dipelihara, diperluas. Istilah penyusunnya — aplikasi: maintainability; tech debt) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam model teoretis untuk aplikasi: maintainability, tech debt). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: S pada SOLID: satu alasan untuk berubah. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi: maintainability, tech debt).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi: maintainability, tech debt), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang model teoretis untuk aplikasi: maintainability, tech debt) yang memuat aplikasi: maintainability: diketahui dan ditanyakan ditulis lebih dulu, pakem PEP 8 adalah konvensi gaya Python diterapkan pada aplikasi: maintainability, tech debt) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi: maintainability diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi: maintainability, tech debt), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam model teoretis untuk aplikasi: maintainability, tech debt). Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang aplikasi: maintainability, tech debt)") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam aplikasi: maintainability, tech debt)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang aplikasi: maintainability, tech debt)" sebagai bekal masuk; tanpa bekal itu, aplikasi: maintainability, tech debt) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam aplikasi: maintainability, tech debt)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Pemrograman dan Bahasa Pemrograman, pokok ini bertumpu pada pakem komentar hanya menjelaskan mengapa, bukan apa dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada aplikasi: maintainability, tech debt) ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (S pada SOLID: satu alasan untuk berubah); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>E. Perbandingan dengan pendekatan lain dalam aplikasi: maintainability, tech debt)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi: maintainability, tech debt) secara tepat dalam rangkaian model teoretis untuk aplikasi: maintainability, tech debt). Pada akhir subbab, pembaca sanggup membedakan aplikasi: maintainability dari tech debt) dan memilih pendekatan yang tepat untuk masing-masing di dalam model teoretis untuk aplikasi: maintainability, tech debt).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam aplikasi: maintainability dalam model teoretis untuk aplikasi: maintainability, tech debt)</li>
    <li>Pokok tech debt) pada subbab ini</li>
    <li>Kerangka: komentar hanya menjelaskan mengapa, bukan apa; kerangka kerja terkait: kode baik: mudah dibaca, dipelihara, diperluas</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi: maintainability, tech debt) dipahami mengikuti pakem kelompok Pola Desain dan Kode Bersih — kode baik: mudah dibaca, dipelihara, diperluas. Istilah penyusunnya — aplikasi: maintainability; tech debt) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam model teoretis untuk aplikasi: maintainability, tech debt). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi: maintainability, tech debt) bertumpu pada pakem kelompok ini: S pada SOLID: satu alasan untuk berubah. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi: maintainability, tech debt) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi model teoretis untuk aplikasi: maintainability, tech debt) diambil kasus yang memuat aplikasi: maintainability, lalu aplikasi: maintainability, tech debt) dikerjakan mengikuti pakem komentar hanya menjelaskan mengapa, bukan apa sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi: maintainability dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi: maintainability, tech debt) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam model teoretis untuk aplikasi: maintainability, tech debt). Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan aplikasi: maintainability, tech debt)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan aplikasi: maintainability, tech debt)" sebagai bekal masuk; tanpa bekal itu, aplikasi: maintainability, tech debt) kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal model teoretis untuk aplikasi: maintainability, tech debt) untuk dipakai pada bab berikutnya, "Sintesis dan pertanyaan terbuka: refactoring: Code Smell dan Teknik". Dalam susunan cabang Pemrograman dan Bahasa Pemrograman, subbab ini menempati simpul yang menghubungkan model teoretis untuk aplikasi: maintainability, tech debt) dengan pakem angka ajaib diganti konstanta bernama; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 19: Sintesis dan pertanyaan terbuka: refactoring: Code Smell dan Teknik</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Refactoring: Code Smell dan Teknik" (Bidang Ilmu Komputer, cabang Pemrograman dan Bahasa Pemrograman, kelompok Pola Desain dan Kode Bersih). Isi bab bergerak melalui besaran penentu dan hubungan dasar sintesis dan pertanyaan terbuka buku ini; Mekanisme sintesis dan pertanyaan terbuka buku ini langkah demi langkah; Penerapan sintesis dan pertanyaan terbuka buku ini pada kasus nyata; Salah tafsir yang lazim mengenai sintesis dan pertanyaan terbuka buku ini. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan sintesis dan pertanyaan terbuka: refactoring: Code Smell dan Teknik sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar sintesis dan pertanyaan terbuka buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: refactoring: Code Smell dan Teknik. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai sintesis — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam sintesis dan pertanyaan terbuka: refactoring: Code Smell dan Teknik</li>
    <li>Pokok hubungan dasar sintesis pada subbab ini</li>
    <li>Pokok pertanyaan terbuka buku ini pada subbab ini</li>
    <li>Kerangka: kode baik: mudah dibaca, dipelihara, diperluas; dimensi hitung terkait: komentar hanya menjelaskan mengapa, bukan apa</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti sintesis dan pertanyaan terbuka buku ini sebagaimana dirumuskan pakem kelompok Pola Desain dan Kode Bersih: angka ajaib diganti konstanta bernama. Istilah penyusunnya — sintesis; pertanyaan terbuka buku ini — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam sintesis dan pertanyaan terbuka: refactoring: Code Smell dan Teknik. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur sintesis dan pertanyaan terbuka buku ini diringkas oleh pakem kelompok berikut: S pada SOLID: satu alasan untuk berubah. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi sintesis dan pertanyaan terbuka buku ini pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus sintesis dari awal sampai akhir: rumusan soal, penerapan pakem PEP 8 adalah konvensi gaya Python pada sintesis dan pertanyaan terbuka buku ini, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data sintesis yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang sintesis dan pertanyaan terbuka buku ini dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam sintesis dan pertanyaan terbuka: refactoring: Code Smell dan Teknik. Ruang subbab berikutnya ("Mekanisme sintesis dan pertanyaan terbuka buku ini langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, sintesis dan pertanyaan terbuka buku ini meletakkan bekal bagi seluruh rangkaian sintesis dan pertanyaan terbuka: refactoring: Code Smell dan Teknik. Ke depan, hasilnya diteruskan ke "Mekanisme sintesis dan pertanyaan terbuka buku ini langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Pemrograman dan Bahasa Pemrograman ditopang oleh pakem komentar hanya menjelaskan mengapa, bukan apa; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil sintesis dan pertanyaan terbuka buku ini sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada sintesis dan pertanyaan terbuka buku ini rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam sintesis dan pertanyaan terbuka: refactoring: Code Smell dan Teknik. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem S pada SOLID: satu alasan untuk berubah, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>B. Mekanisme sintesis dan pertanyaan terbuka buku ini langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: refactoring: Code Smell dan Teknik. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok sintesis tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme sintesis dalam sintesis dan pertanyaan terbuka: refactoring: Code Smell dan Teknik</li>
    <li>Pokok pertanyaan terbuka buku ini langkah demi langkah pada subbab ini</li>
    <li>Kerangka: fungsi yang perlu kata dan saat dijelaskan sudah terlalu besar; kerangka kerja terkait: S pada SOLID: satu alasan untuk berubah</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah sintesis dan pertanyaan terbuka buku ini, dibaca persis dalam pakem kelompok Pola Desain dan Kode Bersih: PEP 8 adalah konvensi gaya Python. Unsur istilah yang menyusunnya (sintesis; pertanyaan terbuka buku ini) diurai lebih dulu, sebab kekeliruan pada sintesis dan pertanyaan terbuka: refactoring: Code Smell dan Teknik umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: kode baik: mudah dibaca, dipelihara, diperluas. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks sintesis dan pertanyaan terbuka buku ini.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada sintesis dan pertanyaan terbuka buku ini, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang sintesis dan pertanyaan terbuka: refactoring: Code Smell dan Teknik yang memuat sintesis: diketahui dan ditanyakan ditulis lebih dulu, pakem S pada SOLID: satu alasan untuk berubah diterapkan pada sintesis dan pertanyaan terbuka buku ini baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada sintesis diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada sintesis dan pertanyaan terbuka buku ini, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam sintesis dan pertanyaan terbuka: refactoring: Code Smell dan Teknik. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar sintesis dan pertanyaan terbuka buku ini") dan subbab berikutnya ("Penerapan sintesis dan pertanyaan terbuka buku ini pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar sintesis dan pertanyaan terbuka buku ini" sebagai bekal masuk; tanpa bekal itu, sintesis dan pertanyaan terbuka buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan sintesis dan pertanyaan terbuka buku ini pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Pemrograman dan Bahasa Pemrograman, pokok ini bertumpu pada pakem angka ajaib diganti konstanta bernama dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada sintesis dan pertanyaan terbuka buku ini ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (kode baik: mudah dibaca, dipelihara, diperluas); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>C. Penerapan sintesis dan pertanyaan terbuka buku ini pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: refactoring: Code Smell dan Teknik. Pada akhir subbab, pembaca sanggup membedakan sintesis dari pertanyaan terbuka buku ini dan memilih pendekatan yang tepat untuk masing-masing di dalam sintesis dan pertanyaan terbuka: refactoring: Code Smell dan Teknik.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan sintesis dalam sintesis dan pertanyaan terbuka: refactoring: Code Smell dan Teknik</li>
    <li>Pokok pertanyaan terbuka buku ini pada kasus nyata pada subbab ini</li>
    <li>Kerangka: S pada SOLID: satu alasan untuk berubah; kerangka kerja terkait: angka ajaib diganti konstanta bernama</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti sintesis dan pertanyaan terbuka buku ini sebagaimana dirumuskan pakem kelompok Pola Desain dan Kode Bersih: komentar hanya menjelaskan mengapa, bukan apa. Unsur istilah yang menyusunnya (sintesis; pertanyaan terbuka buku ini) diurai lebih dulu, sebab kekeliruan pada sintesis dan pertanyaan terbuka: refactoring: Code Smell dan Teknik umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur sintesis dan pertanyaan terbuka buku ini diringkas oleh pakem kelompok berikut: S pada SOLID: satu alasan untuk berubah. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi sintesis dan pertanyaan terbuka buku ini pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus sintesis dari awal sampai akhir: rumusan soal, penerapan pakem PEP 8 adalah konvensi gaya Python pada sintesis dan pertanyaan terbuka buku ini, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data sintesis yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang sintesis dan pertanyaan terbuka buku ini dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam sintesis dan pertanyaan terbuka: refactoring: Code Smell dan Teknik. Ruang subbab sebelumnya ("Mekanisme sintesis dan pertanyaan terbuka buku ini langkah demi langkah") dan subbab berikutnya ("Salah tafsir yang lazim mengenai sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme sintesis dan pertanyaan terbuka buku ini langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, sintesis dan pertanyaan terbuka buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai sintesis dan pertanyaan terbuka buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Pemrograman dan Bahasa Pemrograman ditopang oleh pakem fungsi yang perlu kata dan saat dijelaskan sudah terlalu besar; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil sintesis dan pertanyaan terbuka buku ini sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada sintesis dan pertanyaan terbuka buku ini rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam sintesis dan pertanyaan terbuka: refactoring: Code Smell dan Teknik. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem S pada SOLID: satu alasan untuk berubah, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>D. Salah tafsir yang lazim mengenai sintesis dan pertanyaan terbuka buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: refactoring: Code Smell dan Teknik. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai sintesis — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai sintesis dalam sintesis dan pertanyaan terbuka: refactoring: Code Smell dan Teknik</li>
    <li>Pokok pertanyaan terbuka buku ini pada subbab ini</li>
    <li>Kerangka: kode baik: mudah dibaca, dipelihara, diperluas; kerangka kerja terkait: PEP 8 adalah konvensi gaya Python</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah sintesis dan pertanyaan terbuka buku ini, dibaca persis dalam pakem kelompok Pola Desain dan Kode Bersih: PEP 8 adalah konvensi gaya Python. Istilah penyusunnya — sintesis; pertanyaan terbuka buku ini — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam sintesis dan pertanyaan terbuka: refactoring: Code Smell dan Teknik. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: S pada SOLID: satu alasan untuk berubah. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks sintesis dan pertanyaan terbuka buku ini.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada sintesis dan pertanyaan terbuka buku ini, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang sintesis dan pertanyaan terbuka: refactoring: Code Smell dan Teknik yang memuat sintesis: diketahui dan ditanyakan ditulis lebih dulu, pakem kode baik: mudah dibaca, dipelihara, diperluas diterapkan pada sintesis dan pertanyaan terbuka buku ini baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada sintesis diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada sintesis dan pertanyaan terbuka buku ini, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini sintesis dan pertanyaan terbuka: refactoring: Code Smell dan Teknik dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Penerapan sintesis dan pertanyaan terbuka buku ini pada kasus nyata") dan subbab berikutnya ("Pertanyaan terbuka terkait sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan sintesis dan pertanyaan terbuka buku ini pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, sintesis dan pertanyaan terbuka buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait sintesis dan pertanyaan terbuka buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Pemrograman dan Bahasa Pemrograman, pokok ini bertumpu pada pakem fungsi yang perlu kata dan saat dijelaskan sudah terlalu besar dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada sintesis dan pertanyaan terbuka buku ini ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (S pada SOLID: satu alasan untuk berubah); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>E. Pertanyaan terbuka terkait sintesis dan pertanyaan terbuka buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: refactoring: Code Smell dan Teknik. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil sintesis dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait sintesis dalam sintesis dan pertanyaan terbuka: refactoring: Code Smell dan Teknik</li>
    <li>Pokok pertanyaan terbuka buku ini pada subbab ini</li>
    <li>Kerangka: komentar hanya menjelaskan mengapa, bukan apa; kerangka kerja terkait: PEP 8 adalah konvensi gaya Python</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: sintesis dan pertanyaan terbuka buku ini dipahami mengikuti pakem kelompok Pola Desain dan Kode Bersih — kode baik: mudah dibaca, dipelihara, diperluas. Istilah penyusunnya — sintesis; pertanyaan terbuka buku ini — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam sintesis dan pertanyaan terbuka: refactoring: Code Smell dan Teknik. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada sintesis dan pertanyaan terbuka buku ini bertumpu pada pakem kelompok ini: komentar hanya menjelaskan mengapa, bukan apa. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal sintesis dan pertanyaan terbuka buku ini dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi sintesis dan pertanyaan terbuka: refactoring: Code Smell dan Teknik diambil kasus yang memuat sintesis, lalu sintesis dan pertanyaan terbuka buku ini dikerjakan mengikuti pakem fungsi yang perlu kata dan saat dijelaskan sudah terlalu besar sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data sintesis dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga sintesis dan pertanyaan terbuka buku ini harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam sintesis dan pertanyaan terbuka: refactoring: Code Smell dan Teknik. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai sintesis dan pertanyaan terbuka buku ini") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai sintesis dan pertanyaan terbuka buku ini" sebagai bekal masuk; tanpa bekal itu, sintesis dan pertanyaan terbuka buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan sintesis dan pertanyaan terbuka buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Pemrograman dan Bahasa Pemrograman, subbab ini menempati simpul yang menghubungkan sintesis dan pertanyaan terbuka: refactoring: Code Smell dan Teknik dengan pakem S pada SOLID: satu alasan untuk berubah; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>F. Teknik pengukuran yang terkait dengan sintesis dan pertanyaan terbuka buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: refactoring: Code Smell dan Teknik. Pada akhir subbab, pembaca sanggup membedakan sintesis dari pertanyaan terbuka buku ini dan memilih pendekatan yang tepat untuk masing-masing di dalam sintesis dan pertanyaan terbuka: refactoring: Code Smell dan Teknik.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan sintesis dalam sintesis dan pertanyaan terbuka: refactoring: Code Smell dan Teknik</li>
    <li>Pokok pertanyaan terbuka buku ini pada subbab ini</li>
    <li>Kerangka: angka ajaib diganti konstanta bernama; dimensi hitung terkait: kode baik: mudah dibaca, dipelihara, diperluas</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti sintesis dan pertanyaan terbuka buku ini sebagaimana dirumuskan pakem kelompok Pola Desain dan Kode Bersih: S pada SOLID: satu alasan untuk berubah. Istilah penyusunnya — sintesis; pertanyaan terbuka buku ini — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam sintesis dan pertanyaan terbuka: refactoring: Code Smell dan Teknik. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur sintesis dan pertanyaan terbuka buku ini diringkas oleh pakem kelompok berikut: PEP 8 adalah konvensi gaya Python. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi sintesis dan pertanyaan terbuka buku ini pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus sintesis dari awal sampai akhir: rumusan soal, penerapan pakem fungsi yang perlu kata dan saat dijelaskan sudah terlalu besar pada sintesis dan pertanyaan terbuka buku ini, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data sintesis yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang sintesis dan pertanyaan terbuka buku ini dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam sintesis dan pertanyaan terbuka: refactoring: Code Smell dan Teknik. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait sintesis dan pertanyaan terbuka buku ini") dan subbab berikutnya ("Sintesis sementara mengenai sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait sintesis dan pertanyaan terbuka buku ini" sebagai bekal masuk; tanpa bekal itu, sintesis dan pertanyaan terbuka buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai sintesis dan pertanyaan terbuka buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Pemrograman dan Bahasa Pemrograman ditopang oleh pakem angka ajaib diganti konstanta bernama; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil sintesis dan pertanyaan terbuka buku ini sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada sintesis dan pertanyaan terbuka buku ini rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam sintesis dan pertanyaan terbuka: refactoring: Code Smell dan Teknik. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem PEP 8 adalah konvensi gaya Python, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>G. Sintesis sementara mengenai sintesis dan pertanyaan terbuka buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: refactoring: Code Smell dan Teknik. Pada akhir subbab, pembaca sanggup membedakan sintesis dari pertanyaan terbuka buku ini dan memilih pendekatan yang tepat untuk masing-masing di dalam sintesis dan pertanyaan terbuka: refactoring: Code Smell dan Teknik.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai sintesis dalam sintesis dan pertanyaan terbuka: refactoring: Code Smell dan Teknik</li>
    <li>Pokok pertanyaan terbuka buku ini pada subbab ini</li>
    <li>Kerangka: PEP 8 adalah konvensi gaya Python; dimensi hitung terkait: kode baik: mudah dibaca, dipelihara, diperluas</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah sintesis dan pertanyaan terbuka buku ini, dibaca persis dalam pakem kelompok Pola Desain dan Kode Bersih: fungsi yang perlu kata dan saat dijelaskan sudah terlalu besar. Unsur istilah yang menyusunnya (sintesis; pertanyaan terbuka buku ini) diurai lebih dulu, sebab kekeliruan pada sintesis dan pertanyaan terbuka: refactoring: Code Smell dan Teknik umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: komentar hanya menjelaskan mengapa, bukan apa. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks sintesis dan pertanyaan terbuka buku ini.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada sintesis dan pertanyaan terbuka buku ini, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang sintesis dan pertanyaan terbuka: refactoring: Code Smell dan Teknik yang memuat sintesis: diketahui dan ditanyakan ditulis lebih dulu, pakem S pada SOLID: satu alasan untuk berubah diterapkan pada sintesis dan pertanyaan terbuka buku ini baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada sintesis diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada sintesis dan pertanyaan terbuka buku ini, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini sintesis dan pertanyaan terbuka: refactoring: Code Smell dan Teknik dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan sintesis dan pertanyaan terbuka buku ini" sebagai bekal masuk; tanpa bekal itu, sintesis dan pertanyaan terbuka buku ini kehilangan titik berangkatnya. Sebagai subbab penutup, pokok ini menjadi bekal akhir buku dan jembatan ke buku lain dalam kelompok Pola Desain dan Kode Bersih. Pada peta cabang Pemrograman dan Bahasa Pemrograman, pokok ini bertumpu pada pakem kode baik: mudah dibaca, dipelihara, diperluas dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>
