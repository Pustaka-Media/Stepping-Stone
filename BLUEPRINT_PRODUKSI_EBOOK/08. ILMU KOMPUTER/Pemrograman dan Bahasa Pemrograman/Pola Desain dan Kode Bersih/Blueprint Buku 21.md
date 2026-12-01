<h1>SOLID: Single hingga Dependency Inversion</h1>

<h2>Daftar Bab Buku 21</h2>

<p><strong>Batas Cakupan:</strong> SOLID (single responsibility, open/closed, Liskov substitution, interface segregation, dependency inversion); aplikasi (maintainable code, refactoring). TIDAK membahas clean code secara umum (dibahas di Buku 22)</p>

<details>
<summary><h2>Bab 1: Peta dan kedudukan bahasan: SOLID: Single hingga Dependency Inversion</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "SOLID: Single hingga Dependency Inversion" (Bidang Ilmu Komputer, cabang Pemrograman dan Bahasa Pemrograman, kelompok Pola Desain dan Kode Bersih). Isi bab bergerak melalui pengertian peta dan kedudukan bahasan buku ini dan kedudukannya dalam bab ini; Mekanisme peta dan kedudukan bahasan buku ini langkah demi langkah; Bukti, data, dan contoh pendukung peta dan kedudukan bahasan buku ini; Penerapan peta dan kedudukan bahasan buku ini pada kasus nyata. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan peta dan kedudukan bahasan: SOLID: Single hingga Dependency Inversion sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian peta dan kedudukan bahasan buku ini dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: SOLID: Single hingga Dependency Inversion. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai peta — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian peta dalam peta dan kedudukan bahasan: SOLID: Single hingga Dependency Inversion</li>
    <li>Pokok kedudukan bahasan buku ini pada subbab ini</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: kode baik: mudah dibaca, dipelihara, diperluas; dimensi hitung terkait: fungsi yang perlu kata dan saat dijelaskan sudah terlalu besar</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah peta dan kedudukan bahasan buku ini, dibaca persis dalam pakem kelompok Pola Desain dan Kode Bersih: S pada SOLID: satu alasan untuk berubah. Pembaca dikenalkan pada kosakata pokoknya — peta; kedudukan bahasan buku ini — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di peta dan kedudukan bahasan: SOLID: Single hingga Dependency Inversion, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: PEP 8 adalah konvensi gaya Python. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks peta dan kedudukan bahasan buku ini.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada peta dan kedudukan bahasan buku ini, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang peta dan kedudukan bahasan: SOLID: Single hingga Dependency Inversion yang memuat peta: diketahui dan ditanyakan ditulis lebih dulu, pakem komentar hanya menjelaskan mengapa, bukan apa diterapkan pada peta dan kedudukan bahasan buku ini baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada peta diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada peta dan kedudukan bahasan buku ini, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini peta dan kedudukan bahasan: SOLID: Single hingga Dependency Inversion dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Mekanisme peta dan kedudukan bahasan buku ini langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, peta dan kedudukan bahasan buku ini meletakkan bekal bagi seluruh rangkaian peta dan kedudukan bahasan: SOLID: Single hingga Dependency Inversion. Ke depan, hasilnya diteruskan ke "Mekanisme peta dan kedudukan bahasan buku ini langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Pemrograman dan Bahasa Pemrograman, pokok ini bertumpu pada pakem fungsi yang perlu kata dan saat dijelaskan sudah terlalu besar dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>B. Mekanisme peta dan kedudukan bahasan buku ini langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: SOLID: Single hingga Dependency Inversion. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai peta — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme peta dalam peta dan kedudukan bahasan: SOLID: Single hingga Dependency Inversion</li>
    <li>Pokok kedudukan bahasan buku ini langkah demi langkah pada subbab ini</li>
    <li>Kerangka: PEP 8 adalah konvensi gaya Python; kerangka kerja terkait: komentar hanya menjelaskan mengapa, bukan apa</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah peta dan kedudukan bahasan buku ini, dibaca persis dalam pakem kelompok Pola Desain dan Kode Bersih: S pada SOLID: satu alasan untuk berubah. Pembaca dikenalkan pada kosakata pokoknya — peta; kedudukan bahasan buku ini — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di peta dan kedudukan bahasan: SOLID: Single hingga Dependency Inversion, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: PEP 8 adalah konvensi gaya Python. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks peta dan kedudukan bahasan buku ini.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada peta dan kedudukan bahasan buku ini, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang peta dan kedudukan bahasan: SOLID: Single hingga Dependency Inversion yang memuat peta: diketahui dan ditanyakan ditulis lebih dulu, pakem angka ajaib diganti konstanta bernama diterapkan pada peta dan kedudukan bahasan buku ini baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada peta diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada peta dan kedudukan bahasan buku ini, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini peta dan kedudukan bahasan: SOLID: Single hingga Dependency Inversion dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pengertian peta dan kedudukan bahasan buku ini dan kedudukannya dalam bab ini") dan subbab berikutnya ("Bukti, data, dan contoh pendukung peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian peta dan kedudukan bahasan buku ini dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, peta dan kedudukan bahasan buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung peta dan kedudukan bahasan buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Pemrograman dan Bahasa Pemrograman, pokok ini bertumpu pada pakem kode baik: mudah dibaca, dipelihara, diperluas dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada peta dan kedudukan bahasan buku ini ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (PEP 8 adalah konvensi gaya Python); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>C. Bukti, data, dan contoh pendukung peta dan kedudukan bahasan buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: SOLID: Single hingga Dependency Inversion. Pada akhir subbab, pembaca sanggup membedakan peta dari kedudukan bahasan buku ini dan memilih pendekatan yang tepat untuk masing-masing di dalam peta dan kedudukan bahasan: SOLID: Single hingga Dependency Inversion.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam peta dan kedudukan bahasan: SOLID: Single hingga Dependency Inversion</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung peta pada subbab ini</li>
    <li>Kerangka: PEP 8 adalah konvensi gaya Python; dimensi hitung terkait: angka ajaib diganti konstanta bernama</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: peta dan kedudukan bahasan buku ini dipahami mengikuti pakem kelompok Pola Desain dan Kode Bersih — S pada SOLID: satu alasan untuk berubah. Pembaca dikenalkan pada kosakata pokoknya — peta; kedudukan bahasan buku ini — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di peta dan kedudukan bahasan: SOLID: Single hingga Dependency Inversion, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada peta dan kedudukan bahasan buku ini bertumpu pada pakem kelompok ini: komentar hanya menjelaskan mengapa, bukan apa. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal peta dan kedudukan bahasan buku ini dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi peta dan kedudukan bahasan: SOLID: Single hingga Dependency Inversion diambil kasus yang memuat peta, lalu peta dan kedudukan bahasan buku ini dikerjakan mengikuti pakem fungsi yang perlu kata dan saat dijelaskan sudah terlalu besar sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data peta dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga peta dan kedudukan bahasan buku ini harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini peta dan kedudukan bahasan: SOLID: Single hingga Dependency Inversion dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Mekanisme peta dan kedudukan bahasan buku ini langkah demi langkah") dan subbab berikutnya ("Penerapan peta dan kedudukan bahasan buku ini pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme peta dan kedudukan bahasan buku ini langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, peta dan kedudukan bahasan buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan peta dan kedudukan bahasan buku ini pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Pemrograman dan Bahasa Pemrograman, subbab ini menempati simpul yang menghubungkan peta dan kedudukan bahasan: SOLID: Single hingga Dependency Inversion dengan pakem kode baik: mudah dibaca, dipelihara, diperluas; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>D. Penerapan peta dan kedudukan bahasan buku ini pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: SOLID: Single hingga Dependency Inversion. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok peta tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan peta dalam peta dan kedudukan bahasan: SOLID: Single hingga Dependency Inversion</li>
    <li>Pokok kedudukan bahasan buku ini pada kasus nyata pada subbab ini</li>
    <li>Kerangka: PEP 8 adalah konvensi gaya Python; kerangka kerja terkait: S pada SOLID: satu alasan untuk berubah</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti peta dan kedudukan bahasan buku ini sebagaimana dirumuskan pakem kelompok Pola Desain dan Kode Bersih: S pada SOLID: satu alasan untuk berubah. Pembaca dikenalkan pada kosakata pokoknya — peta; kedudukan bahasan buku ini — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di peta dan kedudukan bahasan: SOLID: Single hingga Dependency Inversion, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur peta dan kedudukan bahasan buku ini diringkas oleh pakem kelompok berikut: PEP 8 adalah konvensi gaya Python. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi peta dan kedudukan bahasan buku ini pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus peta dari awal sampai akhir: rumusan soal, penerapan pakem fungsi yang perlu kata dan saat dijelaskan sudah terlalu besar pada peta dan kedudukan bahasan buku ini, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data peta yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang peta dan kedudukan bahasan buku ini dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam peta dan kedudukan bahasan: SOLID: Single hingga Dependency Inversion. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung peta dan kedudukan bahasan buku ini") dan subbab berikutnya ("Salah tafsir yang lazim mengenai peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung peta dan kedudukan bahasan buku ini" sebagai bekal masuk; tanpa bekal itu, peta dan kedudukan bahasan buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai peta dan kedudukan bahasan buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Pemrograman dan Bahasa Pemrograman ditopang oleh pakem angka ajaib diganti konstanta bernama; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil peta dan kedudukan bahasan buku ini sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada peta dan kedudukan bahasan buku ini rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam peta dan kedudukan bahasan: SOLID: Single hingga Dependency Inversion. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem PEP 8 adalah konvensi gaya Python, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>E. Salah tafsir yang lazim mengenai peta dan kedudukan bahasan buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: SOLID: Single hingga Dependency Inversion. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok peta tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai peta dalam peta dan kedudukan bahasan: SOLID: Single hingga Dependency Inversion</li>
    <li>Pokok kedudukan bahasan buku ini pada subbab ini</li>
    <li>Kerangka: angka ajaib diganti konstanta bernama; kerangka kerja terkait: kode baik: mudah dibaca, dipelihara, diperluas</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah peta dan kedudukan bahasan buku ini, dibaca persis dalam pakem kelompok Pola Desain dan Kode Bersih: S pada SOLID: satu alasan untuk berubah. Pembaca dikenalkan pada kosakata pokoknya — peta; kedudukan bahasan buku ini — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di peta dan kedudukan bahasan: SOLID: Single hingga Dependency Inversion, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: fungsi yang perlu kata dan saat dijelaskan sudah terlalu besar. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks peta dan kedudukan bahasan buku ini.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada peta dan kedudukan bahasan buku ini, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang peta dan kedudukan bahasan: SOLID: Single hingga Dependency Inversion yang memuat peta: diketahui dan ditanyakan ditulis lebih dulu, pakem angka ajaib diganti konstanta bernama diterapkan pada peta dan kedudukan bahasan buku ini baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada peta diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada peta dan kedudukan bahasan buku ini, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam peta dan kedudukan bahasan: SOLID: Single hingga Dependency Inversion. Ruang subbab sebelumnya ("Penerapan peta dan kedudukan bahasan buku ini pada kasus nyata") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan peta dan kedudukan bahasan buku ini pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, peta dan kedudukan bahasan buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam peta dan kedudukan bahasan buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Pemrograman dan Bahasa Pemrograman, pokok ini bertumpu pada pakem komentar hanya menjelaskan mengapa, bukan apa dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada peta dan kedudukan bahasan buku ini ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (fungsi yang perlu kata dan saat dijelaskan sudah terlalu besar); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>F. Perbandingan dengan pendekatan lain dalam peta dan kedudukan bahasan buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: SOLID: Single hingga Dependency Inversion. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai peta — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam peta dalam peta dan kedudukan bahasan: SOLID: Single hingga Dependency Inversion</li>
    <li>Pokok kedudukan bahasan buku ini pada subbab ini</li>
    <li>Kerangka: kode baik: mudah dibaca, dipelihara, diperluas; kerangka kerja terkait: angka ajaib diganti konstanta bernama</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah peta dan kedudukan bahasan buku ini, dibaca persis dalam pakem kelompok Pola Desain dan Kode Bersih: S pada SOLID: satu alasan untuk berubah. Unsur istilah yang menyusunnya (peta; kedudukan bahasan buku ini) diurai lebih dulu, sebab kekeliruan pada peta dan kedudukan bahasan: SOLID: Single hingga Dependency Inversion umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: komentar hanya menjelaskan mengapa, bukan apa. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks peta dan kedudukan bahasan buku ini.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada peta dan kedudukan bahasan buku ini, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang peta dan kedudukan bahasan: SOLID: Single hingga Dependency Inversion yang memuat peta: diketahui dan ditanyakan ditulis lebih dulu, pakem angka ajaib diganti konstanta bernama diterapkan pada peta dan kedudukan bahasan buku ini baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada peta diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada peta dan kedudukan bahasan buku ini, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam peta dan kedudukan bahasan: SOLID: Single hingga Dependency Inversion. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai peta dan kedudukan bahasan buku ini" sebagai bekal masuk; tanpa bekal itu, peta dan kedudukan bahasan buku ini kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal peta dan kedudukan bahasan: SOLID: Single hingga Dependency Inversion untuk dipakai pada bab berikutnya, "Keterkaitan SOLID (single responsibility, open/closed, Liskov substitution dengan bahasan lain di buku ini". Pada peta cabang Pemrograman dan Bahasa Pemrograman, pokok ini bertumpu pada pakem PEP 8 adalah konvensi gaya Python dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 2: Keterkaitan SOLID (single responsibility, open/closed, Liskov substitution dengan bahasan lain di buku ini</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "SOLID: Single hingga Dependency Inversion" (Bidang Ilmu Komputer, cabang Pemrograman dan Bahasa Pemrograman, kelompok Pola Desain dan Kode Bersih). Isi bab bergerak melalui pengertian SOLID (single responsibility, open/closed, Liskov substitution dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar SOLID (single responsibility, open/closed, Liskov substitution; Bukti, data, dan contoh pendukung SOLID (single responsibility, open/closed, Liskov substitution; Pertanyaan terbuka terkait SOLID (single responsibility, open/closed, Liskov substitution. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan keterkaitan SOLID (single responsibility, open/closed, Liskov substitution dengan bahasan lain di buku ini sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian SOLID (single responsibility, open/closed, Liskov substitution dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan SOLID (single responsibility, open/closed, Liskov substitution secara tepat dalam rangkaian keterkaitan SOLID (single responsibility, open/closed, Liskov substitution dengan bahasan lain di buku ini. Pada akhir subbab, pembaca sanggup membedakan SOLID (single responsibility dari open/closed dan memilih pendekatan yang tepat untuk masing-masing di dalam keterkaitan SOLID (single responsibility, open/closed, Liskov substitution dengan bahasan lain di buku ini.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian SOLID (single responsibility dalam keterkaitan SOLID (single responsibility, open/closed, Liskov substitution dengan bahasan lain di buku ini</li>
    <li>Pokok open/closed pada subbab ini</li>
    <li>Pokok liskov substitution pada subbab ini</li>
    <li>Kerangka: kode baik: mudah dibaca, dipelihara, diperluas; dimensi hitung terkait: angka ajaib diganti konstanta bernama</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah SOLID (single responsibility, open/closed, Liskov substitution, dibaca persis dalam pakem kelompok Pola Desain dan Kode Bersih: S pada SOLID: satu alasan untuk berubah. Istilah penyusunnya — SOLID (single responsibility; open/closed; liskov substitution — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam keterkaitan SOLID (single responsibility, open/closed, Liskov substitution dengan bahasan lain di buku ini. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: fungsi yang perlu kata dan saat dijelaskan sudah terlalu besar. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks SOLID (single responsibility, open/closed, Liskov substitution.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada SOLID (single responsibility, open/closed, Liskov substitution, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang keterkaitan SOLID (single responsibility, open/closed, Liskov substitution dengan bahasan lain di buku ini yang memuat SOLID (single responsibility: diketahui dan ditanyakan ditulis lebih dulu, pakem angka ajaib diganti konstanta bernama diterapkan pada SOLID (single responsibility, open/closed, Liskov substitution baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada SOLID (single responsibility diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada SOLID (single responsibility, open/closed, Liskov substitution, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini keterkaitan SOLID (single responsibility, open/closed, Liskov substitution dengan bahasan lain di buku ini dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar SOLID (single responsibility, open/closed, Liskov substitution") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, SOLID (single responsibility, open/closed, Liskov substitution meletakkan bekal bagi seluruh rangkaian keterkaitan SOLID (single responsibility, open/closed, Liskov substitution dengan bahasan lain di buku ini. Ke depan, hasilnya diteruskan ke "Besaran penentu dan hubungan dasar SOLID (single responsibility, open/closed, Liskov substitution", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Pemrograman dan Bahasa Pemrograman, pokok ini bertumpu pada pakem PEP 8 adalah konvensi gaya Python dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar SOLID (single responsibility, open/closed, Liskov substitution</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan SOLID (single responsibility, open/closed, Liskov substitution secara tepat dalam rangkaian keterkaitan SOLID (single responsibility, open/closed, Liskov substitution dengan bahasan lain di buku ini. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil SOLID (single responsibility dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam keterkaitan SOLID (single responsibility, open/closed, Liskov substitution dengan bahasan lain di buku ini</li>
    <li>Pokok hubungan dasar SOLID (single responsibility pada subbab ini</li>
    <li>Pokok open/closed pada subbab ini</li>
    <li>Kerangka: angka ajaib diganti konstanta bernama; dimensi hitung terkait: PEP 8 adalah konvensi gaya Python</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah SOLID (single responsibility, open/closed, Liskov substitution, dibaca persis dalam pakem kelompok Pola Desain dan Kode Bersih: S pada SOLID: satu alasan untuk berubah. Unsur istilah yang menyusunnya (SOLID (single responsibility; open/closed; liskov substitution) diurai lebih dulu, sebab kekeliruan pada keterkaitan SOLID (single responsibility, open/closed, Liskov substitution dengan bahasan lain di buku ini umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: PEP 8 adalah konvensi gaya Python. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks SOLID (single responsibility, open/closed, Liskov substitution.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada SOLID (single responsibility, open/closed, Liskov substitution, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang keterkaitan SOLID (single responsibility, open/closed, Liskov substitution dengan bahasan lain di buku ini yang memuat SOLID (single responsibility: diketahui dan ditanyakan ditulis lebih dulu, pakem angka ajaib diganti konstanta bernama diterapkan pada SOLID (single responsibility, open/closed, Liskov substitution baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada SOLID (single responsibility diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada SOLID (single responsibility, open/closed, Liskov substitution, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam keterkaitan SOLID (single responsibility, open/closed, Liskov substitution dengan bahasan lain di buku ini. Ruang subbab sebelumnya ("Pengertian SOLID (single responsibility, open/closed, Liskov substitution dan kedudukannya dalam bab ini") dan subbab berikutnya ("Bukti, data, dan contoh pendukung SOLID (single responsibility, open/closed, Liskov substitution") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian SOLID (single responsibility, open/closed, Liskov substitution dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, SOLID (single responsibility, open/closed, Liskov substitution kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung SOLID (single responsibility, open/closed, Liskov substitution", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Pemrograman dan Bahasa Pemrograman, pokok ini bertumpu pada pakem kode baik: mudah dibaca, dipelihara, diperluas dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada SOLID (single responsibility, open/closed, Liskov substitution ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (PEP 8 adalah konvensi gaya Python); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>C. Bukti, data, dan contoh pendukung SOLID (single responsibility, open/closed, Liskov substitution</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan SOLID (single responsibility, open/closed, Liskov substitution secara tepat dalam rangkaian keterkaitan SOLID (single responsibility, open/closed, Liskov substitution dengan bahasan lain di buku ini. Pada akhir subbab, pembaca sanggup membedakan SOLID (single responsibility dari open/closed dan memilih pendekatan yang tepat untuk masing-masing di dalam keterkaitan SOLID (single responsibility, open/closed, Liskov substitution dengan bahasan lain di buku ini.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam keterkaitan SOLID (single responsibility, open/closed, Liskov substitution dengan bahasan lain di buku ini</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung SOLID (single responsibility pada subbab ini</li>
    <li>Kerangka: PEP 8 adalah konvensi gaya Python; dimensi hitung terkait: angka ajaib diganti konstanta bernama</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah SOLID (single responsibility, open/closed, Liskov substitution, dibaca persis dalam pakem kelompok Pola Desain dan Kode Bersih: S pada SOLID: satu alasan untuk berubah. Istilah penyusunnya — SOLID (single responsibility; open/closed; liskov substitution — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam keterkaitan SOLID (single responsibility, open/closed, Liskov substitution dengan bahasan lain di buku ini. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: komentar hanya menjelaskan mengapa, bukan apa. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks SOLID (single responsibility, open/closed, Liskov substitution.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada SOLID (single responsibility, open/closed, Liskov substitution, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang keterkaitan SOLID (single responsibility, open/closed, Liskov substitution dengan bahasan lain di buku ini yang memuat SOLID (single responsibility: diketahui dan ditanyakan ditulis lebih dulu, pakem PEP 8 adalah konvensi gaya Python diterapkan pada SOLID (single responsibility, open/closed, Liskov substitution baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada SOLID (single responsibility diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada SOLID (single responsibility, open/closed, Liskov substitution, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam keterkaitan SOLID (single responsibility, open/closed, Liskov substitution dengan bahasan lain di buku ini. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar SOLID (single responsibility, open/closed, Liskov substitution") dan subbab berikutnya ("Pertanyaan terbuka terkait SOLID (single responsibility, open/closed, Liskov substitution") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar SOLID (single responsibility, open/closed, Liskov substitution" sebagai bekal masuk; tanpa bekal itu, SOLID (single responsibility, open/closed, Liskov substitution kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait SOLID (single responsibility, open/closed, Liskov substitution", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Pemrograman dan Bahasa Pemrograman, pokok ini bertumpu pada pakem angka ajaib diganti konstanta bernama dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>D. Pertanyaan terbuka terkait SOLID (single responsibility, open/closed, Liskov substitution</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan SOLID (single responsibility, open/closed, Liskov substitution secara tepat dalam rangkaian keterkaitan SOLID (single responsibility, open/closed, Liskov substitution dengan bahasan lain di buku ini. Pada akhir subbab, pembaca sanggup membedakan SOLID (single responsibility dari open/closed dan memilih pendekatan yang tepat untuk masing-masing di dalam keterkaitan SOLID (single responsibility, open/closed, Liskov substitution dengan bahasan lain di buku ini.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait SOLID (single responsibility dalam keterkaitan SOLID (single responsibility, open/closed, Liskov substitution dengan bahasan lain di buku ini</li>
    <li>Pokok open/closed pada subbab ini</li>
    <li>Pokok liskov substitution pada subbab ini</li>
    <li>Kerangka: PEP 8 adalah konvensi gaya Python; kerangka kerja terkait: S pada SOLID: satu alasan untuk berubah</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti SOLID (single responsibility, open/closed, Liskov substitution sebagaimana dirumuskan pakem kelompok Pola Desain dan Kode Bersih: S pada SOLID: satu alasan untuk berubah. Unsur istilah yang menyusunnya (SOLID (single responsibility; open/closed; liskov substitution) diurai lebih dulu, sebab kekeliruan pada keterkaitan SOLID (single responsibility, open/closed, Liskov substitution dengan bahasan lain di buku ini umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur SOLID (single responsibility, open/closed, Liskov substitution diringkas oleh pakem kelompok berikut: kode baik: mudah dibaca, dipelihara, diperluas. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi SOLID (single responsibility, open/closed, Liskov substitution pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus SOLID (single responsibility dari awal sampai akhir: rumusan soal, penerapan pakem fungsi yang perlu kata dan saat dijelaskan sudah terlalu besar pada SOLID (single responsibility, open/closed, Liskov substitution, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data SOLID (single responsibility yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang SOLID (single responsibility, open/closed, Liskov substitution dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam keterkaitan SOLID (single responsibility, open/closed, Liskov substitution dengan bahasan lain di buku ini. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung SOLID (single responsibility, open/closed, Liskov substitution") dan subbab berikutnya ("Sejarah singkat pemahaman tentang SOLID (single responsibility, open/closed, Liskov substitution") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung SOLID (single responsibility, open/closed, Liskov substitution" sebagai bekal masuk; tanpa bekal itu, SOLID (single responsibility, open/closed, Liskov substitution kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang SOLID (single responsibility, open/closed, Liskov substitution", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Pemrograman dan Bahasa Pemrograman ditopang oleh pakem angka ajaib diganti konstanta bernama; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil SOLID (single responsibility, open/closed, Liskov substitution sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>E. Sejarah singkat pemahaman tentang SOLID (single responsibility, open/closed, Liskov substitution</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan SOLID (single responsibility, open/closed, Liskov substitution secara tepat dalam rangkaian keterkaitan SOLID (single responsibility, open/closed, Liskov substitution dengan bahasan lain di buku ini. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok SOLID (single responsibility tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang SOLID (single responsibility dalam keterkaitan SOLID (single responsibility, open/closed, Liskov substitution dengan bahasan lain di buku ini</li>
    <li>Pokok open/closed pada subbab ini</li>
    <li>Pokok liskov substitution pada subbab ini</li>
    <li>Kerangka: fungsi yang perlu kata dan saat dijelaskan sudah terlalu besar; dimensi hitung terkait: S pada SOLID: satu alasan untuk berubah</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: SOLID (single responsibility, open/closed, Liskov substitution dipahami mengikuti pakem kelompok Pola Desain dan Kode Bersih — S pada SOLID: satu alasan untuk berubah. Istilah penyusunnya — SOLID (single responsibility; open/closed; liskov substitution — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam keterkaitan SOLID (single responsibility, open/closed, Liskov substitution dengan bahasan lain di buku ini. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada SOLID (single responsibility, open/closed, Liskov substitution bertumpu pada pakem kelompok ini: kode baik: mudah dibaca, dipelihara, diperluas. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal SOLID (single responsibility, open/closed, Liskov substitution dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi keterkaitan SOLID (single responsibility, open/closed, Liskov substitution dengan bahasan lain di buku ini diambil kasus yang memuat SOLID (single responsibility, lalu SOLID (single responsibility, open/closed, Liskov substitution dikerjakan mengikuti pakem PEP 8 adalah konvensi gaya Python sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data SOLID (single responsibility dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga SOLID (single responsibility, open/closed, Liskov substitution harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam keterkaitan SOLID (single responsibility, open/closed, Liskov substitution dengan bahasan lain di buku ini. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait SOLID (single responsibility, open/closed, Liskov substitution") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan SOLID (single responsibility, open/closed, Liskov substitution") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait SOLID (single responsibility, open/closed, Liskov substitution" sebagai bekal masuk; tanpa bekal itu, SOLID (single responsibility, open/closed, Liskov substitution kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan SOLID (single responsibility, open/closed, Liskov substitution", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Pemrograman dan Bahasa Pemrograman, subbab ini menempati simpul yang menghubungkan keterkaitan SOLID (single responsibility, open/closed, Liskov substitution dengan bahasan lain di buku ini dengan pakem fungsi yang perlu kata dan saat dijelaskan sudah terlalu besar; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>F. Teknik pengukuran yang terkait dengan SOLID (single responsibility, open/closed, Liskov substitution</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan SOLID (single responsibility, open/closed, Liskov substitution secara tepat dalam rangkaian keterkaitan SOLID (single responsibility, open/closed, Liskov substitution dengan bahasan lain di buku ini. Pada akhir subbab, pembaca sanggup membedakan SOLID (single responsibility dari open/closed dan memilih pendekatan yang tepat untuk masing-masing di dalam keterkaitan SOLID (single responsibility, open/closed, Liskov substitution dengan bahasan lain di buku ini.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan SOLID (single responsibility dalam keterkaitan SOLID (single responsibility, open/closed, Liskov substitution dengan bahasan lain di buku ini</li>
    <li>Pokok open/closed pada subbab ini</li>
    <li>Pokok liskov substitution pada subbab ini</li>
    <li>Kerangka: komentar hanya menjelaskan mengapa, bukan apa; dimensi hitung terkait: fungsi yang perlu kata dan saat dijelaskan sudah terlalu besar</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti SOLID (single responsibility, open/closed, Liskov substitution sebagaimana dirumuskan pakem kelompok Pola Desain dan Kode Bersih: S pada SOLID: satu alasan untuk berubah. Istilah penyusunnya — SOLID (single responsibility; open/closed; liskov substitution — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam keterkaitan SOLID (single responsibility, open/closed, Liskov substitution dengan bahasan lain di buku ini. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur SOLID (single responsibility, open/closed, Liskov substitution diringkas oleh pakem kelompok berikut: fungsi yang perlu kata dan saat dijelaskan sudah terlalu besar. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi SOLID (single responsibility, open/closed, Liskov substitution pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus SOLID (single responsibility dari awal sampai akhir: rumusan soal, penerapan pakem PEP 8 adalah konvensi gaya Python pada SOLID (single responsibility, open/closed, Liskov substitution, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data SOLID (single responsibility yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang SOLID (single responsibility, open/closed, Liskov substitution dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam keterkaitan SOLID (single responsibility, open/closed, Liskov substitution dengan bahasan lain di buku ini. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang SOLID (single responsibility, open/closed, Liskov substitution") dan subbab berikutnya ("Sintesis sementara mengenai SOLID (single responsibility, open/closed, Liskov substitution") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang SOLID (single responsibility, open/closed, Liskov substitution" sebagai bekal masuk; tanpa bekal itu, SOLID (single responsibility, open/closed, Liskov substitution kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai SOLID (single responsibility, open/closed, Liskov substitution", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Pemrograman dan Bahasa Pemrograman ditopang oleh pakem komentar hanya menjelaskan mengapa, bukan apa; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil SOLID (single responsibility, open/closed, Liskov substitution sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada SOLID (single responsibility, open/closed, Liskov substitution rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam keterkaitan SOLID (single responsibility, open/closed, Liskov substitution dengan bahasan lain di buku ini. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem fungsi yang perlu kata dan saat dijelaskan sudah terlalu besar, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>G. Sintesis sementara mengenai SOLID (single responsibility, open/closed, Liskov substitution</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan SOLID (single responsibility, open/closed, Liskov substitution secara tepat dalam rangkaian keterkaitan SOLID (single responsibility, open/closed, Liskov substitution dengan bahasan lain di buku ini. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok SOLID (single responsibility tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai SOLID (single responsibility dalam keterkaitan SOLID (single responsibility, open/closed, Liskov substitution dengan bahasan lain di buku ini</li>
    <li>Pokok open/closed pada subbab ini</li>
    <li>Pokok liskov substitution pada subbab ini</li>
    <li>Kerangka: angka ajaib diganti konstanta bernama; kerangka kerja terkait: S pada SOLID: satu alasan untuk berubah</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: SOLID (single responsibility, open/closed, Liskov substitution dipahami mengikuti pakem kelompok Pola Desain dan Kode Bersih — S pada SOLID: satu alasan untuk berubah. Istilah penyusunnya — SOLID (single responsibility; open/closed; liskov substitution — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam keterkaitan SOLID (single responsibility, open/closed, Liskov substitution dengan bahasan lain di buku ini. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada SOLID (single responsibility, open/closed, Liskov substitution bertumpu pada pakem kelompok ini: komentar hanya menjelaskan mengapa, bukan apa. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal SOLID (single responsibility, open/closed, Liskov substitution dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi keterkaitan SOLID (single responsibility, open/closed, Liskov substitution dengan bahasan lain di buku ini diambil kasus yang memuat SOLID (single responsibility, lalu SOLID (single responsibility, open/closed, Liskov substitution dikerjakan mengikuti pakem fungsi yang perlu kata dan saat dijelaskan sudah terlalu besar sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data SOLID (single responsibility dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga SOLID (single responsibility, open/closed, Liskov substitution harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini keterkaitan SOLID (single responsibility, open/closed, Liskov substitution dengan bahasan lain di buku ini dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan SOLID (single responsibility, open/closed, Liskov substitution") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan SOLID (single responsibility, open/closed, Liskov substitution" sebagai bekal masuk; tanpa bekal itu, SOLID (single responsibility, open/closed, Liskov substitution kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal keterkaitan SOLID (single responsibility, open/closed, Liskov substitution dengan bahasan lain di buku ini untuk dipakai pada bab berikutnya, "Bukti dan data mengenai SOLID (single responsibility, open/closed, Liskov substitution". Dalam susunan cabang Pemrograman dan Bahasa Pemrograman, subbab ini menempati simpul yang menghubungkan keterkaitan SOLID (single responsibility, open/closed, Liskov substitution dengan bahasan lain di buku ini dengan pakem PEP 8 adalah konvensi gaya Python; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 3: Bukti dan data mengenai SOLID (single responsibility, open/closed, Liskov substitution</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "SOLID: Single hingga Dependency Inversion" (Bidang Ilmu Komputer, cabang Pemrograman dan Bahasa Pemrograman, kelompok Pola Desain dan Kode Bersih). Isi bab bergerak melalui besaran penentu dan hubungan dasar SOLID (single responsibility, open/closed, Liskov substitution; Mekanisme SOLID (single responsibility, open/closed, Liskov substitution langkah demi langkah; Bukti, data, dan contoh pendukung SOLID (single responsibility, open/closed, Liskov substitution; Penerapan SOLID (single responsibility, open/closed, Liskov substitution pada kasus nyata. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan bukti dan data mengenai SOLID (single responsibility, open/closed, Liskov substitution sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar SOLID (single responsibility, open/closed, Liskov substitution</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan SOLID (single responsibility, open/closed, Liskov substitution secara tepat dalam rangkaian bukti dan data mengenai SOLID (single responsibility, open/closed, Liskov substitution. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil SOLID (single responsibility dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam bukti dan data mengenai SOLID (single responsibility, open/closed, Liskov substitution</li>
    <li>Pokok hubungan dasar SOLID (single responsibility pada subbab ini</li>
    <li>Pokok open/closed pada subbab ini</li>
    <li>Kerangka: angka ajaib diganti konstanta bernama; kerangka kerja terkait: S pada SOLID: satu alasan untuk berubah</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: SOLID (single responsibility, open/closed, Liskov substitution dipahami mengikuti pakem kelompok Pola Desain dan Kode Bersih — S pada SOLID: satu alasan untuk berubah. Pembaca dikenalkan pada kosakata pokoknya — SOLID (single responsibility; open/closed; liskov substitution — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di bukti dan data mengenai SOLID (single responsibility, open/closed, Liskov substitution, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada SOLID (single responsibility, open/closed, Liskov substitution bertumpu pada pakem kelompok ini: komentar hanya menjelaskan mengapa, bukan apa. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal SOLID (single responsibility, open/closed, Liskov substitution dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi bukti dan data mengenai SOLID (single responsibility, open/closed, Liskov substitution diambil kasus yang memuat SOLID (single responsibility, lalu SOLID (single responsibility, open/closed, Liskov substitution dikerjakan mengikuti pakem kode baik: mudah dibaca, dipelihara, diperluas sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data SOLID (single responsibility dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga SOLID (single responsibility, open/closed, Liskov substitution harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam bukti dan data mengenai SOLID (single responsibility, open/closed, Liskov substitution. Ruang subbab berikutnya ("Mekanisme SOLID (single responsibility, open/closed, Liskov substitution langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, SOLID (single responsibility, open/closed, Liskov substitution meletakkan bekal bagi seluruh rangkaian bukti dan data mengenai SOLID (single responsibility, open/closed, Liskov substitution. Ke depan, hasilnya diteruskan ke "Mekanisme SOLID (single responsibility, open/closed, Liskov substitution langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Pemrograman dan Bahasa Pemrograman, subbab ini menempati simpul yang menghubungkan bukti dan data mengenai SOLID (single responsibility, open/closed, Liskov substitution dengan pakem angka ajaib diganti konstanta bernama; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada SOLID (single responsibility, open/closed, Liskov substitution, kekeliruan khas pembaca adalah tertukar antara SOLID (single responsibility dan open/closed, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>B. Mekanisme SOLID (single responsibility, open/closed, Liskov substitution langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan SOLID (single responsibility, open/closed, Liskov substitution secara tepat dalam rangkaian bukti dan data mengenai SOLID (single responsibility, open/closed, Liskov substitution. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok SOLID (single responsibility tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme SOLID (single responsibility dalam bukti dan data mengenai SOLID (single responsibility, open/closed, Liskov substitution</li>
    <li>Pokok open/closed pada subbab ini</li>
    <li>Pokok liskov substitution langkah demi langkah pada subbab ini</li>
    <li>Kerangka: kode baik: mudah dibaca, dipelihara, diperluas; kerangka kerja terkait: komentar hanya menjelaskan mengapa, bukan apa</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: SOLID (single responsibility, open/closed, Liskov substitution dipahami mengikuti pakem kelompok Pola Desain dan Kode Bersih — S pada SOLID: satu alasan untuk berubah. Unsur istilah yang menyusunnya (SOLID (single responsibility; open/closed; liskov substitution) diurai lebih dulu, sebab kekeliruan pada bukti dan data mengenai SOLID (single responsibility, open/closed, Liskov substitution umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada SOLID (single responsibility, open/closed, Liskov substitution bertumpu pada pakem kelompok ini: komentar hanya menjelaskan mengapa, bukan apa. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal SOLID (single responsibility, open/closed, Liskov substitution dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi bukti dan data mengenai SOLID (single responsibility, open/closed, Liskov substitution diambil kasus yang memuat SOLID (single responsibility, lalu SOLID (single responsibility, open/closed, Liskov substitution dikerjakan mengikuti pakem PEP 8 adalah konvensi gaya Python sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data SOLID (single responsibility dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga SOLID (single responsibility, open/closed, Liskov substitution harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam bukti dan data mengenai SOLID (single responsibility, open/closed, Liskov substitution. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar SOLID (single responsibility, open/closed, Liskov substitution") dan subbab berikutnya ("Bukti, data, dan contoh pendukung SOLID (single responsibility, open/closed, Liskov substitution") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar SOLID (single responsibility, open/closed, Liskov substitution" sebagai bekal masuk; tanpa bekal itu, SOLID (single responsibility, open/closed, Liskov substitution kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung SOLID (single responsibility, open/closed, Liskov substitution", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Pemrograman dan Bahasa Pemrograman, subbab ini menempati simpul yang menghubungkan bukti dan data mengenai SOLID (single responsibility, open/closed, Liskov substitution dengan pakem angka ajaib diganti konstanta bernama; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada SOLID (single responsibility, open/closed, Liskov substitution, kekeliruan khas pembaca adalah tertukar antara SOLID (single responsibility dan open/closed, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>C. Bukti, data, dan contoh pendukung SOLID (single responsibility, open/closed, Liskov substitution</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan SOLID (single responsibility, open/closed, Liskov substitution secara tepat dalam rangkaian bukti dan data mengenai SOLID (single responsibility, open/closed, Liskov substitution. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok SOLID (single responsibility tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam bukti dan data mengenai SOLID (single responsibility, open/closed, Liskov substitution</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung SOLID (single responsibility pada subbab ini</li>
    <li>Kerangka: PEP 8 adalah konvensi gaya Python; dimensi hitung terkait: komentar hanya menjelaskan mengapa, bukan apa</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah SOLID (single responsibility, open/closed, Liskov substitution, dibaca persis dalam pakem kelompok Pola Desain dan Kode Bersih: S pada SOLID: satu alasan untuk berubah. Istilah penyusunnya — SOLID (single responsibility; open/closed; liskov substitution — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam bukti dan data mengenai SOLID (single responsibility, open/closed, Liskov substitution. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: fungsi yang perlu kata dan saat dijelaskan sudah terlalu besar. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks SOLID (single responsibility, open/closed, Liskov substitution.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada SOLID (single responsibility, open/closed, Liskov substitution, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang bukti dan data mengenai SOLID (single responsibility, open/closed, Liskov substitution yang memuat SOLID (single responsibility: diketahui dan ditanyakan ditulis lebih dulu, pakem komentar hanya menjelaskan mengapa, bukan apa diterapkan pada SOLID (single responsibility, open/closed, Liskov substitution baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada SOLID (single responsibility diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada SOLID (single responsibility, open/closed, Liskov substitution, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam bukti dan data mengenai SOLID (single responsibility, open/closed, Liskov substitution. Ruang subbab sebelumnya ("Mekanisme SOLID (single responsibility, open/closed, Liskov substitution langkah demi langkah") dan subbab berikutnya ("Penerapan SOLID (single responsibility, open/closed, Liskov substitution pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme SOLID (single responsibility, open/closed, Liskov substitution langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, SOLID (single responsibility, open/closed, Liskov substitution kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan SOLID (single responsibility, open/closed, Liskov substitution pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Pemrograman dan Bahasa Pemrograman, pokok ini bertumpu pada pakem angka ajaib diganti konstanta bernama dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>D. Penerapan SOLID (single responsibility, open/closed, Liskov substitution pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan SOLID (single responsibility, open/closed, Liskov substitution secara tepat dalam rangkaian bukti dan data mengenai SOLID (single responsibility, open/closed, Liskov substitution. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil SOLID (single responsibility dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan SOLID (single responsibility dalam bukti dan data mengenai SOLID (single responsibility, open/closed, Liskov substitution</li>
    <li>Pokok open/closed pada subbab ini</li>
    <li>Pokok liskov substitution pada kasus nyata pada subbab ini</li>
    <li>Kerangka: komentar hanya menjelaskan mengapa, bukan apa; dimensi hitung terkait: angka ajaib diganti konstanta bernama</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah SOLID (single responsibility, open/closed, Liskov substitution, dibaca persis dalam pakem kelompok Pola Desain dan Kode Bersih: S pada SOLID: satu alasan untuk berubah. Istilah penyusunnya — SOLID (single responsibility; open/closed; liskov substitution — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam bukti dan data mengenai SOLID (single responsibility, open/closed, Liskov substitution. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: fungsi yang perlu kata dan saat dijelaskan sudah terlalu besar. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks SOLID (single responsibility, open/closed, Liskov substitution.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada SOLID (single responsibility, open/closed, Liskov substitution, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang bukti dan data mengenai SOLID (single responsibility, open/closed, Liskov substitution yang memuat SOLID (single responsibility: diketahui dan ditanyakan ditulis lebih dulu, pakem PEP 8 adalah konvensi gaya Python diterapkan pada SOLID (single responsibility, open/closed, Liskov substitution baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada SOLID (single responsibility diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada SOLID (single responsibility, open/closed, Liskov substitution, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini bukti dan data mengenai SOLID (single responsibility, open/closed, Liskov substitution dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung SOLID (single responsibility, open/closed, Liskov substitution") dan subbab berikutnya ("Salah tafsir yang lazim mengenai SOLID (single responsibility, open/closed, Liskov substitution") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung SOLID (single responsibility, open/closed, Liskov substitution" sebagai bekal masuk; tanpa bekal itu, SOLID (single responsibility, open/closed, Liskov substitution kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai SOLID (single responsibility, open/closed, Liskov substitution", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Pemrograman dan Bahasa Pemrograman, pokok ini bertumpu pada pakem komentar hanya menjelaskan mengapa, bukan apa dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada SOLID (single responsibility, open/closed, Liskov substitution ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (fungsi yang perlu kata dan saat dijelaskan sudah terlalu besar); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>E. Salah tafsir yang lazim mengenai SOLID (single responsibility, open/closed, Liskov substitution</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan SOLID (single responsibility, open/closed, Liskov substitution secara tepat dalam rangkaian bukti dan data mengenai SOLID (single responsibility, open/closed, Liskov substitution. Pada akhir subbab, pembaca sanggup membedakan SOLID (single responsibility dari open/closed dan memilih pendekatan yang tepat untuk masing-masing di dalam bukti dan data mengenai SOLID (single responsibility, open/closed, Liskov substitution.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai SOLID (single responsibility dalam bukti dan data mengenai SOLID (single responsibility, open/closed, Liskov substitution</li>
    <li>Pokok open/closed pada subbab ini</li>
    <li>Pokok liskov substitution pada subbab ini</li>
    <li>Kerangka: fungsi yang perlu kata dan saat dijelaskan sudah terlalu besar; dimensi hitung terkait: kode baik: mudah dibaca, dipelihara, diperluas</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah SOLID (single responsibility, open/closed, Liskov substitution, dibaca persis dalam pakem kelompok Pola Desain dan Kode Bersih: S pada SOLID: satu alasan untuk berubah. Pembaca dikenalkan pada kosakata pokoknya — SOLID (single responsibility; open/closed; liskov substitution — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di bukti dan data mengenai SOLID (single responsibility, open/closed, Liskov substitution, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: PEP 8 adalah konvensi gaya Python. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks SOLID (single responsibility, open/closed, Liskov substitution.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada SOLID (single responsibility, open/closed, Liskov substitution, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang bukti dan data mengenai SOLID (single responsibility, open/closed, Liskov substitution yang memuat SOLID (single responsibility: diketahui dan ditanyakan ditulis lebih dulu, pakem fungsi yang perlu kata dan saat dijelaskan sudah terlalu besar diterapkan pada SOLID (single responsibility, open/closed, Liskov substitution baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada SOLID (single responsibility diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada SOLID (single responsibility, open/closed, Liskov substitution, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam bukti dan data mengenai SOLID (single responsibility, open/closed, Liskov substitution. Ruang subbab sebelumnya ("Penerapan SOLID (single responsibility, open/closed, Liskov substitution pada kasus nyata") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan SOLID (single responsibility, open/closed, Liskov substitution") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan SOLID (single responsibility, open/closed, Liskov substitution pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, SOLID (single responsibility, open/closed, Liskov substitution kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan SOLID (single responsibility, open/closed, Liskov substitution", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Pemrograman dan Bahasa Pemrograman, pokok ini bertumpu pada pakem kode baik: mudah dibaca, dipelihara, diperluas dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada SOLID (single responsibility, open/closed, Liskov substitution ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (PEP 8 adalah konvensi gaya Python); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>F. Teknik pengukuran yang terkait dengan SOLID (single responsibility, open/closed, Liskov substitution</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan SOLID (single responsibility, open/closed, Liskov substitution secara tepat dalam rangkaian bukti dan data mengenai SOLID (single responsibility, open/closed, Liskov substitution. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai SOLID (single responsibility — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan SOLID (single responsibility dalam bukti dan data mengenai SOLID (single responsibility, open/closed, Liskov substitution</li>
    <li>Pokok open/closed pada subbab ini</li>
    <li>Pokok liskov substitution pada subbab ini</li>
    <li>Kerangka: fungsi yang perlu kata dan saat dijelaskan sudah terlalu besar; kerangka kerja terkait: S pada SOLID: satu alasan untuk berubah</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah SOLID (single responsibility, open/closed, Liskov substitution, dibaca persis dalam pakem kelompok Pola Desain dan Kode Bersih: S pada SOLID: satu alasan untuk berubah. Unsur istilah yang menyusunnya (SOLID (single responsibility; open/closed; liskov substitution) diurai lebih dulu, sebab kekeliruan pada bukti dan data mengenai SOLID (single responsibility, open/closed, Liskov substitution umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: kode baik: mudah dibaca, dipelihara, diperluas. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks SOLID (single responsibility, open/closed, Liskov substitution.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada SOLID (single responsibility, open/closed, Liskov substitution, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang bukti dan data mengenai SOLID (single responsibility, open/closed, Liskov substitution yang memuat SOLID (single responsibility: diketahui dan ditanyakan ditulis lebih dulu, pakem komentar hanya menjelaskan mengapa, bukan apa diterapkan pada SOLID (single responsibility, open/closed, Liskov substitution baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada SOLID (single responsibility diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada SOLID (single responsibility, open/closed, Liskov substitution, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam bukti dan data mengenai SOLID (single responsibility, open/closed, Liskov substitution. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai SOLID (single responsibility, open/closed, Liskov substitution") dan subbab berikutnya ("Sintesis sementara mengenai SOLID (single responsibility, open/closed, Liskov substitution") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai SOLID (single responsibility, open/closed, Liskov substitution" sebagai bekal masuk; tanpa bekal itu, SOLID (single responsibility, open/closed, Liskov substitution kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai SOLID (single responsibility, open/closed, Liskov substitution", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Pemrograman dan Bahasa Pemrograman, pokok ini bertumpu pada pakem PEP 8 adalah konvensi gaya Python dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada SOLID (single responsibility, open/closed, Liskov substitution ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (kode baik: mudah dibaca, dipelihara, diperluas); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>G. Sintesis sementara mengenai SOLID (single responsibility, open/closed, Liskov substitution</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan SOLID (single responsibility, open/closed, Liskov substitution secara tepat dalam rangkaian bukti dan data mengenai SOLID (single responsibility, open/closed, Liskov substitution. Pada akhir subbab, pembaca sanggup membedakan SOLID (single responsibility dari open/closed dan memilih pendekatan yang tepat untuk masing-masing di dalam bukti dan data mengenai SOLID (single responsibility, open/closed, Liskov substitution.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai SOLID (single responsibility dalam bukti dan data mengenai SOLID (single responsibility, open/closed, Liskov substitution</li>
    <li>Pokok open/closed pada subbab ini</li>
    <li>Pokok liskov substitution pada subbab ini</li>
    <li>Kerangka: fungsi yang perlu kata dan saat dijelaskan sudah terlalu besar; dimensi hitung terkait: S pada SOLID: satu alasan untuk berubah</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti SOLID (single responsibility, open/closed, Liskov substitution sebagaimana dirumuskan pakem kelompok Pola Desain dan Kode Bersih: S pada SOLID: satu alasan untuk berubah. Unsur istilah yang menyusunnya (SOLID (single responsibility; open/closed; liskov substitution) diurai lebih dulu, sebab kekeliruan pada bukti dan data mengenai SOLID (single responsibility, open/closed, Liskov substitution umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur SOLID (single responsibility, open/closed, Liskov substitution diringkas oleh pakem kelompok berikut: komentar hanya menjelaskan mengapa, bukan apa. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi SOLID (single responsibility, open/closed, Liskov substitution pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus SOLID (single responsibility dari awal sampai akhir: rumusan soal, penerapan pakem fungsi yang perlu kata dan saat dijelaskan sudah terlalu besar pada SOLID (single responsibility, open/closed, Liskov substitution, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data SOLID (single responsibility yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang SOLID (single responsibility, open/closed, Liskov substitution dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini bukti dan data mengenai SOLID (single responsibility, open/closed, Liskov substitution dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan SOLID (single responsibility, open/closed, Liskov substitution") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan SOLID (single responsibility, open/closed, Liskov substitution" sebagai bekal masuk; tanpa bekal itu, SOLID (single responsibility, open/closed, Liskov substitution kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal bukti dan data mengenai SOLID (single responsibility, open/closed, Liskov substitution untuk dipakai pada bab berikutnya, "Batas keabsahan uraian tentang aplikasi (maintainable code, refactoring)". Kedudukan subbab ini pada cabang Pemrograman dan Bahasa Pemrograman ditopang oleh pakem kode baik: mudah dibaca, dipelihara, diperluas; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil SOLID (single responsibility, open/closed, Liskov substitution sebagai bahan mentahnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 4: Batas keabsahan uraian tentang aplikasi (maintainable code, refactoring)</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "SOLID: Single hingga Dependency Inversion" (Bidang Ilmu Komputer, cabang Pemrograman dan Bahasa Pemrograman, kelompok Pola Desain dan Kode Bersih). Isi bab bergerak melalui besaran penentu dan hubungan dasar aplikasi (maintainable code, refactoring); Penerapan aplikasi (maintainable code, refactoring) pada kasus nyata; Pertanyaan terbuka terkait aplikasi (maintainable code, refactoring); Sejarah singkat pemahaman tentang aplikasi (maintainable code, refactoring). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan batas keabsahan uraian tentang aplikasi (maintainable code, refactoring) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar aplikasi (maintainable code, refactoring)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (maintainable code, refactoring) secara tepat dalam rangkaian batas keabsahan uraian tentang aplikasi (maintainable code, refactoring). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai aplikasi (maintainable code — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam batas keabsahan uraian tentang aplikasi (maintainable code, refactoring)</li>
    <li>Pokok hubungan dasar aplikasi (maintainable code pada subbab ini</li>
    <li>Pokok refactoring) pada subbab ini</li>
    <li>Kerangka: komentar hanya menjelaskan mengapa, bukan apa; kerangka kerja terkait: angka ajaib diganti konstanta bernama</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi (maintainable code, refactoring) dipahami mengikuti pakem kelompok Pola Desain dan Kode Bersih — komentar hanya menjelaskan mengapa, bukan apa. Istilah penyusunnya — aplikasi (maintainable code; refactoring) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam batas keabsahan uraian tentang aplikasi (maintainable code, refactoring). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi (maintainable code, refactoring) bertumpu pada pakem kelompok ini: kode baik: mudah dibaca, dipelihara, diperluas. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi (maintainable code, refactoring) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi batas keabsahan uraian tentang aplikasi (maintainable code, refactoring) diambil kasus yang memuat aplikasi (maintainable code, lalu aplikasi (maintainable code, refactoring) dikerjakan mengikuti pakem S pada SOLID: satu alasan untuk berubah sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi (maintainable code dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi (maintainable code, refactoring) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam batas keabsahan uraian tentang aplikasi (maintainable code, refactoring). Ruang subbab berikutnya ("Penerapan aplikasi (maintainable code, refactoring) pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, aplikasi (maintainable code, refactoring) meletakkan bekal bagi seluruh rangkaian batas keabsahan uraian tentang aplikasi (maintainable code, refactoring). Ke depan, hasilnya diteruskan ke "Penerapan aplikasi (maintainable code, refactoring) pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Pemrograman dan Bahasa Pemrograman, subbab ini menempati simpul yang menghubungkan batas keabsahan uraian tentang aplikasi (maintainable code, refactoring) dengan pakem angka ajaib diganti konstanta bernama; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada aplikasi (maintainable code, refactoring), kekeliruan khas pembaca adalah tertukar antara aplikasi (maintainable code dan refactoring), serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>B. Penerapan aplikasi (maintainable code, refactoring) pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (maintainable code, refactoring) secara tepat dalam rangkaian batas keabsahan uraian tentang aplikasi (maintainable code, refactoring). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok aplikasi (maintainable code tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan aplikasi (maintainable code dalam batas keabsahan uraian tentang aplikasi (maintainable code, refactoring)</li>
    <li>Pokok refactoring) pada kasus nyata pada subbab ini</li>
    <li>Kerangka: fungsi yang perlu kata dan saat dijelaskan sudah terlalu besar; kerangka kerja terkait: angka ajaib diganti konstanta bernama</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aplikasi (maintainable code, refactoring) sebagaimana dirumuskan pakem kelompok Pola Desain dan Kode Bersih: S pada SOLID: satu alasan untuk berubah. Pembaca dikenalkan pada kosakata pokoknya — aplikasi (maintainable code; refactoring) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di batas keabsahan uraian tentang aplikasi (maintainable code, refactoring), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aplikasi (maintainable code, refactoring) diringkas oleh pakem kelompok berikut: kode baik: mudah dibaca, dipelihara, diperluas. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aplikasi (maintainable code, refactoring) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aplikasi (maintainable code dari awal sampai akhir: rumusan soal, penerapan pakem komentar hanya menjelaskan mengapa, bukan apa pada aplikasi (maintainable code, refactoring), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aplikasi (maintainable code yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aplikasi (maintainable code, refactoring) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam batas keabsahan uraian tentang aplikasi (maintainable code, refactoring). Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar aplikasi (maintainable code, refactoring)") dan subbab berikutnya ("Pertanyaan terbuka terkait aplikasi (maintainable code, refactoring)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar aplikasi (maintainable code, refactoring)" sebagai bekal masuk; tanpa bekal itu, aplikasi (maintainable code, refactoring) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait aplikasi (maintainable code, refactoring)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Pemrograman dan Bahasa Pemrograman ditopang oleh pakem fungsi yang perlu kata dan saat dijelaskan sudah terlalu besar; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aplikasi (maintainable code, refactoring) sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada aplikasi (maintainable code, refactoring) rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam batas keabsahan uraian tentang aplikasi (maintainable code, refactoring). Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem kode baik: mudah dibaca, dipelihara, diperluas, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>C. Pertanyaan terbuka terkait aplikasi (maintainable code, refactoring)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (maintainable code, refactoring) secara tepat dalam rangkaian batas keabsahan uraian tentang aplikasi (maintainable code, refactoring). Pada akhir subbab, pembaca sanggup membedakan aplikasi (maintainable code dari refactoring) dan memilih pendekatan yang tepat untuk masing-masing di dalam batas keabsahan uraian tentang aplikasi (maintainable code, refactoring).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait aplikasi (maintainable code dalam batas keabsahan uraian tentang aplikasi (maintainable code, refactoring)</li>
    <li>Pokok refactoring) pada subbab ini</li>
    <li>Kerangka: angka ajaib diganti konstanta bernama; kerangka kerja terkait: PEP 8 adalah konvensi gaya Python</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi (maintainable code, refactoring), dibaca persis dalam pakem kelompok Pola Desain dan Kode Bersih: S pada SOLID: satu alasan untuk berubah. Pembaca dikenalkan pada kosakata pokoknya — aplikasi (maintainable code; refactoring) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di batas keabsahan uraian tentang aplikasi (maintainable code, refactoring), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: kode baik: mudah dibaca, dipelihara, diperluas. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi (maintainable code, refactoring).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi (maintainable code, refactoring), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang batas keabsahan uraian tentang aplikasi (maintainable code, refactoring) yang memuat aplikasi (maintainable code: diketahui dan ditanyakan ditulis lebih dulu, pakem angka ajaib diganti konstanta bernama diterapkan pada aplikasi (maintainable code, refactoring) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi (maintainable code diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi (maintainable code, refactoring), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam batas keabsahan uraian tentang aplikasi (maintainable code, refactoring). Ruang subbab sebelumnya ("Penerapan aplikasi (maintainable code, refactoring) pada kasus nyata") dan subbab berikutnya ("Sejarah singkat pemahaman tentang aplikasi (maintainable code, refactoring)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan aplikasi (maintainable code, refactoring) pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, aplikasi (maintainable code, refactoring) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang aplikasi (maintainable code, refactoring)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Pemrograman dan Bahasa Pemrograman, pokok ini bertumpu pada pakem komentar hanya menjelaskan mengapa, bukan apa dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>D. Sejarah singkat pemahaman tentang aplikasi (maintainable code, refactoring)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (maintainable code, refactoring) secara tepat dalam rangkaian batas keabsahan uraian tentang aplikasi (maintainable code, refactoring). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai aplikasi (maintainable code — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang aplikasi (maintainable code dalam batas keabsahan uraian tentang aplikasi (maintainable code, refactoring)</li>
    <li>Pokok refactoring) pada subbab ini</li>
    <li>Kerangka: S pada SOLID: satu alasan untuk berubah; dimensi hitung terkait: PEP 8 adalah konvensi gaya Python</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi (maintainable code, refactoring) dipahami mengikuti pakem kelompok Pola Desain dan Kode Bersih — PEP 8 adalah konvensi gaya Python. Unsur istilah yang menyusunnya (aplikasi (maintainable code; refactoring)) diurai lebih dulu, sebab kekeliruan pada batas keabsahan uraian tentang aplikasi (maintainable code, refactoring) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi (maintainable code, refactoring) bertumpu pada pakem kelompok ini: fungsi yang perlu kata dan saat dijelaskan sudah terlalu besar. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi (maintainable code, refactoring) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi batas keabsahan uraian tentang aplikasi (maintainable code, refactoring) diambil kasus yang memuat aplikasi (maintainable code, lalu aplikasi (maintainable code, refactoring) dikerjakan mengikuti pakem kode baik: mudah dibaca, dipelihara, diperluas sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi (maintainable code dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi (maintainable code, refactoring) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini batas keabsahan uraian tentang aplikasi (maintainable code, refactoring) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait aplikasi (maintainable code, refactoring)") dan subbab berikutnya ("Sintesis sementara mengenai aplikasi (maintainable code, refactoring)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait aplikasi (maintainable code, refactoring)" sebagai bekal masuk; tanpa bekal itu, aplikasi (maintainable code, refactoring) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai aplikasi (maintainable code, refactoring)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Pemrograman dan Bahasa Pemrograman, subbab ini menempati simpul yang menghubungkan batas keabsahan uraian tentang aplikasi (maintainable code, refactoring) dengan pakem komentar hanya menjelaskan mengapa, bukan apa; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>E. Sintesis sementara mengenai aplikasi (maintainable code, refactoring)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (maintainable code, refactoring) secara tepat dalam rangkaian batas keabsahan uraian tentang aplikasi (maintainable code, refactoring). Pada akhir subbab, pembaca sanggup membedakan aplikasi (maintainable code dari refactoring) dan memilih pendekatan yang tepat untuk masing-masing di dalam batas keabsahan uraian tentang aplikasi (maintainable code, refactoring).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai aplikasi (maintainable code dalam batas keabsahan uraian tentang aplikasi (maintainable code, refactoring)</li>
    <li>Pokok refactoring) pada subbab ini</li>
    <li>Kerangka: kode baik: mudah dibaca, dipelihara, diperluas; dimensi hitung terkait: komentar hanya menjelaskan mengapa, bukan apa</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aplikasi (maintainable code, refactoring) sebagaimana dirumuskan pakem kelompok Pola Desain dan Kode Bersih: komentar hanya menjelaskan mengapa, bukan apa. Unsur istilah yang menyusunnya (aplikasi (maintainable code; refactoring)) diurai lebih dulu, sebab kekeliruan pada batas keabsahan uraian tentang aplikasi (maintainable code, refactoring) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aplikasi (maintainable code, refactoring) diringkas oleh pakem kelompok berikut: fungsi yang perlu kata dan saat dijelaskan sudah terlalu besar. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aplikasi (maintainable code, refactoring) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aplikasi (maintainable code dari awal sampai akhir: rumusan soal, penerapan pakem kode baik: mudah dibaca, dipelihara, diperluas pada aplikasi (maintainable code, refactoring), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aplikasi (maintainable code yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aplikasi (maintainable code, refactoring) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam batas keabsahan uraian tentang aplikasi (maintainable code, refactoring). Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang aplikasi (maintainable code, refactoring)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang aplikasi (maintainable code, refactoring)" sebagai bekal masuk; tanpa bekal itu, aplikasi (maintainable code, refactoring) kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal batas keabsahan uraian tentang aplikasi (maintainable code, refactoring) untuk dipakai pada bab berikutnya, "Studi kasus: aplikasi (maintainable code, refactoring) pada sistem nyata". Kedudukan subbab ini pada cabang Pemrograman dan Bahasa Pemrograman ditopang oleh pakem S pada SOLID: satu alasan untuk berubah; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aplikasi (maintainable code, refactoring) sebagai bahan mentahnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 5: Studi kasus: aplikasi (maintainable code, refactoring) pada sistem nyata</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "SOLID: Single hingga Dependency Inversion" (Bidang Ilmu Komputer, cabang Pemrograman dan Bahasa Pemrograman, kelompok Pola Desain dan Kode Bersih). Isi bab bergerak melalui besaran penentu dan hubungan dasar aplikasi (maintainable code, refactoring); Mekanisme aplikasi (maintainable code, refactoring) langkah demi langkah; Batas keabsahan dan kegagalan model aplikasi (maintainable code, refactoring); Pertanyaan terbuka terkait aplikasi (maintainable code, refactoring). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan studi kasus: aplikasi (maintainable code, refactoring) pada sistem nyata sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar aplikasi (maintainable code, refactoring)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (maintainable code, refactoring) secara tepat dalam rangkaian studi kasus: aplikasi (maintainable code, refactoring) pada sistem nyata. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai aplikasi (maintainable code — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam studi kasus: aplikasi (maintainable code, refactoring) pada sistem nyata</li>
    <li>Pokok hubungan dasar aplikasi (maintainable code pada subbab ini</li>
    <li>Pokok refactoring) pada subbab ini</li>
    <li>Kerangka: PEP 8 adalah konvensi gaya Python; dimensi hitung terkait: fungsi yang perlu kata dan saat dijelaskan sudah terlalu besar</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi (maintainable code, refactoring), dibaca persis dalam pakem kelompok Pola Desain dan Kode Bersih: angka ajaib diganti konstanta bernama. Pembaca dikenalkan pada kosakata pokoknya — aplikasi (maintainable code; refactoring) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di studi kasus: aplikasi (maintainable code, refactoring) pada sistem nyata, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: komentar hanya menjelaskan mengapa, bukan apa. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi (maintainable code, refactoring).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi (maintainable code, refactoring), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang studi kasus: aplikasi (maintainable code, refactoring) pada sistem nyata yang memuat aplikasi (maintainable code: diketahui dan ditanyakan ditulis lebih dulu, pakem kode baik: mudah dibaca, dipelihara, diperluas diterapkan pada aplikasi (maintainable code, refactoring) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi (maintainable code diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi (maintainable code, refactoring), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam studi kasus: aplikasi (maintainable code, refactoring) pada sistem nyata. Ruang subbab berikutnya ("Mekanisme aplikasi (maintainable code, refactoring) langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, aplikasi (maintainable code, refactoring) meletakkan bekal bagi seluruh rangkaian studi kasus: aplikasi (maintainable code, refactoring) pada sistem nyata. Ke depan, hasilnya diteruskan ke "Mekanisme aplikasi (maintainable code, refactoring) langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Pemrograman dan Bahasa Pemrograman, pokok ini bertumpu pada pakem S pada SOLID: satu alasan untuk berubah dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada aplikasi (maintainable code, refactoring) ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (komentar hanya menjelaskan mengapa, bukan apa); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>B. Mekanisme aplikasi (maintainable code, refactoring) langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (maintainable code, refactoring) secara tepat dalam rangkaian studi kasus: aplikasi (maintainable code, refactoring) pada sistem nyata. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok aplikasi (maintainable code tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme aplikasi (maintainable code dalam studi kasus: aplikasi (maintainable code, refactoring) pada sistem nyata</li>
    <li>Pokok refactoring) langkah demi langkah pada subbab ini</li>
    <li>Kerangka: PEP 8 adalah konvensi gaya Python; kerangka kerja terkait: angka ajaib diganti konstanta bernama</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aplikasi (maintainable code, refactoring) sebagaimana dirumuskan pakem kelompok Pola Desain dan Kode Bersih: angka ajaib diganti konstanta bernama. Unsur istilah yang menyusunnya (aplikasi (maintainable code; refactoring)) diurai lebih dulu, sebab kekeliruan pada studi kasus: aplikasi (maintainable code, refactoring) pada sistem nyata umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aplikasi (maintainable code, refactoring) diringkas oleh pakem kelompok berikut: kode baik: mudah dibaca, dipelihara, diperluas. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aplikasi (maintainable code, refactoring) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aplikasi (maintainable code dari awal sampai akhir: rumusan soal, penerapan pakem PEP 8 adalah konvensi gaya Python pada aplikasi (maintainable code, refactoring), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aplikasi (maintainable code yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aplikasi (maintainable code, refactoring) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam studi kasus: aplikasi (maintainable code, refactoring) pada sistem nyata. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar aplikasi (maintainable code, refactoring)") dan subbab berikutnya ("Batas keabsahan dan kegagalan model aplikasi (maintainable code, refactoring)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar aplikasi (maintainable code, refactoring)" sebagai bekal masuk; tanpa bekal itu, aplikasi (maintainable code, refactoring) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model aplikasi (maintainable code, refactoring)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Pemrograman dan Bahasa Pemrograman ditopang oleh pakem fungsi yang perlu kata dan saat dijelaskan sudah terlalu besar; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aplikasi (maintainable code, refactoring) sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada aplikasi (maintainable code, refactoring) rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam studi kasus: aplikasi (maintainable code, refactoring) pada sistem nyata. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem kode baik: mudah dibaca, dipelihara, diperluas, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>C. Batas keabsahan dan kegagalan model aplikasi (maintainable code, refactoring)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (maintainable code, refactoring) secara tepat dalam rangkaian studi kasus: aplikasi (maintainable code, refactoring) pada sistem nyata. Pada akhir subbab, pembaca sanggup membedakan aplikasi (maintainable code dari refactoring) dan memilih pendekatan yang tepat untuk masing-masing di dalam studi kasus: aplikasi (maintainable code, refactoring) pada sistem nyata.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam studi kasus: aplikasi (maintainable code, refactoring) pada sistem nyata</li>
    <li>Pokok kegagalan model aplikasi (maintainable code pada subbab ini</li>
    <li>Pokok refactoring) pada subbab ini</li>
    <li>Kerangka: komentar hanya menjelaskan mengapa, bukan apa; kerangka kerja terkait: kode baik: mudah dibaca, dipelihara, diperluas</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aplikasi (maintainable code, refactoring) sebagaimana dirumuskan pakem kelompok Pola Desain dan Kode Bersih: kode baik: mudah dibaca, dipelihara, diperluas. Istilah penyusunnya — aplikasi (maintainable code; refactoring) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam studi kasus: aplikasi (maintainable code, refactoring) pada sistem nyata. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aplikasi (maintainable code, refactoring) diringkas oleh pakem kelompok berikut: komentar hanya menjelaskan mengapa, bukan apa. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aplikasi (maintainable code, refactoring) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aplikasi (maintainable code dari awal sampai akhir: rumusan soal, penerapan pakem fungsi yang perlu kata dan saat dijelaskan sudah terlalu besar pada aplikasi (maintainable code, refactoring), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aplikasi (maintainable code yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aplikasi (maintainable code, refactoring) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini studi kasus: aplikasi (maintainable code, refactoring) pada sistem nyata dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Mekanisme aplikasi (maintainable code, refactoring) langkah demi langkah") dan subbab berikutnya ("Pertanyaan terbuka terkait aplikasi (maintainable code, refactoring)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme aplikasi (maintainable code, refactoring) langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, aplikasi (maintainable code, refactoring) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait aplikasi (maintainable code, refactoring)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Pemrograman dan Bahasa Pemrograman ditopang oleh pakem PEP 8 adalah konvensi gaya Python; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aplikasi (maintainable code, refactoring) sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>D. Pertanyaan terbuka terkait aplikasi (maintainable code, refactoring)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (maintainable code, refactoring) secara tepat dalam rangkaian studi kasus: aplikasi (maintainable code, refactoring) pada sistem nyata. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok aplikasi (maintainable code tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait aplikasi (maintainable code dalam studi kasus: aplikasi (maintainable code, refactoring) pada sistem nyata</li>
    <li>Pokok refactoring) pada subbab ini</li>
    <li>Kerangka: S pada SOLID: satu alasan untuk berubah; dimensi hitung terkait: kode baik: mudah dibaca, dipelihara, diperluas</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aplikasi (maintainable code, refactoring) sebagaimana dirumuskan pakem kelompok Pola Desain dan Kode Bersih: fungsi yang perlu kata dan saat dijelaskan sudah terlalu besar. Unsur istilah yang menyusunnya (aplikasi (maintainable code; refactoring)) diurai lebih dulu, sebab kekeliruan pada studi kasus: aplikasi (maintainable code, refactoring) pada sistem nyata umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aplikasi (maintainable code, refactoring) diringkas oleh pakem kelompok berikut: S pada SOLID: satu alasan untuk berubah. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aplikasi (maintainable code, refactoring) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aplikasi (maintainable code dari awal sampai akhir: rumusan soal, penerapan pakem komentar hanya menjelaskan mengapa, bukan apa pada aplikasi (maintainable code, refactoring), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aplikasi (maintainable code yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aplikasi (maintainable code, refactoring) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam studi kasus: aplikasi (maintainable code, refactoring) pada sistem nyata. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model aplikasi (maintainable code, refactoring)") dan subbab berikutnya ("Sejarah singkat pemahaman tentang aplikasi (maintainable code, refactoring)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model aplikasi (maintainable code, refactoring)" sebagai bekal masuk; tanpa bekal itu, aplikasi (maintainable code, refactoring) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang aplikasi (maintainable code, refactoring)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Pemrograman dan Bahasa Pemrograman ditopang oleh pakem angka ajaib diganti konstanta bernama; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aplikasi (maintainable code, refactoring) sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>E. Sejarah singkat pemahaman tentang aplikasi (maintainable code, refactoring)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (maintainable code, refactoring) secara tepat dalam rangkaian studi kasus: aplikasi (maintainable code, refactoring) pada sistem nyata. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil aplikasi (maintainable code dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang aplikasi (maintainable code dalam studi kasus: aplikasi (maintainable code, refactoring) pada sistem nyata</li>
    <li>Pokok refactoring) pada subbab ini</li>
    <li>Kerangka: angka ajaib diganti konstanta bernama; kerangka kerja terkait: PEP 8 adalah konvensi gaya Python</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi (maintainable code, refactoring) dipahami mengikuti pakem kelompok Pola Desain dan Kode Bersih — S pada SOLID: satu alasan untuk berubah. Istilah penyusunnya — aplikasi (maintainable code; refactoring) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam studi kasus: aplikasi (maintainable code, refactoring) pada sistem nyata. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi (maintainable code, refactoring) bertumpu pada pakem kelompok ini: angka ajaib diganti konstanta bernama. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi (maintainable code, refactoring) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi studi kasus: aplikasi (maintainable code, refactoring) pada sistem nyata diambil kasus yang memuat aplikasi (maintainable code, lalu aplikasi (maintainable code, refactoring) dikerjakan mengikuti pakem komentar hanya menjelaskan mengapa, bukan apa sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi (maintainable code dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi (maintainable code, refactoring) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini studi kasus: aplikasi (maintainable code, refactoring) pada sistem nyata dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait aplikasi (maintainable code, refactoring)") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan aplikasi (maintainable code, refactoring)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait aplikasi (maintainable code, refactoring)" sebagai bekal masuk; tanpa bekal itu, aplikasi (maintainable code, refactoring) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan aplikasi (maintainable code, refactoring)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Pemrograman dan Bahasa Pemrograman, subbab ini menempati simpul yang menghubungkan studi kasus: aplikasi (maintainable code, refactoring) pada sistem nyata dengan pakem kode baik: mudah dibaca, dipelihara, diperluas; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>F. Teknik pengukuran yang terkait dengan aplikasi (maintainable code, refactoring)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (maintainable code, refactoring) secara tepat dalam rangkaian studi kasus: aplikasi (maintainable code, refactoring) pada sistem nyata. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok aplikasi (maintainable code tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan aplikasi (maintainable code dalam studi kasus: aplikasi (maintainable code, refactoring) pada sistem nyata</li>
    <li>Pokok refactoring) pada subbab ini</li>
    <li>Kerangka: fungsi yang perlu kata dan saat dijelaskan sudah terlalu besar; kerangka kerja terkait: komentar hanya menjelaskan mengapa, bukan apa</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aplikasi (maintainable code, refactoring) sebagaimana dirumuskan pakem kelompok Pola Desain dan Kode Bersih: S pada SOLID: satu alasan untuk berubah. Unsur istilah yang menyusunnya (aplikasi (maintainable code; refactoring)) diurai lebih dulu, sebab kekeliruan pada studi kasus: aplikasi (maintainable code, refactoring) pada sistem nyata umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aplikasi (maintainable code, refactoring) diringkas oleh pakem kelompok berikut: angka ajaib diganti konstanta bernama. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aplikasi (maintainable code, refactoring) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aplikasi (maintainable code dari awal sampai akhir: rumusan soal, penerapan pakem fungsi yang perlu kata dan saat dijelaskan sudah terlalu besar pada aplikasi (maintainable code, refactoring), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aplikasi (maintainable code yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aplikasi (maintainable code, refactoring) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam studi kasus: aplikasi (maintainable code, refactoring) pada sistem nyata. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang aplikasi (maintainable code, refactoring)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang aplikasi (maintainable code, refactoring)" sebagai bekal masuk; tanpa bekal itu, aplikasi (maintainable code, refactoring) kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal studi kasus: aplikasi (maintainable code, refactoring) pada sistem nyata untuk dipakai pada bab berikutnya, "Salah tafsir yang lazim tentang aplikasi (maintainable code, refactoring)". Kedudukan subbab ini pada cabang Pemrograman dan Bahasa Pemrograman ditopang oleh pakem kode baik: mudah dibaca, dipelihara, diperluas; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aplikasi (maintainable code, refactoring) sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada aplikasi (maintainable code, refactoring) rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam studi kasus: aplikasi (maintainable code, refactoring) pada sistem nyata. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem angka ajaib diganti konstanta bernama, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

</details>

<details>
<summary><h2>Bab 6: Salah tafsir yang lazim tentang aplikasi (maintainable code, refactoring)</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "SOLID: Single hingga Dependency Inversion" (Bidang Ilmu Komputer, cabang Pemrograman dan Bahasa Pemrograman, kelompok Pola Desain dan Kode Bersih). Isi bab bergerak melalui pengertian aplikasi (maintainable code, refactoring) dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar aplikasi (maintainable code, refactoring); Mekanisme aplikasi (maintainable code, refactoring) langkah demi langkah; Bukti, data, dan contoh pendukung aplikasi (maintainable code, refactoring). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan salah tafsir yang lazim tentang aplikasi (maintainable code, refactoring) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian aplikasi (maintainable code, refactoring) dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (maintainable code, refactoring) secara tepat dalam rangkaian salah tafsir yang lazim tentang aplikasi (maintainable code, refactoring). Pada akhir subbab, pembaca sanggup membedakan aplikasi (maintainable code dari refactoring) dan memilih pendekatan yang tepat untuk masing-masing di dalam salah tafsir yang lazim tentang aplikasi (maintainable code, refactoring).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian aplikasi (maintainable code dalam salah tafsir yang lazim tentang aplikasi (maintainable code, refactoring)</li>
    <li>Pokok refactoring) pada subbab ini</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: kode baik: mudah dibaca, dipelihara, diperluas; dimensi hitung terkait: S pada SOLID: satu alasan untuk berubah</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi (maintainable code, refactoring), dibaca persis dalam pakem kelompok Pola Desain dan Kode Bersih: komentar hanya menjelaskan mengapa, bukan apa. Pembaca dikenalkan pada kosakata pokoknya — aplikasi (maintainable code; refactoring) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di salah tafsir yang lazim tentang aplikasi (maintainable code, refactoring), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: fungsi yang perlu kata dan saat dijelaskan sudah terlalu besar. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi (maintainable code, refactoring).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi (maintainable code, refactoring), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang salah tafsir yang lazim tentang aplikasi (maintainable code, refactoring) yang memuat aplikasi (maintainable code: diketahui dan ditanyakan ditulis lebih dulu, pakem S pada SOLID: satu alasan untuk berubah diterapkan pada aplikasi (maintainable code, refactoring) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi (maintainable code diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi (maintainable code, refactoring), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam salah tafsir yang lazim tentang aplikasi (maintainable code, refactoring). Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar aplikasi (maintainable code, refactoring)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, aplikasi (maintainable code, refactoring) meletakkan bekal bagi seluruh rangkaian salah tafsir yang lazim tentang aplikasi (maintainable code, refactoring). Ke depan, hasilnya diteruskan ke "Besaran penentu dan hubungan dasar aplikasi (maintainable code, refactoring)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Pemrograman dan Bahasa Pemrograman, pokok ini bertumpu pada pakem PEP 8 adalah konvensi gaya Python dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar aplikasi (maintainable code, refactoring)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (maintainable code, refactoring) secara tepat dalam rangkaian salah tafsir yang lazim tentang aplikasi (maintainable code, refactoring). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai aplikasi (maintainable code — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam salah tafsir yang lazim tentang aplikasi (maintainable code, refactoring)</li>
    <li>Pokok hubungan dasar aplikasi (maintainable code pada subbab ini</li>
    <li>Pokok refactoring) pada subbab ini</li>
    <li>Kerangka: S pada SOLID: satu alasan untuk berubah; dimensi hitung terkait: fungsi yang perlu kata dan saat dijelaskan sudah terlalu besar</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi (maintainable code, refactoring) dipahami mengikuti pakem kelompok Pola Desain dan Kode Bersih — PEP 8 adalah konvensi gaya Python. Pembaca dikenalkan pada kosakata pokoknya — aplikasi (maintainable code; refactoring) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di salah tafsir yang lazim tentang aplikasi (maintainable code, refactoring), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi (maintainable code, refactoring) bertumpu pada pakem kelompok ini: fungsi yang perlu kata dan saat dijelaskan sudah terlalu besar. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi (maintainable code, refactoring) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi salah tafsir yang lazim tentang aplikasi (maintainable code, refactoring) diambil kasus yang memuat aplikasi (maintainable code, lalu aplikasi (maintainable code, refactoring) dikerjakan mengikuti pakem komentar hanya menjelaskan mengapa, bukan apa sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi (maintainable code dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi (maintainable code, refactoring) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini salah tafsir yang lazim tentang aplikasi (maintainable code, refactoring) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pengertian aplikasi (maintainable code, refactoring) dan kedudukannya dalam bab ini") dan subbab berikutnya ("Mekanisme aplikasi (maintainable code, refactoring) langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian aplikasi (maintainable code, refactoring) dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, aplikasi (maintainable code, refactoring) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Mekanisme aplikasi (maintainable code, refactoring) langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Pemrograman dan Bahasa Pemrograman, subbab ini menempati simpul yang menghubungkan salah tafsir yang lazim tentang aplikasi (maintainable code, refactoring) dengan pakem kode baik: mudah dibaca, dipelihara, diperluas; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada aplikasi (maintainable code, refactoring), kekeliruan khas pembaca adalah tertukar antara aplikasi (maintainable code dan refactoring), serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>C. Mekanisme aplikasi (maintainable code, refactoring) langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (maintainable code, refactoring) secara tepat dalam rangkaian salah tafsir yang lazim tentang aplikasi (maintainable code, refactoring). Pada akhir subbab, pembaca sanggup membedakan aplikasi (maintainable code dari refactoring) dan memilih pendekatan yang tepat untuk masing-masing di dalam salah tafsir yang lazim tentang aplikasi (maintainable code, refactoring).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme aplikasi (maintainable code dalam salah tafsir yang lazim tentang aplikasi (maintainable code, refactoring)</li>
    <li>Pokok refactoring) langkah demi langkah pada subbab ini</li>
    <li>Kerangka: komentar hanya menjelaskan mengapa, bukan apa; kerangka kerja terkait: kode baik: mudah dibaca, dipelihara, diperluas</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi (maintainable code, refactoring), dibaca persis dalam pakem kelompok Pola Desain dan Kode Bersih: kode baik: mudah dibaca, dipelihara, diperluas. Pembaca dikenalkan pada kosakata pokoknya — aplikasi (maintainable code; refactoring) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di salah tafsir yang lazim tentang aplikasi (maintainable code, refactoring), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: fungsi yang perlu kata dan saat dijelaskan sudah terlalu besar. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi (maintainable code, refactoring).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi (maintainable code, refactoring), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang salah tafsir yang lazim tentang aplikasi (maintainable code, refactoring) yang memuat aplikasi (maintainable code: diketahui dan ditanyakan ditulis lebih dulu, pakem PEP 8 adalah konvensi gaya Python diterapkan pada aplikasi (maintainable code, refactoring) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi (maintainable code diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi (maintainable code, refactoring), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini salah tafsir yang lazim tentang aplikasi (maintainable code, refactoring) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar aplikasi (maintainable code, refactoring)") dan subbab berikutnya ("Bukti, data, dan contoh pendukung aplikasi (maintainable code, refactoring)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar aplikasi (maintainable code, refactoring)" sebagai bekal masuk; tanpa bekal itu, aplikasi (maintainable code, refactoring) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung aplikasi (maintainable code, refactoring)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Pemrograman dan Bahasa Pemrograman, pokok ini bertumpu pada pakem S pada SOLID: satu alasan untuk berubah dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada aplikasi (maintainable code, refactoring) ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (fungsi yang perlu kata dan saat dijelaskan sudah terlalu besar); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>D. Bukti, data, dan contoh pendukung aplikasi (maintainable code, refactoring)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (maintainable code, refactoring) secara tepat dalam rangkaian salah tafsir yang lazim tentang aplikasi (maintainable code, refactoring). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok aplikasi (maintainable code tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam salah tafsir yang lazim tentang aplikasi (maintainable code, refactoring)</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung aplikasi (maintainable code pada subbab ini</li>
    <li>Kerangka: PEP 8 adalah konvensi gaya Python; kerangka kerja terkait: komentar hanya menjelaskan mengapa, bukan apa</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi (maintainable code, refactoring) dipahami mengikuti pakem kelompok Pola Desain dan Kode Bersih — angka ajaib diganti konstanta bernama. Istilah penyusunnya — aplikasi (maintainable code; refactoring) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam salah tafsir yang lazim tentang aplikasi (maintainable code, refactoring). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi (maintainable code, refactoring) bertumpu pada pakem kelompok ini: S pada SOLID: satu alasan untuk berubah. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi (maintainable code, refactoring) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi salah tafsir yang lazim tentang aplikasi (maintainable code, refactoring) diambil kasus yang memuat aplikasi (maintainable code, lalu aplikasi (maintainable code, refactoring) dikerjakan mengikuti pakem PEP 8 adalah konvensi gaya Python sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi (maintainable code dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi (maintainable code, refactoring) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam salah tafsir yang lazim tentang aplikasi (maintainable code, refactoring). Ruang subbab sebelumnya ("Mekanisme aplikasi (maintainable code, refactoring) langkah demi langkah") dan subbab berikutnya ("Penerapan aplikasi (maintainable code, refactoring) pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme aplikasi (maintainable code, refactoring) langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, aplikasi (maintainable code, refactoring) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan aplikasi (maintainable code, refactoring) pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Pemrograman dan Bahasa Pemrograman, subbab ini menempati simpul yang menghubungkan salah tafsir yang lazim tentang aplikasi (maintainable code, refactoring) dengan pakem kode baik: mudah dibaca, dipelihara, diperluas; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>E. Penerapan aplikasi (maintainable code, refactoring) pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (maintainable code, refactoring) secara tepat dalam rangkaian salah tafsir yang lazim tentang aplikasi (maintainable code, refactoring). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil aplikasi (maintainable code dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan aplikasi (maintainable code dalam salah tafsir yang lazim tentang aplikasi (maintainable code, refactoring)</li>
    <li>Pokok refactoring) pada kasus nyata pada subbab ini</li>
    <li>Kerangka: PEP 8 adalah konvensi gaya Python; dimensi hitung terkait: S pada SOLID: satu alasan untuk berubah</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi (maintainable code, refactoring) dipahami mengikuti pakem kelompok Pola Desain dan Kode Bersih — komentar hanya menjelaskan mengapa, bukan apa. Pembaca dikenalkan pada kosakata pokoknya — aplikasi (maintainable code; refactoring) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di salah tafsir yang lazim tentang aplikasi (maintainable code, refactoring), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi (maintainable code, refactoring) bertumpu pada pakem kelompok ini: kode baik: mudah dibaca, dipelihara, diperluas. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi (maintainable code, refactoring) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi salah tafsir yang lazim tentang aplikasi (maintainable code, refactoring) diambil kasus yang memuat aplikasi (maintainable code, lalu aplikasi (maintainable code, refactoring) dikerjakan mengikuti pakem angka ajaib diganti konstanta bernama sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi (maintainable code dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi (maintainable code, refactoring) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini salah tafsir yang lazim tentang aplikasi (maintainable code, refactoring) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung aplikasi (maintainable code, refactoring)") dan subbab berikutnya ("Batas keabsahan dan kegagalan model aplikasi (maintainable code, refactoring)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung aplikasi (maintainable code, refactoring)" sebagai bekal masuk; tanpa bekal itu, aplikasi (maintainable code, refactoring) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model aplikasi (maintainable code, refactoring)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Pemrograman dan Bahasa Pemrograman, subbab ini menempati simpul yang menghubungkan salah tafsir yang lazim tentang aplikasi (maintainable code, refactoring) dengan pakem S pada SOLID: satu alasan untuk berubah; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada aplikasi (maintainable code, refactoring), kekeliruan khas pembaca adalah tertukar antara aplikasi (maintainable code dan refactoring), serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>F. Batas keabsahan dan kegagalan model aplikasi (maintainable code, refactoring)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (maintainable code, refactoring) secara tepat dalam rangkaian salah tafsir yang lazim tentang aplikasi (maintainable code, refactoring). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil aplikasi (maintainable code dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam salah tafsir yang lazim tentang aplikasi (maintainable code, refactoring)</li>
    <li>Pokok kegagalan model aplikasi (maintainable code pada subbab ini</li>
    <li>Pokok refactoring) pada subbab ini</li>
    <li>Kerangka: angka ajaib diganti konstanta bernama; dimensi hitung terkait: S pada SOLID: satu alasan untuk berubah</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi (maintainable code, refactoring) dipahami mengikuti pakem kelompok Pola Desain dan Kode Bersih — kode baik: mudah dibaca, dipelihara, diperluas. Istilah penyusunnya — aplikasi (maintainable code; refactoring) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam salah tafsir yang lazim tentang aplikasi (maintainable code, refactoring). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi (maintainable code, refactoring) bertumpu pada pakem kelompok ini: fungsi yang perlu kata dan saat dijelaskan sudah terlalu besar. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi (maintainable code, refactoring) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi salah tafsir yang lazim tentang aplikasi (maintainable code, refactoring) diambil kasus yang memuat aplikasi (maintainable code, lalu aplikasi (maintainable code, refactoring) dikerjakan mengikuti pakem angka ajaib diganti konstanta bernama sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi (maintainable code dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi (maintainable code, refactoring) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam salah tafsir yang lazim tentang aplikasi (maintainable code, refactoring). Ruang subbab sebelumnya ("Penerapan aplikasi (maintainable code, refactoring) pada kasus nyata") dan subbab berikutnya ("Sejarah singkat pemahaman tentang aplikasi (maintainable code, refactoring)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan aplikasi (maintainable code, refactoring) pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, aplikasi (maintainable code, refactoring) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang aplikasi (maintainable code, refactoring)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Pemrograman dan Bahasa Pemrograman, subbab ini menempati simpul yang menghubungkan salah tafsir yang lazim tentang aplikasi (maintainable code, refactoring) dengan pakem komentar hanya menjelaskan mengapa, bukan apa; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>G. Sejarah singkat pemahaman tentang aplikasi (maintainable code, refactoring)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (maintainable code, refactoring) secara tepat dalam rangkaian salah tafsir yang lazim tentang aplikasi (maintainable code, refactoring). Pada akhir subbab, pembaca sanggup membedakan aplikasi (maintainable code dari refactoring) dan memilih pendekatan yang tepat untuk masing-masing di dalam salah tafsir yang lazim tentang aplikasi (maintainable code, refactoring).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang aplikasi (maintainable code dalam salah tafsir yang lazim tentang aplikasi (maintainable code, refactoring)</li>
    <li>Pokok refactoring) pada subbab ini</li>
    <li>Kerangka: kode baik: mudah dibaca, dipelihara, diperluas; dimensi hitung terkait: angka ajaib diganti konstanta bernama</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi (maintainable code, refactoring), dibaca persis dalam pakem kelompok Pola Desain dan Kode Bersih: S pada SOLID: satu alasan untuk berubah. Pembaca dikenalkan pada kosakata pokoknya — aplikasi (maintainable code; refactoring) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di salah tafsir yang lazim tentang aplikasi (maintainable code, refactoring), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: komentar hanya menjelaskan mengapa, bukan apa. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi (maintainable code, refactoring).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi (maintainable code, refactoring), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang salah tafsir yang lazim tentang aplikasi (maintainable code, refactoring) yang memuat aplikasi (maintainable code: diketahui dan ditanyakan ditulis lebih dulu, pakem angka ajaib diganti konstanta bernama diterapkan pada aplikasi (maintainable code, refactoring) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi (maintainable code diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi (maintainable code, refactoring), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam salah tafsir yang lazim tentang aplikasi (maintainable code, refactoring). Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model aplikasi (maintainable code, refactoring)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model aplikasi (maintainable code, refactoring)" sebagai bekal masuk; tanpa bekal itu, aplikasi (maintainable code, refactoring) kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal salah tafsir yang lazim tentang aplikasi (maintainable code, refactoring) untuk dipakai pada bab berikutnya, "Parameter penentu dan sensitivitasnya pada SOLID (single responsibility, open/closed, Liskov substitution". Pada peta cabang Pemrograman dan Bahasa Pemrograman, pokok ini bertumpu pada pakem fungsi yang perlu kata dan saat dijelaskan sudah terlalu besar dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 7: Parameter penentu dan sensitivitasnya pada SOLID (single responsibility, open/closed, Liskov substitution</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "SOLID: Single hingga Dependency Inversion" (Bidang Ilmu Komputer, cabang Pemrograman dan Bahasa Pemrograman, kelompok Pola Desain dan Kode Bersih). Isi bab bergerak melalui pengertian SOLID (single responsibility, open/closed, Liskov substitution dan kedudukannya dalam bab ini; Mekanisme SOLID (single responsibility, open/closed, Liskov substitution langkah demi langkah; Penerapan SOLID (single responsibility, open/closed, Liskov substitution pada kasus nyata; Salah tafsir yang lazim mengenai SOLID (single responsibility, open/closed, Liskov substitution. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan parameter penentu dan sensitivitasnya pada SOLID (single responsibility, open/closed, Liskov substitution sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian SOLID (single responsibility, open/closed, Liskov substitution dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan SOLID (single responsibility, open/closed, Liskov substitution secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada SOLID (single responsibility, open/closed, Liskov substitution. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai SOLID (single responsibility — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian SOLID (single responsibility dalam parameter penentu dan sensitivitasnya pada SOLID (single responsibility, open/closed, Liskov substitution</li>
    <li>Pokok open/closed pada subbab ini</li>
    <li>Pokok liskov substitution pada subbab ini</li>
    <li>Kerangka: komentar hanya menjelaskan mengapa, bukan apa; kerangka kerja terkait: PEP 8 adalah konvensi gaya Python</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti SOLID (single responsibility, open/closed, Liskov substitution sebagaimana dirumuskan pakem kelompok Pola Desain dan Kode Bersih: S pada SOLID: satu alasan untuk berubah. Istilah penyusunnya — SOLID (single responsibility; open/closed; liskov substitution — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam parameter penentu dan sensitivitasnya pada SOLID (single responsibility, open/closed, Liskov substitution. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur SOLID (single responsibility, open/closed, Liskov substitution diringkas oleh pakem kelompok berikut: fungsi yang perlu kata dan saat dijelaskan sudah terlalu besar. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi SOLID (single responsibility, open/closed, Liskov substitution pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus SOLID (single responsibility dari awal sampai akhir: rumusan soal, penerapan pakem kode baik: mudah dibaca, dipelihara, diperluas pada SOLID (single responsibility, open/closed, Liskov substitution, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data SOLID (single responsibility yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang SOLID (single responsibility, open/closed, Liskov substitution dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini parameter penentu dan sensitivitasnya pada SOLID (single responsibility, open/closed, Liskov substitution dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Mekanisme SOLID (single responsibility, open/closed, Liskov substitution langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, SOLID (single responsibility, open/closed, Liskov substitution meletakkan bekal bagi seluruh rangkaian parameter penentu dan sensitivitasnya pada SOLID (single responsibility, open/closed, Liskov substitution. Ke depan, hasilnya diteruskan ke "Mekanisme SOLID (single responsibility, open/closed, Liskov substitution langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Pemrograman dan Bahasa Pemrograman ditopang oleh pakem komentar hanya menjelaskan mengapa, bukan apa; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil SOLID (single responsibility, open/closed, Liskov substitution sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>B. Mekanisme SOLID (single responsibility, open/closed, Liskov substitution langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan SOLID (single responsibility, open/closed, Liskov substitution secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada SOLID (single responsibility, open/closed, Liskov substitution. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil SOLID (single responsibility dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme SOLID (single responsibility dalam parameter penentu dan sensitivitasnya pada SOLID (single responsibility, open/closed, Liskov substitution</li>
    <li>Pokok open/closed pada subbab ini</li>
    <li>Pokok liskov substitution langkah demi langkah pada subbab ini</li>
    <li>Kerangka: komentar hanya menjelaskan mengapa, bukan apa; dimensi hitung terkait: fungsi yang perlu kata dan saat dijelaskan sudah terlalu besar</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah SOLID (single responsibility, open/closed, Liskov substitution, dibaca persis dalam pakem kelompok Pola Desain dan Kode Bersih: S pada SOLID: satu alasan untuk berubah. Pembaca dikenalkan pada kosakata pokoknya — SOLID (single responsibility; open/closed; liskov substitution — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di parameter penentu dan sensitivitasnya pada SOLID (single responsibility, open/closed, Liskov substitution, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: kode baik: mudah dibaca, dipelihara, diperluas. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks SOLID (single responsibility, open/closed, Liskov substitution.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada SOLID (single responsibility, open/closed, Liskov substitution, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang parameter penentu dan sensitivitasnya pada SOLID (single responsibility, open/closed, Liskov substitution yang memuat SOLID (single responsibility: diketahui dan ditanyakan ditulis lebih dulu, pakem PEP 8 adalah konvensi gaya Python diterapkan pada SOLID (single responsibility, open/closed, Liskov substitution baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada SOLID (single responsibility diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada SOLID (single responsibility, open/closed, Liskov substitution, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam parameter penentu dan sensitivitasnya pada SOLID (single responsibility, open/closed, Liskov substitution. Ruang subbab sebelumnya ("Pengertian SOLID (single responsibility, open/closed, Liskov substitution dan kedudukannya dalam bab ini") dan subbab berikutnya ("Penerapan SOLID (single responsibility, open/closed, Liskov substitution pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian SOLID (single responsibility, open/closed, Liskov substitution dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, SOLID (single responsibility, open/closed, Liskov substitution kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan SOLID (single responsibility, open/closed, Liskov substitution pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Pemrograman dan Bahasa Pemrograman, pokok ini bertumpu pada pakem angka ajaib diganti konstanta bernama dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada SOLID (single responsibility, open/closed, Liskov substitution ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (kode baik: mudah dibaca, dipelihara, diperluas); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>C. Penerapan SOLID (single responsibility, open/closed, Liskov substitution pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan SOLID (single responsibility, open/closed, Liskov substitution secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada SOLID (single responsibility, open/closed, Liskov substitution. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil SOLID (single responsibility dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan SOLID (single responsibility dalam parameter penentu dan sensitivitasnya pada SOLID (single responsibility, open/closed, Liskov substitution</li>
    <li>Pokok open/closed pada subbab ini</li>
    <li>Pokok liskov substitution pada kasus nyata pada subbab ini</li>
    <li>Kerangka: PEP 8 adalah konvensi gaya Python; dimensi hitung terkait: S pada SOLID: satu alasan untuk berubah</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah SOLID (single responsibility, open/closed, Liskov substitution, dibaca persis dalam pakem kelompok Pola Desain dan Kode Bersih: S pada SOLID: satu alasan untuk berubah. Unsur istilah yang menyusunnya (SOLID (single responsibility; open/closed; liskov substitution) diurai lebih dulu, sebab kekeliruan pada parameter penentu dan sensitivitasnya pada SOLID (single responsibility, open/closed, Liskov substitution umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: fungsi yang perlu kata dan saat dijelaskan sudah terlalu besar. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks SOLID (single responsibility, open/closed, Liskov substitution.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada SOLID (single responsibility, open/closed, Liskov substitution, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang parameter penentu dan sensitivitasnya pada SOLID (single responsibility, open/closed, Liskov substitution yang memuat SOLID (single responsibility: diketahui dan ditanyakan ditulis lebih dulu, pakem komentar hanya menjelaskan mengapa, bukan apa diterapkan pada SOLID (single responsibility, open/closed, Liskov substitution baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada SOLID (single responsibility diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada SOLID (single responsibility, open/closed, Liskov substitution, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini parameter penentu dan sensitivitasnya pada SOLID (single responsibility, open/closed, Liskov substitution dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Mekanisme SOLID (single responsibility, open/closed, Liskov substitution langkah demi langkah") dan subbab berikutnya ("Salah tafsir yang lazim mengenai SOLID (single responsibility, open/closed, Liskov substitution") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme SOLID (single responsibility, open/closed, Liskov substitution langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, SOLID (single responsibility, open/closed, Liskov substitution kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai SOLID (single responsibility, open/closed, Liskov substitution", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Pemrograman dan Bahasa Pemrograman, pokok ini bertumpu pada pakem PEP 8 adalah konvensi gaya Python dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada SOLID (single responsibility, open/closed, Liskov substitution ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (fungsi yang perlu kata dan saat dijelaskan sudah terlalu besar); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>D. Salah tafsir yang lazim mengenai SOLID (single responsibility, open/closed, Liskov substitution</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan SOLID (single responsibility, open/closed, Liskov substitution secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada SOLID (single responsibility, open/closed, Liskov substitution. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil SOLID (single responsibility dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai SOLID (single responsibility dalam parameter penentu dan sensitivitasnya pada SOLID (single responsibility, open/closed, Liskov substitution</li>
    <li>Pokok open/closed pada subbab ini</li>
    <li>Pokok liskov substitution pada subbab ini</li>
    <li>Kerangka: S pada SOLID: satu alasan untuk berubah; dimensi hitung terkait: fungsi yang perlu kata dan saat dijelaskan sudah terlalu besar</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah SOLID (single responsibility, open/closed, Liskov substitution, dibaca persis dalam pakem kelompok Pola Desain dan Kode Bersih: S pada SOLID: satu alasan untuk berubah. Istilah penyusunnya — SOLID (single responsibility; open/closed; liskov substitution — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam parameter penentu dan sensitivitasnya pada SOLID (single responsibility, open/closed, Liskov substitution. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: kode baik: mudah dibaca, dipelihara, diperluas. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks SOLID (single responsibility, open/closed, Liskov substitution.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada SOLID (single responsibility, open/closed, Liskov substitution, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang parameter penentu dan sensitivitasnya pada SOLID (single responsibility, open/closed, Liskov substitution yang memuat SOLID (single responsibility: diketahui dan ditanyakan ditulis lebih dulu, pakem komentar hanya menjelaskan mengapa, bukan apa diterapkan pada SOLID (single responsibility, open/closed, Liskov substitution baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada SOLID (single responsibility diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada SOLID (single responsibility, open/closed, Liskov substitution, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam parameter penentu dan sensitivitasnya pada SOLID (single responsibility, open/closed, Liskov substitution. Ruang subbab sebelumnya ("Penerapan SOLID (single responsibility, open/closed, Liskov substitution pada kasus nyata") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan SOLID (single responsibility, open/closed, Liskov substitution") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan SOLID (single responsibility, open/closed, Liskov substitution pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, SOLID (single responsibility, open/closed, Liskov substitution kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan SOLID (single responsibility, open/closed, Liskov substitution", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Pemrograman dan Bahasa Pemrograman, pokok ini bertumpu pada pakem angka ajaib diganti konstanta bernama dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada SOLID (single responsibility, open/closed, Liskov substitution ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (kode baik: mudah dibaca, dipelihara, diperluas); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>E. Teknik pengukuran yang terkait dengan SOLID (single responsibility, open/closed, Liskov substitution</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan SOLID (single responsibility, open/closed, Liskov substitution secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada SOLID (single responsibility, open/closed, Liskov substitution. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok SOLID (single responsibility tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan SOLID (single responsibility dalam parameter penentu dan sensitivitasnya pada SOLID (single responsibility, open/closed, Liskov substitution</li>
    <li>Pokok open/closed pada subbab ini</li>
    <li>Pokok liskov substitution pada subbab ini</li>
    <li>Kerangka: kode baik: mudah dibaca, dipelihara, diperluas; dimensi hitung terkait: S pada SOLID: satu alasan untuk berubah</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: SOLID (single responsibility, open/closed, Liskov substitution dipahami mengikuti pakem kelompok Pola Desain dan Kode Bersih — S pada SOLID: satu alasan untuk berubah. Pembaca dikenalkan pada kosakata pokoknya — SOLID (single responsibility; open/closed; liskov substitution — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di parameter penentu dan sensitivitasnya pada SOLID (single responsibility, open/closed, Liskov substitution, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada SOLID (single responsibility, open/closed, Liskov substitution bertumpu pada pakem kelompok ini: kode baik: mudah dibaca, dipelihara, diperluas. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal SOLID (single responsibility, open/closed, Liskov substitution dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi parameter penentu dan sensitivitasnya pada SOLID (single responsibility, open/closed, Liskov substitution diambil kasus yang memuat SOLID (single responsibility, lalu SOLID (single responsibility, open/closed, Liskov substitution dikerjakan mengikuti pakem fungsi yang perlu kata dan saat dijelaskan sudah terlalu besar sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data SOLID (single responsibility dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga SOLID (single responsibility, open/closed, Liskov substitution harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam parameter penentu dan sensitivitasnya pada SOLID (single responsibility, open/closed, Liskov substitution. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai SOLID (single responsibility, open/closed, Liskov substitution") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam SOLID (single responsibility, open/closed, Liskov substitution") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai SOLID (single responsibility, open/closed, Liskov substitution" sebagai bekal masuk; tanpa bekal itu, SOLID (single responsibility, open/closed, Liskov substitution kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam SOLID (single responsibility, open/closed, Liskov substitution", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Pemrograman dan Bahasa Pemrograman, subbab ini menempati simpul yang menghubungkan parameter penentu dan sensitivitasnya pada SOLID (single responsibility, open/closed, Liskov substitution dengan pakem PEP 8 adalah konvensi gaya Python; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada SOLID (single responsibility, open/closed, Liskov substitution, kekeliruan khas pembaca adalah tertukar antara SOLID (single responsibility dan open/closed, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>F. Perbandingan dengan pendekatan lain dalam SOLID (single responsibility, open/closed, Liskov substitution</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan SOLID (single responsibility, open/closed, Liskov substitution secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada SOLID (single responsibility, open/closed, Liskov substitution. Pada akhir subbab, pembaca sanggup membedakan SOLID (single responsibility dari open/closed dan memilih pendekatan yang tepat untuk masing-masing di dalam parameter penentu dan sensitivitasnya pada SOLID (single responsibility, open/closed, Liskov substitution.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam SOLID (single responsibility dalam parameter penentu dan sensitivitasnya pada SOLID (single responsibility, open/closed, Liskov substitution</li>
    <li>Pokok open/closed pada subbab ini</li>
    <li>Pokok liskov substitution pada subbab ini</li>
    <li>Kerangka: S pada SOLID: satu alasan untuk berubah; dimensi hitung terkait: komentar hanya menjelaskan mengapa, bukan apa</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: SOLID (single responsibility, open/closed, Liskov substitution dipahami mengikuti pakem kelompok Pola Desain dan Kode Bersih — S pada SOLID: satu alasan untuk berubah. Istilah penyusunnya — SOLID (single responsibility; open/closed; liskov substitution — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam parameter penentu dan sensitivitasnya pada SOLID (single responsibility, open/closed, Liskov substitution. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada SOLID (single responsibility, open/closed, Liskov substitution bertumpu pada pakem kelompok ini: fungsi yang perlu kata dan saat dijelaskan sudah terlalu besar. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal SOLID (single responsibility, open/closed, Liskov substitution dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi parameter penentu dan sensitivitasnya pada SOLID (single responsibility, open/closed, Liskov substitution diambil kasus yang memuat SOLID (single responsibility, lalu SOLID (single responsibility, open/closed, Liskov substitution dikerjakan mengikuti pakem kode baik: mudah dibaca, dipelihara, diperluas sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data SOLID (single responsibility dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga SOLID (single responsibility, open/closed, Liskov substitution harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam parameter penentu dan sensitivitasnya pada SOLID (single responsibility, open/closed, Liskov substitution. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan SOLID (single responsibility, open/closed, Liskov substitution") dan subbab berikutnya ("Sintesis sementara mengenai SOLID (single responsibility, open/closed, Liskov substitution") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan SOLID (single responsibility, open/closed, Liskov substitution" sebagai bekal masuk; tanpa bekal itu, SOLID (single responsibility, open/closed, Liskov substitution kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai SOLID (single responsibility, open/closed, Liskov substitution", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Pemrograman dan Bahasa Pemrograman, subbab ini menempati simpul yang menghubungkan parameter penentu dan sensitivitasnya pada SOLID (single responsibility, open/closed, Liskov substitution dengan pakem PEP 8 adalah konvensi gaya Python; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>G. Sintesis sementara mengenai SOLID (single responsibility, open/closed, Liskov substitution</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan SOLID (single responsibility, open/closed, Liskov substitution secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada SOLID (single responsibility, open/closed, Liskov substitution. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok SOLID (single responsibility tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai SOLID (single responsibility dalam parameter penentu dan sensitivitasnya pada SOLID (single responsibility, open/closed, Liskov substitution</li>
    <li>Pokok open/closed pada subbab ini</li>
    <li>Pokok liskov substitution pada subbab ini</li>
    <li>Kerangka: angka ajaib diganti konstanta bernama; kerangka kerja terkait: S pada SOLID: satu alasan untuk berubah</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: SOLID (single responsibility, open/closed, Liskov substitution dipahami mengikuti pakem kelompok Pola Desain dan Kode Bersih — S pada SOLID: satu alasan untuk berubah. Unsur istilah yang menyusunnya (SOLID (single responsibility; open/closed; liskov substitution) diurai lebih dulu, sebab kekeliruan pada parameter penentu dan sensitivitasnya pada SOLID (single responsibility, open/closed, Liskov substitution umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada SOLID (single responsibility, open/closed, Liskov substitution bertumpu pada pakem kelompok ini: komentar hanya menjelaskan mengapa, bukan apa. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal SOLID (single responsibility, open/closed, Liskov substitution dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi parameter penentu dan sensitivitasnya pada SOLID (single responsibility, open/closed, Liskov substitution diambil kasus yang memuat SOLID (single responsibility, lalu SOLID (single responsibility, open/closed, Liskov substitution dikerjakan mengikuti pakem angka ajaib diganti konstanta bernama sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data SOLID (single responsibility dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga SOLID (single responsibility, open/closed, Liskov substitution harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam parameter penentu dan sensitivitasnya pada SOLID (single responsibility, open/closed, Liskov substitution. Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam SOLID (single responsibility, open/closed, Liskov substitution") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Perbandingan dengan pendekatan lain dalam SOLID (single responsibility, open/closed, Liskov substitution" sebagai bekal masuk; tanpa bekal itu, SOLID (single responsibility, open/closed, Liskov substitution kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal parameter penentu dan sensitivitasnya pada SOLID (single responsibility, open/closed, Liskov substitution untuk dipakai pada bab berikutnya, "Batas keabsahan uraian tentang SOLID (single responsibility, open/closed, Liskov substitution". Dalam susunan cabang Pemrograman dan Bahasa Pemrograman, subbab ini menempati simpul yang menghubungkan parameter penentu dan sensitivitasnya pada SOLID (single responsibility, open/closed, Liskov substitution dengan pakem fungsi yang perlu kata dan saat dijelaskan sudah terlalu besar; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 8: Batas keabsahan uraian tentang SOLID (single responsibility, open/closed, Liskov substitution</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "SOLID: Single hingga Dependency Inversion" (Bidang Ilmu Komputer, cabang Pemrograman dan Bahasa Pemrograman, kelompok Pola Desain dan Kode Bersih). Isi bab bergerak melalui pengertian SOLID (single responsibility, open/closed, Liskov substitution dan kedudukannya dalam bab ini; Mekanisme SOLID (single responsibility, open/closed, Liskov substitution langkah demi langkah; Bukti, data, dan contoh pendukung SOLID (single responsibility, open/closed, Liskov substitution; Pertanyaan terbuka terkait SOLID (single responsibility, open/closed, Liskov substitution. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan batas keabsahan uraian tentang SOLID (single responsibility, open/closed, Liskov substitution sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian SOLID (single responsibility, open/closed, Liskov substitution dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan SOLID (single responsibility, open/closed, Liskov substitution secara tepat dalam rangkaian batas keabsahan uraian tentang SOLID (single responsibility, open/closed, Liskov substitution. Pada akhir subbab, pembaca sanggup membedakan SOLID (single responsibility dari open/closed dan memilih pendekatan yang tepat untuk masing-masing di dalam batas keabsahan uraian tentang SOLID (single responsibility, open/closed, Liskov substitution.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian SOLID (single responsibility dalam batas keabsahan uraian tentang SOLID (single responsibility, open/closed, Liskov substitution</li>
    <li>Pokok open/closed pada subbab ini</li>
    <li>Pokok liskov substitution pada subbab ini</li>
    <li>Kerangka: PEP 8 adalah konvensi gaya Python; dimensi hitung terkait: S pada SOLID: satu alasan untuk berubah</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah SOLID (single responsibility, open/closed, Liskov substitution, dibaca persis dalam pakem kelompok Pola Desain dan Kode Bersih: S pada SOLID: satu alasan untuk berubah. Istilah penyusunnya — SOLID (single responsibility; open/closed; liskov substitution — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam batas keabsahan uraian tentang SOLID (single responsibility, open/closed, Liskov substitution. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: angka ajaib diganti konstanta bernama. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks SOLID (single responsibility, open/closed, Liskov substitution.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada SOLID (single responsibility, open/closed, Liskov substitution, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang batas keabsahan uraian tentang SOLID (single responsibility, open/closed, Liskov substitution yang memuat SOLID (single responsibility: diketahui dan ditanyakan ditulis lebih dulu, pakem fungsi yang perlu kata dan saat dijelaskan sudah terlalu besar diterapkan pada SOLID (single responsibility, open/closed, Liskov substitution baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada SOLID (single responsibility diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada SOLID (single responsibility, open/closed, Liskov substitution, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini batas keabsahan uraian tentang SOLID (single responsibility, open/closed, Liskov substitution dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Mekanisme SOLID (single responsibility, open/closed, Liskov substitution langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, SOLID (single responsibility, open/closed, Liskov substitution meletakkan bekal bagi seluruh rangkaian batas keabsahan uraian tentang SOLID (single responsibility, open/closed, Liskov substitution. Ke depan, hasilnya diteruskan ke "Mekanisme SOLID (single responsibility, open/closed, Liskov substitution langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Pemrograman dan Bahasa Pemrograman, pokok ini bertumpu pada pakem PEP 8 adalah konvensi gaya Python dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>B. Mekanisme SOLID (single responsibility, open/closed, Liskov substitution langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan SOLID (single responsibility, open/closed, Liskov substitution secara tepat dalam rangkaian batas keabsahan uraian tentang SOLID (single responsibility, open/closed, Liskov substitution. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil SOLID (single responsibility dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme SOLID (single responsibility dalam batas keabsahan uraian tentang SOLID (single responsibility, open/closed, Liskov substitution</li>
    <li>Pokok open/closed pada subbab ini</li>
    <li>Pokok liskov substitution langkah demi langkah pada subbab ini</li>
    <li>Kerangka: PEP 8 adalah konvensi gaya Python; kerangka kerja terkait: S pada SOLID: satu alasan untuk berubah</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: SOLID (single responsibility, open/closed, Liskov substitution dipahami mengikuti pakem kelompok Pola Desain dan Kode Bersih — S pada SOLID: satu alasan untuk berubah. Istilah penyusunnya — SOLID (single responsibility; open/closed; liskov substitution — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam batas keabsahan uraian tentang SOLID (single responsibility, open/closed, Liskov substitution. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada SOLID (single responsibility, open/closed, Liskov substitution bertumpu pada pakem kelompok ini: fungsi yang perlu kata dan saat dijelaskan sudah terlalu besar. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal SOLID (single responsibility, open/closed, Liskov substitution dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi batas keabsahan uraian tentang SOLID (single responsibility, open/closed, Liskov substitution diambil kasus yang memuat SOLID (single responsibility, lalu SOLID (single responsibility, open/closed, Liskov substitution dikerjakan mengikuti pakem komentar hanya menjelaskan mengapa, bukan apa sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data SOLID (single responsibility dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga SOLID (single responsibility, open/closed, Liskov substitution harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini batas keabsahan uraian tentang SOLID (single responsibility, open/closed, Liskov substitution dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pengertian SOLID (single responsibility, open/closed, Liskov substitution dan kedudukannya dalam bab ini") dan subbab berikutnya ("Bukti, data, dan contoh pendukung SOLID (single responsibility, open/closed, Liskov substitution") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian SOLID (single responsibility, open/closed, Liskov substitution dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, SOLID (single responsibility, open/closed, Liskov substitution kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung SOLID (single responsibility, open/closed, Liskov substitution", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Pemrograman dan Bahasa Pemrograman, subbab ini menempati simpul yang menghubungkan batas keabsahan uraian tentang SOLID (single responsibility, open/closed, Liskov substitution dengan pakem kode baik: mudah dibaca, dipelihara, diperluas; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada SOLID (single responsibility, open/closed, Liskov substitution, kekeliruan khas pembaca adalah tertukar antara SOLID (single responsibility dan open/closed, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>C. Bukti, data, dan contoh pendukung SOLID (single responsibility, open/closed, Liskov substitution</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan SOLID (single responsibility, open/closed, Liskov substitution secara tepat dalam rangkaian batas keabsahan uraian tentang SOLID (single responsibility, open/closed, Liskov substitution. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil SOLID (single responsibility dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam batas keabsahan uraian tentang SOLID (single responsibility, open/closed, Liskov substitution</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung SOLID (single responsibility pada subbab ini</li>
    <li>Kerangka: S pada SOLID: satu alasan untuk berubah; kerangka kerja terkait: komentar hanya menjelaskan mengapa, bukan apa</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: SOLID (single responsibility, open/closed, Liskov substitution dipahami mengikuti pakem kelompok Pola Desain dan Kode Bersih — S pada SOLID: satu alasan untuk berubah. Istilah penyusunnya — SOLID (single responsibility; open/closed; liskov substitution — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam batas keabsahan uraian tentang SOLID (single responsibility, open/closed, Liskov substitution. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada SOLID (single responsibility, open/closed, Liskov substitution bertumpu pada pakem kelompok ini: angka ajaib diganti konstanta bernama. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal SOLID (single responsibility, open/closed, Liskov substitution dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi batas keabsahan uraian tentang SOLID (single responsibility, open/closed, Liskov substitution diambil kasus yang memuat SOLID (single responsibility, lalu SOLID (single responsibility, open/closed, Liskov substitution dikerjakan mengikuti pakem kode baik: mudah dibaca, dipelihara, diperluas sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data SOLID (single responsibility dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga SOLID (single responsibility, open/closed, Liskov substitution harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam batas keabsahan uraian tentang SOLID (single responsibility, open/closed, Liskov substitution. Ruang subbab sebelumnya ("Mekanisme SOLID (single responsibility, open/closed, Liskov substitution langkah demi langkah") dan subbab berikutnya ("Pertanyaan terbuka terkait SOLID (single responsibility, open/closed, Liskov substitution") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme SOLID (single responsibility, open/closed, Liskov substitution langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, SOLID (single responsibility, open/closed, Liskov substitution kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait SOLID (single responsibility, open/closed, Liskov substitution", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Pemrograman dan Bahasa Pemrograman, subbab ini menempati simpul yang menghubungkan batas keabsahan uraian tentang SOLID (single responsibility, open/closed, Liskov substitution dengan pakem fungsi yang perlu kata dan saat dijelaskan sudah terlalu besar; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>D. Pertanyaan terbuka terkait SOLID (single responsibility, open/closed, Liskov substitution</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan SOLID (single responsibility, open/closed, Liskov substitution secara tepat dalam rangkaian batas keabsahan uraian tentang SOLID (single responsibility, open/closed, Liskov substitution. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai SOLID (single responsibility — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait SOLID (single responsibility dalam batas keabsahan uraian tentang SOLID (single responsibility, open/closed, Liskov substitution</li>
    <li>Pokok open/closed pada subbab ini</li>
    <li>Pokok liskov substitution pada subbab ini</li>
    <li>Kerangka: fungsi yang perlu kata dan saat dijelaskan sudah terlalu besar; kerangka kerja terkait: komentar hanya menjelaskan mengapa, bukan apa</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah SOLID (single responsibility, open/closed, Liskov substitution, dibaca persis dalam pakem kelompok Pola Desain dan Kode Bersih: S pada SOLID: satu alasan untuk berubah. Unsur istilah yang menyusunnya (SOLID (single responsibility; open/closed; liskov substitution) diurai lebih dulu, sebab kekeliruan pada batas keabsahan uraian tentang SOLID (single responsibility, open/closed, Liskov substitution umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: kode baik: mudah dibaca, dipelihara, diperluas. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks SOLID (single responsibility, open/closed, Liskov substitution.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada SOLID (single responsibility, open/closed, Liskov substitution, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang batas keabsahan uraian tentang SOLID (single responsibility, open/closed, Liskov substitution yang memuat SOLID (single responsibility: diketahui dan ditanyakan ditulis lebih dulu, pakem fungsi yang perlu kata dan saat dijelaskan sudah terlalu besar diterapkan pada SOLID (single responsibility, open/closed, Liskov substitution baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada SOLID (single responsibility diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada SOLID (single responsibility, open/closed, Liskov substitution, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam batas keabsahan uraian tentang SOLID (single responsibility, open/closed, Liskov substitution. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung SOLID (single responsibility, open/closed, Liskov substitution") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam SOLID (single responsibility, open/closed, Liskov substitution") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung SOLID (single responsibility, open/closed, Liskov substitution" sebagai bekal masuk; tanpa bekal itu, SOLID (single responsibility, open/closed, Liskov substitution kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam SOLID (single responsibility, open/closed, Liskov substitution", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Pemrograman dan Bahasa Pemrograman, pokok ini bertumpu pada pakem PEP 8 adalah konvensi gaya Python dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>E. Perbandingan dengan pendekatan lain dalam SOLID (single responsibility, open/closed, Liskov substitution</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan SOLID (single responsibility, open/closed, Liskov substitution secara tepat dalam rangkaian batas keabsahan uraian tentang SOLID (single responsibility, open/closed, Liskov substitution. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok SOLID (single responsibility tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam SOLID (single responsibility dalam batas keabsahan uraian tentang SOLID (single responsibility, open/closed, Liskov substitution</li>
    <li>Pokok open/closed pada subbab ini</li>
    <li>Pokok liskov substitution pada subbab ini</li>
    <li>Kerangka: PEP 8 adalah konvensi gaya Python; dimensi hitung terkait: S pada SOLID: satu alasan untuk berubah</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: SOLID (single responsibility, open/closed, Liskov substitution dipahami mengikuti pakem kelompok Pola Desain dan Kode Bersih — S pada SOLID: satu alasan untuk berubah. Unsur istilah yang menyusunnya (SOLID (single responsibility; open/closed; liskov substitution) diurai lebih dulu, sebab kekeliruan pada batas keabsahan uraian tentang SOLID (single responsibility, open/closed, Liskov substitution umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada SOLID (single responsibility, open/closed, Liskov substitution bertumpu pada pakem kelompok ini: kode baik: mudah dibaca, dipelihara, diperluas. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal SOLID (single responsibility, open/closed, Liskov substitution dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi batas keabsahan uraian tentang SOLID (single responsibility, open/closed, Liskov substitution diambil kasus yang memuat SOLID (single responsibility, lalu SOLID (single responsibility, open/closed, Liskov substitution dikerjakan mengikuti pakem komentar hanya menjelaskan mengapa, bukan apa sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data SOLID (single responsibility dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga SOLID (single responsibility, open/closed, Liskov substitution harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini batas keabsahan uraian tentang SOLID (single responsibility, open/closed, Liskov substitution dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait SOLID (single responsibility, open/closed, Liskov substitution") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait SOLID (single responsibility, open/closed, Liskov substitution" sebagai bekal masuk; tanpa bekal itu, SOLID (single responsibility, open/closed, Liskov substitution kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal batas keabsahan uraian tentang SOLID (single responsibility, open/closed, Liskov substitution untuk dipakai pada bab berikutnya, "Perbandingan pendekatan dalam memahami SOLID (single responsibility, open/closed, Liskov substitution". Dalam susunan cabang Pemrograman dan Bahasa Pemrograman, subbab ini menempati simpul yang menghubungkan batas keabsahan uraian tentang SOLID (single responsibility, open/closed, Liskov substitution dengan pakem fungsi yang perlu kata dan saat dijelaskan sudah terlalu besar; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 9: Perbandingan pendekatan dalam memahami SOLID (single responsibility, open/closed, Liskov substitution</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "SOLID: Single hingga Dependency Inversion" (Bidang Ilmu Komputer, cabang Pemrograman dan Bahasa Pemrograman, kelompok Pola Desain dan Kode Bersih). Isi bab bergerak melalui bukti, data, dan contoh pendukung SOLID (single responsibility, open/closed, Liskov substitution; Penerapan SOLID (single responsibility, open/closed, Liskov substitution pada kasus nyata; Salah tafsir yang lazim mengenai SOLID (single responsibility, open/closed, Liskov substitution; Sejarah singkat pemahaman tentang SOLID (single responsibility, open/closed, Liskov substitution. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan perbandingan pendekatan dalam memahami SOLID (single responsibility, open/closed, Liskov substitution sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Bukti, data, dan contoh pendukung SOLID (single responsibility, open/closed, Liskov substitution</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan SOLID (single responsibility, open/closed, Liskov substitution secara tepat dalam rangkaian perbandingan pendekatan dalam memahami SOLID (single responsibility, open/closed, Liskov substitution. Pada akhir subbab, pembaca sanggup membedakan SOLID (single responsibility dari open/closed dan memilih pendekatan yang tepat untuk masing-masing di dalam perbandingan pendekatan dalam memahami SOLID (single responsibility, open/closed, Liskov substitution.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam perbandingan pendekatan dalam memahami SOLID (single responsibility, open/closed, Liskov substitution</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung SOLID (single responsibility pada subbab ini</li>
    <li>Kerangka: S pada SOLID: satu alasan untuk berubah; kerangka kerja terkait: komentar hanya menjelaskan mengapa, bukan apa</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah SOLID (single responsibility, open/closed, Liskov substitution, dibaca persis dalam pakem kelompok Pola Desain dan Kode Bersih: S pada SOLID: satu alasan untuk berubah. Pembaca dikenalkan pada kosakata pokoknya — SOLID (single responsibility; open/closed; liskov substitution — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di perbandingan pendekatan dalam memahami SOLID (single responsibility, open/closed, Liskov substitution, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: angka ajaib diganti konstanta bernama. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks SOLID (single responsibility, open/closed, Liskov substitution.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada SOLID (single responsibility, open/closed, Liskov substitution, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang perbandingan pendekatan dalam memahami SOLID (single responsibility, open/closed, Liskov substitution yang memuat SOLID (single responsibility: diketahui dan ditanyakan ditulis lebih dulu, pakem fungsi yang perlu kata dan saat dijelaskan sudah terlalu besar diterapkan pada SOLID (single responsibility, open/closed, Liskov substitution baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada SOLID (single responsibility diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada SOLID (single responsibility, open/closed, Liskov substitution, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam perbandingan pendekatan dalam memahami SOLID (single responsibility, open/closed, Liskov substitution. Ruang subbab berikutnya ("Penerapan SOLID (single responsibility, open/closed, Liskov substitution pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, SOLID (single responsibility, open/closed, Liskov substitution meletakkan bekal bagi seluruh rangkaian perbandingan pendekatan dalam memahami SOLID (single responsibility, open/closed, Liskov substitution. Ke depan, hasilnya diteruskan ke "Penerapan SOLID (single responsibility, open/closed, Liskov substitution pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Pemrograman dan Bahasa Pemrograman, pokok ini bertumpu pada pakem PEP 8 adalah konvensi gaya Python dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>B. Penerapan SOLID (single responsibility, open/closed, Liskov substitution pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan SOLID (single responsibility, open/closed, Liskov substitution secara tepat dalam rangkaian perbandingan pendekatan dalam memahami SOLID (single responsibility, open/closed, Liskov substitution. Pada akhir subbab, pembaca sanggup membedakan SOLID (single responsibility dari open/closed dan memilih pendekatan yang tepat untuk masing-masing di dalam perbandingan pendekatan dalam memahami SOLID (single responsibility, open/closed, Liskov substitution.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan SOLID (single responsibility dalam perbandingan pendekatan dalam memahami SOLID (single responsibility, open/closed, Liskov substitution</li>
    <li>Pokok open/closed pada subbab ini</li>
    <li>Pokok liskov substitution pada kasus nyata pada subbab ini</li>
    <li>Kerangka: kode baik: mudah dibaca, dipelihara, diperluas; kerangka kerja terkait: angka ajaib diganti konstanta bernama</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: SOLID (single responsibility, open/closed, Liskov substitution dipahami mengikuti pakem kelompok Pola Desain dan Kode Bersih — S pada SOLID: satu alasan untuk berubah. Pembaca dikenalkan pada kosakata pokoknya — SOLID (single responsibility; open/closed; liskov substitution — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di perbandingan pendekatan dalam memahami SOLID (single responsibility, open/closed, Liskov substitution, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada SOLID (single responsibility, open/closed, Liskov substitution bertumpu pada pakem kelompok ini: angka ajaib diganti konstanta bernama. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal SOLID (single responsibility, open/closed, Liskov substitution dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi perbandingan pendekatan dalam memahami SOLID (single responsibility, open/closed, Liskov substitution diambil kasus yang memuat SOLID (single responsibility, lalu SOLID (single responsibility, open/closed, Liskov substitution dikerjakan mengikuti pakem komentar hanya menjelaskan mengapa, bukan apa sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data SOLID (single responsibility dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga SOLID (single responsibility, open/closed, Liskov substitution harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini perbandingan pendekatan dalam memahami SOLID (single responsibility, open/closed, Liskov substitution dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung SOLID (single responsibility, open/closed, Liskov substitution") dan subbab berikutnya ("Salah tafsir yang lazim mengenai SOLID (single responsibility, open/closed, Liskov substitution") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung SOLID (single responsibility, open/closed, Liskov substitution" sebagai bekal masuk; tanpa bekal itu, SOLID (single responsibility, open/closed, Liskov substitution kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai SOLID (single responsibility, open/closed, Liskov substitution", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Pemrograman dan Bahasa Pemrograman, subbab ini menempati simpul yang menghubungkan perbandingan pendekatan dalam memahami SOLID (single responsibility, open/closed, Liskov substitution dengan pakem PEP 8 adalah konvensi gaya Python; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada SOLID (single responsibility, open/closed, Liskov substitution, kekeliruan khas pembaca adalah tertukar antara SOLID (single responsibility dan open/closed, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>C. Salah tafsir yang lazim mengenai SOLID (single responsibility, open/closed, Liskov substitution</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan SOLID (single responsibility, open/closed, Liskov substitution secara tepat dalam rangkaian perbandingan pendekatan dalam memahami SOLID (single responsibility, open/closed, Liskov substitution. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok SOLID (single responsibility tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai SOLID (single responsibility dalam perbandingan pendekatan dalam memahami SOLID (single responsibility, open/closed, Liskov substitution</li>
    <li>Pokok open/closed pada subbab ini</li>
    <li>Pokok liskov substitution pada subbab ini</li>
    <li>Kerangka: PEP 8 adalah konvensi gaya Python; dimensi hitung terkait: S pada SOLID: satu alasan untuk berubah</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: SOLID (single responsibility, open/closed, Liskov substitution dipahami mengikuti pakem kelompok Pola Desain dan Kode Bersih — S pada SOLID: satu alasan untuk berubah. Unsur istilah yang menyusunnya (SOLID (single responsibility; open/closed; liskov substitution) diurai lebih dulu, sebab kekeliruan pada perbandingan pendekatan dalam memahami SOLID (single responsibility, open/closed, Liskov substitution umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada SOLID (single responsibility, open/closed, Liskov substitution bertumpu pada pakem kelompok ini: angka ajaib diganti konstanta bernama. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal SOLID (single responsibility, open/closed, Liskov substitution dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi perbandingan pendekatan dalam memahami SOLID (single responsibility, open/closed, Liskov substitution diambil kasus yang memuat SOLID (single responsibility, lalu SOLID (single responsibility, open/closed, Liskov substitution dikerjakan mengikuti pakem PEP 8 adalah konvensi gaya Python sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data SOLID (single responsibility dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga SOLID (single responsibility, open/closed, Liskov substitution harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam perbandingan pendekatan dalam memahami SOLID (single responsibility, open/closed, Liskov substitution. Ruang subbab sebelumnya ("Penerapan SOLID (single responsibility, open/closed, Liskov substitution pada kasus nyata") dan subbab berikutnya ("Sejarah singkat pemahaman tentang SOLID (single responsibility, open/closed, Liskov substitution") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan SOLID (single responsibility, open/closed, Liskov substitution pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, SOLID (single responsibility, open/closed, Liskov substitution kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang SOLID (single responsibility, open/closed, Liskov substitution", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Pemrograman dan Bahasa Pemrograman, subbab ini menempati simpul yang menghubungkan perbandingan pendekatan dalam memahami SOLID (single responsibility, open/closed, Liskov substitution dengan pakem fungsi yang perlu kata dan saat dijelaskan sudah terlalu besar; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada SOLID (single responsibility, open/closed, Liskov substitution, kekeliruan khas pembaca adalah tertukar antara SOLID (single responsibility dan open/closed, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>D. Sejarah singkat pemahaman tentang SOLID (single responsibility, open/closed, Liskov substitution</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan SOLID (single responsibility, open/closed, Liskov substitution secara tepat dalam rangkaian perbandingan pendekatan dalam memahami SOLID (single responsibility, open/closed, Liskov substitution. Pada akhir subbab, pembaca sanggup membedakan SOLID (single responsibility dari open/closed dan memilih pendekatan yang tepat untuk masing-masing di dalam perbandingan pendekatan dalam memahami SOLID (single responsibility, open/closed, Liskov substitution.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang SOLID (single responsibility dalam perbandingan pendekatan dalam memahami SOLID (single responsibility, open/closed, Liskov substitution</li>
    <li>Pokok open/closed pada subbab ini</li>
    <li>Pokok liskov substitution pada subbab ini</li>
    <li>Kerangka: kode baik: mudah dibaca, dipelihara, diperluas; kerangka kerja terkait: angka ajaib diganti konstanta bernama</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti SOLID (single responsibility, open/closed, Liskov substitution sebagaimana dirumuskan pakem kelompok Pola Desain dan Kode Bersih: S pada SOLID: satu alasan untuk berubah. Unsur istilah yang menyusunnya (SOLID (single responsibility; open/closed; liskov substitution) diurai lebih dulu, sebab kekeliruan pada perbandingan pendekatan dalam memahami SOLID (single responsibility, open/closed, Liskov substitution umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur SOLID (single responsibility, open/closed, Liskov substitution diringkas oleh pakem kelompok berikut: angka ajaib diganti konstanta bernama. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi SOLID (single responsibility, open/closed, Liskov substitution pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus SOLID (single responsibility dari awal sampai akhir: rumusan soal, penerapan pakem kode baik: mudah dibaca, dipelihara, diperluas pada SOLID (single responsibility, open/closed, Liskov substitution, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data SOLID (single responsibility yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang SOLID (single responsibility, open/closed, Liskov substitution dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam perbandingan pendekatan dalam memahami SOLID (single responsibility, open/closed, Liskov substitution. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai SOLID (single responsibility, open/closed, Liskov substitution") dan subbab berikutnya ("Sintesis sementara mengenai SOLID (single responsibility, open/closed, Liskov substitution") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai SOLID (single responsibility, open/closed, Liskov substitution" sebagai bekal masuk; tanpa bekal itu, SOLID (single responsibility, open/closed, Liskov substitution kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai SOLID (single responsibility, open/closed, Liskov substitution", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Pemrograman dan Bahasa Pemrograman ditopang oleh pakem fungsi yang perlu kata dan saat dijelaskan sudah terlalu besar; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil SOLID (single responsibility, open/closed, Liskov substitution sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>E. Sintesis sementara mengenai SOLID (single responsibility, open/closed, Liskov substitution</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan SOLID (single responsibility, open/closed, Liskov substitution secara tepat dalam rangkaian perbandingan pendekatan dalam memahami SOLID (single responsibility, open/closed, Liskov substitution. Pada akhir subbab, pembaca sanggup membedakan SOLID (single responsibility dari open/closed dan memilih pendekatan yang tepat untuk masing-masing di dalam perbandingan pendekatan dalam memahami SOLID (single responsibility, open/closed, Liskov substitution.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai SOLID (single responsibility dalam perbandingan pendekatan dalam memahami SOLID (single responsibility, open/closed, Liskov substitution</li>
    <li>Pokok open/closed pada subbab ini</li>
    <li>Pokok liskov substitution pada subbab ini</li>
    <li>Kerangka: komentar hanya menjelaskan mengapa, bukan apa; kerangka kerja terkait: PEP 8 adalah konvensi gaya Python</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: SOLID (single responsibility, open/closed, Liskov substitution dipahami mengikuti pakem kelompok Pola Desain dan Kode Bersih — S pada SOLID: satu alasan untuk berubah. Istilah penyusunnya — SOLID (single responsibility; open/closed; liskov substitution — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam perbandingan pendekatan dalam memahami SOLID (single responsibility, open/closed, Liskov substitution. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada SOLID (single responsibility, open/closed, Liskov substitution bertumpu pada pakem kelompok ini: kode baik: mudah dibaca, dipelihara, diperluas. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal SOLID (single responsibility, open/closed, Liskov substitution dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi perbandingan pendekatan dalam memahami SOLID (single responsibility, open/closed, Liskov substitution diambil kasus yang memuat SOLID (single responsibility, lalu SOLID (single responsibility, open/closed, Liskov substitution dikerjakan mengikuti pakem komentar hanya menjelaskan mengapa, bukan apa sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data SOLID (single responsibility dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga SOLID (single responsibility, open/closed, Liskov substitution harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam perbandingan pendekatan dalam memahami SOLID (single responsibility, open/closed, Liskov substitution. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang SOLID (single responsibility, open/closed, Liskov substitution") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang SOLID (single responsibility, open/closed, Liskov substitution" sebagai bekal masuk; tanpa bekal itu, SOLID (single responsibility, open/closed, Liskov substitution kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal perbandingan pendekatan dalam memahami SOLID (single responsibility, open/closed, Liskov substitution untuk dipakai pada bab berikutnya, "Besaran dan hubungan kunci pada SOLID (single responsibility, open/closed, Liskov substitution". Dalam susunan cabang Pemrograman dan Bahasa Pemrograman, subbab ini menempati simpul yang menghubungkan perbandingan pendekatan dalam memahami SOLID (single responsibility, open/closed, Liskov substitution dengan pakem fungsi yang perlu kata dan saat dijelaskan sudah terlalu besar; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 10: Besaran dan hubungan kunci pada SOLID (single responsibility, open/closed, Liskov substitution</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "SOLID: Single hingga Dependency Inversion" (Bidang Ilmu Komputer, cabang Pemrograman dan Bahasa Pemrograman, kelompok Pola Desain dan Kode Bersih). Isi bab bergerak melalui besaran penentu dan hubungan dasar SOLID (single responsibility, open/closed, Liskov substitution; Batas keabsahan dan kegagalan model SOLID (single responsibility, open/closed, Liskov substitution; Salah tafsir yang lazim mengenai SOLID (single responsibility, open/closed, Liskov substitution; Pertanyaan terbuka terkait SOLID (single responsibility, open/closed, Liskov substitution. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan besaran dan hubungan kunci pada SOLID (single responsibility, open/closed, Liskov substitution sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar SOLID (single responsibility, open/closed, Liskov substitution</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan SOLID (single responsibility, open/closed, Liskov substitution secara tepat dalam rangkaian besaran dan hubungan kunci pada SOLID (single responsibility, open/closed, Liskov substitution. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil SOLID (single responsibility dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam besaran dan hubungan kunci pada SOLID (single responsibility, open/closed, Liskov substitution</li>
    <li>Pokok hubungan dasar SOLID (single responsibility pada subbab ini</li>
    <li>Pokok open/closed pada subbab ini</li>
    <li>Kerangka: S pada SOLID: satu alasan untuk berubah; kerangka kerja terkait: fungsi yang perlu kata dan saat dijelaskan sudah terlalu besar</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: SOLID (single responsibility, open/closed, Liskov substitution dipahami mengikuti pakem kelompok Pola Desain dan Kode Bersih — S pada SOLID: satu alasan untuk berubah. Istilah penyusunnya — SOLID (single responsibility; open/closed; liskov substitution — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam besaran dan hubungan kunci pada SOLID (single responsibility, open/closed, Liskov substitution. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada SOLID (single responsibility, open/closed, Liskov substitution bertumpu pada pakem kelompok ini: komentar hanya menjelaskan mengapa, bukan apa. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal SOLID (single responsibility, open/closed, Liskov substitution dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi besaran dan hubungan kunci pada SOLID (single responsibility, open/closed, Liskov substitution diambil kasus yang memuat SOLID (single responsibility, lalu SOLID (single responsibility, open/closed, Liskov substitution dikerjakan mengikuti pakem PEP 8 adalah konvensi gaya Python sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data SOLID (single responsibility dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga SOLID (single responsibility, open/closed, Liskov substitution harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam besaran dan hubungan kunci pada SOLID (single responsibility, open/closed, Liskov substitution. Ruang subbab berikutnya ("Batas keabsahan dan kegagalan model SOLID (single responsibility, open/closed, Liskov substitution") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, SOLID (single responsibility, open/closed, Liskov substitution meletakkan bekal bagi seluruh rangkaian besaran dan hubungan kunci pada SOLID (single responsibility, open/closed, Liskov substitution. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model SOLID (single responsibility, open/closed, Liskov substitution", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Pemrograman dan Bahasa Pemrograman, subbab ini menempati simpul yang menghubungkan besaran dan hubungan kunci pada SOLID (single responsibility, open/closed, Liskov substitution dengan pakem kode baik: mudah dibaca, dipelihara, diperluas; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada SOLID (single responsibility, open/closed, Liskov substitution, kekeliruan khas pembaca adalah tertukar antara SOLID (single responsibility dan open/closed, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>B. Batas keabsahan dan kegagalan model SOLID (single responsibility, open/closed, Liskov substitution</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan SOLID (single responsibility, open/closed, Liskov substitution secara tepat dalam rangkaian besaran dan hubungan kunci pada SOLID (single responsibility, open/closed, Liskov substitution. Pada akhir subbab, pembaca sanggup membedakan SOLID (single responsibility dari open/closed dan memilih pendekatan yang tepat untuk masing-masing di dalam besaran dan hubungan kunci pada SOLID (single responsibility, open/closed, Liskov substitution.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam besaran dan hubungan kunci pada SOLID (single responsibility, open/closed, Liskov substitution</li>
    <li>Pokok kegagalan model SOLID (single responsibility pada subbab ini</li>
    <li>Pokok open/closed pada subbab ini</li>
    <li>Kerangka: fungsi yang perlu kata dan saat dijelaskan sudah terlalu besar; kerangka kerja terkait: angka ajaib diganti konstanta bernama</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah SOLID (single responsibility, open/closed, Liskov substitution, dibaca persis dalam pakem kelompok Pola Desain dan Kode Bersih: S pada SOLID: satu alasan untuk berubah. Pembaca dikenalkan pada kosakata pokoknya — SOLID (single responsibility; open/closed; liskov substitution — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di besaran dan hubungan kunci pada SOLID (single responsibility, open/closed, Liskov substitution, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: PEP 8 adalah konvensi gaya Python. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks SOLID (single responsibility, open/closed, Liskov substitution.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada SOLID (single responsibility, open/closed, Liskov substitution, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang besaran dan hubungan kunci pada SOLID (single responsibility, open/closed, Liskov substitution yang memuat SOLID (single responsibility: diketahui dan ditanyakan ditulis lebih dulu, pakem kode baik: mudah dibaca, dipelihara, diperluas diterapkan pada SOLID (single responsibility, open/closed, Liskov substitution baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada SOLID (single responsibility diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada SOLID (single responsibility, open/closed, Liskov substitution, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam besaran dan hubungan kunci pada SOLID (single responsibility, open/closed, Liskov substitution. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar SOLID (single responsibility, open/closed, Liskov substitution") dan subbab berikutnya ("Salah tafsir yang lazim mengenai SOLID (single responsibility, open/closed, Liskov substitution") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar SOLID (single responsibility, open/closed, Liskov substitution" sebagai bekal masuk; tanpa bekal itu, SOLID (single responsibility, open/closed, Liskov substitution kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai SOLID (single responsibility, open/closed, Liskov substitution", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Pemrograman dan Bahasa Pemrograman, pokok ini bertumpu pada pakem angka ajaib diganti konstanta bernama dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>C. Salah tafsir yang lazim mengenai SOLID (single responsibility, open/closed, Liskov substitution</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan SOLID (single responsibility, open/closed, Liskov substitution secara tepat dalam rangkaian besaran dan hubungan kunci pada SOLID (single responsibility, open/closed, Liskov substitution. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil SOLID (single responsibility dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai SOLID (single responsibility dalam besaran dan hubungan kunci pada SOLID (single responsibility, open/closed, Liskov substitution</li>
    <li>Pokok open/closed pada subbab ini</li>
    <li>Pokok liskov substitution pada subbab ini</li>
    <li>Kerangka: kode baik: mudah dibaca, dipelihara, diperluas; dimensi hitung terkait: komentar hanya menjelaskan mengapa, bukan apa</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: SOLID (single responsibility, open/closed, Liskov substitution dipahami mengikuti pakem kelompok Pola Desain dan Kode Bersih — S pada SOLID: satu alasan untuk berubah. Unsur istilah yang menyusunnya (SOLID (single responsibility; open/closed; liskov substitution) diurai lebih dulu, sebab kekeliruan pada besaran dan hubungan kunci pada SOLID (single responsibility, open/closed, Liskov substitution umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada SOLID (single responsibility, open/closed, Liskov substitution bertumpu pada pakem kelompok ini: komentar hanya menjelaskan mengapa, bukan apa. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal SOLID (single responsibility, open/closed, Liskov substitution dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi besaran dan hubungan kunci pada SOLID (single responsibility, open/closed, Liskov substitution diambil kasus yang memuat SOLID (single responsibility, lalu SOLID (single responsibility, open/closed, Liskov substitution dikerjakan mengikuti pakem fungsi yang perlu kata dan saat dijelaskan sudah terlalu besar sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data SOLID (single responsibility dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga SOLID (single responsibility, open/closed, Liskov substitution harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam besaran dan hubungan kunci pada SOLID (single responsibility, open/closed, Liskov substitution. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model SOLID (single responsibility, open/closed, Liskov substitution") dan subbab berikutnya ("Pertanyaan terbuka terkait SOLID (single responsibility, open/closed, Liskov substitution") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model SOLID (single responsibility, open/closed, Liskov substitution" sebagai bekal masuk; tanpa bekal itu, SOLID (single responsibility, open/closed, Liskov substitution kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait SOLID (single responsibility, open/closed, Liskov substitution", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Pemrograman dan Bahasa Pemrograman, subbab ini menempati simpul yang menghubungkan besaran dan hubungan kunci pada SOLID (single responsibility, open/closed, Liskov substitution dengan pakem angka ajaib diganti konstanta bernama; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada SOLID (single responsibility, open/closed, Liskov substitution, kekeliruan khas pembaca adalah tertukar antara SOLID (single responsibility dan open/closed, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>D. Pertanyaan terbuka terkait SOLID (single responsibility, open/closed, Liskov substitution</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan SOLID (single responsibility, open/closed, Liskov substitution secara tepat dalam rangkaian besaran dan hubungan kunci pada SOLID (single responsibility, open/closed, Liskov substitution. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok SOLID (single responsibility tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait SOLID (single responsibility dalam besaran dan hubungan kunci pada SOLID (single responsibility, open/closed, Liskov substitution</li>
    <li>Pokok open/closed pada subbab ini</li>
    <li>Pokok liskov substitution pada subbab ini</li>
    <li>Kerangka: fungsi yang perlu kata dan saat dijelaskan sudah terlalu besar; kerangka kerja terkait: angka ajaib diganti konstanta bernama</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah SOLID (single responsibility, open/closed, Liskov substitution, dibaca persis dalam pakem kelompok Pola Desain dan Kode Bersih: S pada SOLID: satu alasan untuk berubah. Pembaca dikenalkan pada kosakata pokoknya — SOLID (single responsibility; open/closed; liskov substitution — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di besaran dan hubungan kunci pada SOLID (single responsibility, open/closed, Liskov substitution, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: kode baik: mudah dibaca, dipelihara, diperluas. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks SOLID (single responsibility, open/closed, Liskov substitution.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada SOLID (single responsibility, open/closed, Liskov substitution, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang besaran dan hubungan kunci pada SOLID (single responsibility, open/closed, Liskov substitution yang memuat SOLID (single responsibility: diketahui dan ditanyakan ditulis lebih dulu, pakem fungsi yang perlu kata dan saat dijelaskan sudah terlalu besar diterapkan pada SOLID (single responsibility, open/closed, Liskov substitution baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada SOLID (single responsibility diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada SOLID (single responsibility, open/closed, Liskov substitution, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam besaran dan hubungan kunci pada SOLID (single responsibility, open/closed, Liskov substitution. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai SOLID (single responsibility, open/closed, Liskov substitution") dan subbab berikutnya ("Sejarah singkat pemahaman tentang SOLID (single responsibility, open/closed, Liskov substitution") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai SOLID (single responsibility, open/closed, Liskov substitution" sebagai bekal masuk; tanpa bekal itu, SOLID (single responsibility, open/closed, Liskov substitution kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang SOLID (single responsibility, open/closed, Liskov substitution", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Pemrograman dan Bahasa Pemrograman, pokok ini bertumpu pada pakem angka ajaib diganti konstanta bernama dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>E. Sejarah singkat pemahaman tentang SOLID (single responsibility, open/closed, Liskov substitution</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan SOLID (single responsibility, open/closed, Liskov substitution secara tepat dalam rangkaian besaran dan hubungan kunci pada SOLID (single responsibility, open/closed, Liskov substitution. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil SOLID (single responsibility dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang SOLID (single responsibility dalam besaran dan hubungan kunci pada SOLID (single responsibility, open/closed, Liskov substitution</li>
    <li>Pokok open/closed pada subbab ini</li>
    <li>Pokok liskov substitution pada subbab ini</li>
    <li>Kerangka: S pada SOLID: satu alasan untuk berubah; kerangka kerja terkait: kode baik: mudah dibaca, dipelihara, diperluas</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah SOLID (single responsibility, open/closed, Liskov substitution, dibaca persis dalam pakem kelompok Pola Desain dan Kode Bersih: S pada SOLID: satu alasan untuk berubah. Pembaca dikenalkan pada kosakata pokoknya — SOLID (single responsibility; open/closed; liskov substitution — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di besaran dan hubungan kunci pada SOLID (single responsibility, open/closed, Liskov substitution, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: angka ajaib diganti konstanta bernama. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks SOLID (single responsibility, open/closed, Liskov substitution.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada SOLID (single responsibility, open/closed, Liskov substitution, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang besaran dan hubungan kunci pada SOLID (single responsibility, open/closed, Liskov substitution yang memuat SOLID (single responsibility: diketahui dan ditanyakan ditulis lebih dulu, pakem komentar hanya menjelaskan mengapa, bukan apa diterapkan pada SOLID (single responsibility, open/closed, Liskov substitution baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada SOLID (single responsibility diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada SOLID (single responsibility, open/closed, Liskov substitution, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam besaran dan hubungan kunci pada SOLID (single responsibility, open/closed, Liskov substitution. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait SOLID (single responsibility, open/closed, Liskov substitution") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam SOLID (single responsibility, open/closed, Liskov substitution") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait SOLID (single responsibility, open/closed, Liskov substitution" sebagai bekal masuk; tanpa bekal itu, SOLID (single responsibility, open/closed, Liskov substitution kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam SOLID (single responsibility, open/closed, Liskov substitution", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Pemrograman dan Bahasa Pemrograman, pokok ini bertumpu pada pakem PEP 8 adalah konvensi gaya Python dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>F. Perbandingan dengan pendekatan lain dalam SOLID (single responsibility, open/closed, Liskov substitution</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan SOLID (single responsibility, open/closed, Liskov substitution secara tepat dalam rangkaian besaran dan hubungan kunci pada SOLID (single responsibility, open/closed, Liskov substitution. Pada akhir subbab, pembaca sanggup membedakan SOLID (single responsibility dari open/closed dan memilih pendekatan yang tepat untuk masing-masing di dalam besaran dan hubungan kunci pada SOLID (single responsibility, open/closed, Liskov substitution.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam SOLID (single responsibility dalam besaran dan hubungan kunci pada SOLID (single responsibility, open/closed, Liskov substitution</li>
    <li>Pokok open/closed pada subbab ini</li>
    <li>Pokok liskov substitution pada subbab ini</li>
    <li>Kerangka: angka ajaib diganti konstanta bernama; dimensi hitung terkait: fungsi yang perlu kata dan saat dijelaskan sudah terlalu besar</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah SOLID (single responsibility, open/closed, Liskov substitution, dibaca persis dalam pakem kelompok Pola Desain dan Kode Bersih: S pada SOLID: satu alasan untuk berubah. Istilah penyusunnya — SOLID (single responsibility; open/closed; liskov substitution — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam besaran dan hubungan kunci pada SOLID (single responsibility, open/closed, Liskov substitution. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: komentar hanya menjelaskan mengapa, bukan apa. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks SOLID (single responsibility, open/closed, Liskov substitution.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada SOLID (single responsibility, open/closed, Liskov substitution, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang besaran dan hubungan kunci pada SOLID (single responsibility, open/closed, Liskov substitution yang memuat SOLID (single responsibility: diketahui dan ditanyakan ditulis lebih dulu, pakem angka ajaib diganti konstanta bernama diterapkan pada SOLID (single responsibility, open/closed, Liskov substitution baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada SOLID (single responsibility diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada SOLID (single responsibility, open/closed, Liskov substitution, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam besaran dan hubungan kunci pada SOLID (single responsibility, open/closed, Liskov substitution. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang SOLID (single responsibility, open/closed, Liskov substitution") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang SOLID (single responsibility, open/closed, Liskov substitution" sebagai bekal masuk; tanpa bekal itu, SOLID (single responsibility, open/closed, Liskov substitution kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal besaran dan hubungan kunci pada SOLID (single responsibility, open/closed, Liskov substitution untuk dipakai pada bab berikutnya, "Aplikasi (maintainable code, refactoring)". Pada peta cabang Pemrograman dan Bahasa Pemrograman, pokok ini bertumpu pada pakem PEP 8 adalah konvensi gaya Python dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 11: Aplikasi (maintainable code, refactoring)</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "SOLID: Single hingga Dependency Inversion" (Bidang Ilmu Komputer, cabang Pemrograman dan Bahasa Pemrograman, kelompok Pola Desain dan Kode Bersih). Isi bab bergerak melalui besaran penentu dan hubungan dasar aplikasi (maintainable code, refactoring); Mekanisme aplikasi (maintainable code, refactoring) langkah demi langkah; Penerapan aplikasi (maintainable code, refactoring) pada kasus nyata; Batas keabsahan dan kegagalan model aplikasi (maintainable code, refactoring). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan aplikasi (maintainable code, refactoring) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar aplikasi (maintainable code, refactoring)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (maintainable code, refactoring) secara tepat dalam rangkaian aplikasi (maintainable code, refactoring). Pada akhir subbab, pembaca sanggup membedakan aplikasi (maintainable code dari refactoring) dan memilih pendekatan yang tepat untuk masing-masing di dalam aplikasi (maintainable code, refactoring).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam aplikasi (maintainable code, refactoring)</li>
    <li>Pokok hubungan dasar aplikasi (maintainable code pada subbab ini</li>
    <li>Pokok refactoring) pada subbab ini</li>
    <li>Kerangka: kode baik: mudah dibaca, dipelihara, diperluas; dimensi hitung terkait: komentar hanya menjelaskan mengapa, bukan apa</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi (maintainable code, refactoring) dipahami mengikuti pakem kelompok Pola Desain dan Kode Bersih — angka ajaib diganti konstanta bernama. Unsur istilah yang menyusunnya (aplikasi (maintainable code; refactoring)) diurai lebih dulu, sebab kekeliruan pada aplikasi (maintainable code, refactoring) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi (maintainable code, refactoring) bertumpu pada pakem kelompok ini: kode baik: mudah dibaca, dipelihara, diperluas. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi (maintainable code, refactoring) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi aplikasi (maintainable code, refactoring) diambil kasus yang memuat aplikasi (maintainable code, lalu aplikasi (maintainable code, refactoring) dikerjakan mengikuti pakem S pada SOLID: satu alasan untuk berubah sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi (maintainable code dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi (maintainable code, refactoring) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini aplikasi (maintainable code, refactoring) dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Mekanisme aplikasi (maintainable code, refactoring) langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, aplikasi (maintainable code, refactoring) meletakkan bekal bagi seluruh rangkaian aplikasi (maintainable code, refactoring). Ke depan, hasilnya diteruskan ke "Mekanisme aplikasi (maintainable code, refactoring) langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Pemrograman dan Bahasa Pemrograman, subbab ini menempati simpul yang menghubungkan aplikasi (maintainable code, refactoring) dengan pakem komentar hanya menjelaskan mengapa, bukan apa; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada aplikasi (maintainable code, refactoring), kekeliruan khas pembaca adalah tertukar antara aplikasi (maintainable code dan refactoring), serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>B. Mekanisme aplikasi (maintainable code, refactoring) langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (maintainable code, refactoring) secara tepat dalam rangkaian aplikasi (maintainable code, refactoring). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok aplikasi (maintainable code tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme aplikasi (maintainable code dalam aplikasi (maintainable code, refactoring)</li>
    <li>Pokok refactoring) langkah demi langkah pada subbab ini</li>
    <li>Kerangka: angka ajaib diganti konstanta bernama; dimensi hitung terkait: komentar hanya menjelaskan mengapa, bukan apa</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi (maintainable code, refactoring) dipahami mengikuti pakem kelompok Pola Desain dan Kode Bersih — S pada SOLID: satu alasan untuk berubah. Pembaca dikenalkan pada kosakata pokoknya — aplikasi (maintainable code; refactoring) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di aplikasi (maintainable code, refactoring), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi (maintainable code, refactoring) bertumpu pada pakem kelompok ini: kode baik: mudah dibaca, dipelihara, diperluas. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi (maintainable code, refactoring) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi aplikasi (maintainable code, refactoring) diambil kasus yang memuat aplikasi (maintainable code, lalu aplikasi (maintainable code, refactoring) dikerjakan mengikuti pakem komentar hanya menjelaskan mengapa, bukan apa sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi (maintainable code dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi (maintainable code, refactoring) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam aplikasi (maintainable code, refactoring). Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar aplikasi (maintainable code, refactoring)") dan subbab berikutnya ("Penerapan aplikasi (maintainable code, refactoring) pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar aplikasi (maintainable code, refactoring)" sebagai bekal masuk; tanpa bekal itu, aplikasi (maintainable code, refactoring) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan aplikasi (maintainable code, refactoring) pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Pemrograman dan Bahasa Pemrograman, subbab ini menempati simpul yang menghubungkan aplikasi (maintainable code, refactoring) dengan pakem fungsi yang perlu kata dan saat dijelaskan sudah terlalu besar; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada aplikasi (maintainable code, refactoring), kekeliruan khas pembaca adalah tertukar antara aplikasi (maintainable code dan refactoring), serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>C. Penerapan aplikasi (maintainable code, refactoring) pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (maintainable code, refactoring) secara tepat dalam rangkaian aplikasi (maintainable code, refactoring). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil aplikasi (maintainable code dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan aplikasi (maintainable code dalam aplikasi (maintainable code, refactoring)</li>
    <li>Pokok refactoring) pada kasus nyata pada subbab ini</li>
    <li>Kerangka: angka ajaib diganti konstanta bernama; kerangka kerja terkait: PEP 8 adalah konvensi gaya Python</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi (maintainable code, refactoring), dibaca persis dalam pakem kelompok Pola Desain dan Kode Bersih: kode baik: mudah dibaca, dipelihara, diperluas. Unsur istilah yang menyusunnya (aplikasi (maintainable code; refactoring)) diurai lebih dulu, sebab kekeliruan pada aplikasi (maintainable code, refactoring) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: angka ajaib diganti konstanta bernama. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi (maintainable code, refactoring).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi (maintainable code, refactoring), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang aplikasi (maintainable code, refactoring) yang memuat aplikasi (maintainable code: diketahui dan ditanyakan ditulis lebih dulu, pakem komentar hanya menjelaskan mengapa, bukan apa diterapkan pada aplikasi (maintainable code, refactoring) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi (maintainable code diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi (maintainable code, refactoring), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam aplikasi (maintainable code, refactoring). Ruang subbab sebelumnya ("Mekanisme aplikasi (maintainable code, refactoring) langkah demi langkah") dan subbab berikutnya ("Batas keabsahan dan kegagalan model aplikasi (maintainable code, refactoring)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme aplikasi (maintainable code, refactoring) langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, aplikasi (maintainable code, refactoring) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model aplikasi (maintainable code, refactoring)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Pemrograman dan Bahasa Pemrograman, pokok ini bertumpu pada pakem PEP 8 adalah konvensi gaya Python dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada aplikasi (maintainable code, refactoring) ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (angka ajaib diganti konstanta bernama); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>D. Batas keabsahan dan kegagalan model aplikasi (maintainable code, refactoring)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (maintainable code, refactoring) secara tepat dalam rangkaian aplikasi (maintainable code, refactoring). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai aplikasi (maintainable code — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam aplikasi (maintainable code, refactoring)</li>
    <li>Pokok kegagalan model aplikasi (maintainable code pada subbab ini</li>
    <li>Pokok refactoring) pada subbab ini</li>
    <li>Kerangka: fungsi yang perlu kata dan saat dijelaskan sudah terlalu besar; kerangka kerja terkait: S pada SOLID: satu alasan untuk berubah</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aplikasi (maintainable code, refactoring) sebagaimana dirumuskan pakem kelompok Pola Desain dan Kode Bersih: angka ajaib diganti konstanta bernama. Pembaca dikenalkan pada kosakata pokoknya — aplikasi (maintainable code; refactoring) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di aplikasi (maintainable code, refactoring), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aplikasi (maintainable code, refactoring) diringkas oleh pakem kelompok berikut: kode baik: mudah dibaca, dipelihara, diperluas. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aplikasi (maintainable code, refactoring) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aplikasi (maintainable code dari awal sampai akhir: rumusan soal, penerapan pakem fungsi yang perlu kata dan saat dijelaskan sudah terlalu besar pada aplikasi (maintainable code, refactoring), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aplikasi (maintainable code yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aplikasi (maintainable code, refactoring) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini aplikasi (maintainable code, refactoring) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Penerapan aplikasi (maintainable code, refactoring) pada kasus nyata") dan subbab berikutnya ("Salah tafsir yang lazim mengenai aplikasi (maintainable code, refactoring)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan aplikasi (maintainable code, refactoring) pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, aplikasi (maintainable code, refactoring) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai aplikasi (maintainable code, refactoring)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Pemrograman dan Bahasa Pemrograman ditopang oleh pakem komentar hanya menjelaskan mengapa, bukan apa; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aplikasi (maintainable code, refactoring) sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>E. Salah tafsir yang lazim mengenai aplikasi (maintainable code, refactoring)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (maintainable code, refactoring) secara tepat dalam rangkaian aplikasi (maintainable code, refactoring). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil aplikasi (maintainable code dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai aplikasi (maintainable code dalam aplikasi (maintainable code, refactoring)</li>
    <li>Pokok refactoring) pada subbab ini</li>
    <li>Kerangka: kode baik: mudah dibaca, dipelihara, diperluas; dimensi hitung terkait: komentar hanya menjelaskan mengapa, bukan apa</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi (maintainable code, refactoring) dipahami mengikuti pakem kelompok Pola Desain dan Kode Bersih — PEP 8 adalah konvensi gaya Python. Pembaca dikenalkan pada kosakata pokoknya — aplikasi (maintainable code; refactoring) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di aplikasi (maintainable code, refactoring), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi (maintainable code, refactoring) bertumpu pada pakem kelompok ini: fungsi yang perlu kata dan saat dijelaskan sudah terlalu besar. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi (maintainable code, refactoring) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi aplikasi (maintainable code, refactoring) diambil kasus yang memuat aplikasi (maintainable code, lalu aplikasi (maintainable code, refactoring) dikerjakan mengikuti pakem kode baik: mudah dibaca, dipelihara, diperluas sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi (maintainable code dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi (maintainable code, refactoring) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini aplikasi (maintainable code, refactoring) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model aplikasi (maintainable code, refactoring)") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam aplikasi (maintainable code, refactoring)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model aplikasi (maintainable code, refactoring)" sebagai bekal masuk; tanpa bekal itu, aplikasi (maintainable code, refactoring) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam aplikasi (maintainable code, refactoring)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Pemrograman dan Bahasa Pemrograman, subbab ini menempati simpul yang menghubungkan aplikasi (maintainable code, refactoring) dengan pakem angka ajaib diganti konstanta bernama; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada aplikasi (maintainable code, refactoring), kekeliruan khas pembaca adalah tertukar antara aplikasi (maintainable code dan refactoring), serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>F. Perbandingan dengan pendekatan lain dalam aplikasi (maintainable code, refactoring)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (maintainable code, refactoring) secara tepat dalam rangkaian aplikasi (maintainable code, refactoring). Pada akhir subbab, pembaca sanggup membedakan aplikasi (maintainable code dari refactoring) dan memilih pendekatan yang tepat untuk masing-masing di dalam aplikasi (maintainable code, refactoring).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam aplikasi (maintainable code dalam aplikasi (maintainable code, refactoring)</li>
    <li>Pokok refactoring) pada subbab ini</li>
    <li>Kerangka: kode baik: mudah dibaca, dipelihara, diperluas; kerangka kerja terkait: angka ajaib diganti konstanta bernama</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi (maintainable code, refactoring), dibaca persis dalam pakem kelompok Pola Desain dan Kode Bersih: komentar hanya menjelaskan mengapa, bukan apa. Unsur istilah yang menyusunnya (aplikasi (maintainable code; refactoring)) diurai lebih dulu, sebab kekeliruan pada aplikasi (maintainable code, refactoring) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: fungsi yang perlu kata dan saat dijelaskan sudah terlalu besar. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi (maintainable code, refactoring).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi (maintainable code, refactoring), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang aplikasi (maintainable code, refactoring) yang memuat aplikasi (maintainable code: diketahui dan ditanyakan ditulis lebih dulu, pakem S pada SOLID: satu alasan untuk berubah diterapkan pada aplikasi (maintainable code, refactoring) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi (maintainable code diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi (maintainable code, refactoring), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam aplikasi (maintainable code, refactoring). Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai aplikasi (maintainable code, refactoring)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai aplikasi (maintainable code, refactoring)" sebagai bekal masuk; tanpa bekal itu, aplikasi (maintainable code, refactoring) kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal aplikasi (maintainable code, refactoring) untuk dipakai pada bab berikutnya, "Contoh penerapan gagasan aplikasi (maintainable code, refactoring)". Pada peta cabang Pemrograman dan Bahasa Pemrograman, pokok ini bertumpu pada pakem kode baik: mudah dibaca, dipelihara, diperluas dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 12: Contoh penerapan gagasan aplikasi (maintainable code, refactoring)</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "SOLID: Single hingga Dependency Inversion" (Bidang Ilmu Komputer, cabang Pemrograman dan Bahasa Pemrograman, kelompok Pola Desain dan Kode Bersih). Isi bab bergerak melalui pengertian aplikasi (maintainable code, refactoring) dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar aplikasi (maintainable code, refactoring); Bukti, data, dan contoh pendukung aplikasi (maintainable code, refactoring); Penerapan aplikasi (maintainable code, refactoring) pada kasus nyata. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan contoh penerapan gagasan aplikasi (maintainable code, refactoring) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian aplikasi (maintainable code, refactoring) dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (maintainable code, refactoring) secara tepat dalam rangkaian contoh penerapan gagasan aplikasi (maintainable code, refactoring). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai aplikasi (maintainable code — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian aplikasi (maintainable code dalam contoh penerapan gagasan aplikasi (maintainable code, refactoring)</li>
    <li>Pokok refactoring) pada subbab ini</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: komentar hanya menjelaskan mengapa, bukan apa; kerangka kerja terkait: kode baik: mudah dibaca, dipelihara, diperluas</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi (maintainable code, refactoring), dibaca persis dalam pakem kelompok Pola Desain dan Kode Bersih: komentar hanya menjelaskan mengapa, bukan apa. Istilah penyusunnya — aplikasi (maintainable code; refactoring) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam contoh penerapan gagasan aplikasi (maintainable code, refactoring). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: kode baik: mudah dibaca, dipelihara, diperluas. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi (maintainable code, refactoring).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi (maintainable code, refactoring), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang contoh penerapan gagasan aplikasi (maintainable code, refactoring) yang memuat aplikasi (maintainable code: diketahui dan ditanyakan ditulis lebih dulu, pakem angka ajaib diganti konstanta bernama diterapkan pada aplikasi (maintainable code, refactoring) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi (maintainable code diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi (maintainable code, refactoring), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini contoh penerapan gagasan aplikasi (maintainable code, refactoring) dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar aplikasi (maintainable code, refactoring)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, aplikasi (maintainable code, refactoring) meletakkan bekal bagi seluruh rangkaian contoh penerapan gagasan aplikasi (maintainable code, refactoring). Ke depan, hasilnya diteruskan ke "Besaran penentu dan hubungan dasar aplikasi (maintainable code, refactoring)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Pemrograman dan Bahasa Pemrograman, pokok ini bertumpu pada pakem S pada SOLID: satu alasan untuk berubah dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar aplikasi (maintainable code, refactoring)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (maintainable code, refactoring) secara tepat dalam rangkaian contoh penerapan gagasan aplikasi (maintainable code, refactoring). Pada akhir subbab, pembaca sanggup membedakan aplikasi (maintainable code dari refactoring) dan memilih pendekatan yang tepat untuk masing-masing di dalam contoh penerapan gagasan aplikasi (maintainable code, refactoring).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam contoh penerapan gagasan aplikasi (maintainable code, refactoring)</li>
    <li>Pokok hubungan dasar aplikasi (maintainable code pada subbab ini</li>
    <li>Pokok refactoring) pada subbab ini</li>
    <li>Kerangka: komentar hanya menjelaskan mengapa, bukan apa; dimensi hitung terkait: kode baik: mudah dibaca, dipelihara, diperluas</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aplikasi (maintainable code, refactoring) sebagaimana dirumuskan pakem kelompok Pola Desain dan Kode Bersih: S pada SOLID: satu alasan untuk berubah. Unsur istilah yang menyusunnya (aplikasi (maintainable code; refactoring)) diurai lebih dulu, sebab kekeliruan pada contoh penerapan gagasan aplikasi (maintainable code, refactoring) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aplikasi (maintainable code, refactoring) diringkas oleh pakem kelompok berikut: angka ajaib diganti konstanta bernama. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aplikasi (maintainable code, refactoring) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aplikasi (maintainable code dari awal sampai akhir: rumusan soal, penerapan pakem fungsi yang perlu kata dan saat dijelaskan sudah terlalu besar pada aplikasi (maintainable code, refactoring), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aplikasi (maintainable code yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aplikasi (maintainable code, refactoring) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam contoh penerapan gagasan aplikasi (maintainable code, refactoring). Ruang subbab sebelumnya ("Pengertian aplikasi (maintainable code, refactoring) dan kedudukannya dalam bab ini") dan subbab berikutnya ("Bukti, data, dan contoh pendukung aplikasi (maintainable code, refactoring)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian aplikasi (maintainable code, refactoring) dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, aplikasi (maintainable code, refactoring) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung aplikasi (maintainable code, refactoring)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Pemrograman dan Bahasa Pemrograman ditopang oleh pakem komentar hanya menjelaskan mengapa, bukan apa; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aplikasi (maintainable code, refactoring) sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada aplikasi (maintainable code, refactoring) rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam contoh penerapan gagasan aplikasi (maintainable code, refactoring). Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem angka ajaib diganti konstanta bernama, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>C. Bukti, data, dan contoh pendukung aplikasi (maintainable code, refactoring)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (maintainable code, refactoring) secara tepat dalam rangkaian contoh penerapan gagasan aplikasi (maintainable code, refactoring). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai aplikasi (maintainable code — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam contoh penerapan gagasan aplikasi (maintainable code, refactoring)</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung aplikasi (maintainable code pada subbab ini</li>
    <li>Kerangka: angka ajaib diganti konstanta bernama; kerangka kerja terkait: PEP 8 adalah konvensi gaya Python</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi (maintainable code, refactoring) dipahami mengikuti pakem kelompok Pola Desain dan Kode Bersih — kode baik: mudah dibaca, dipelihara, diperluas. Unsur istilah yang menyusunnya (aplikasi (maintainable code; refactoring)) diurai lebih dulu, sebab kekeliruan pada contoh penerapan gagasan aplikasi (maintainable code, refactoring) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi (maintainable code, refactoring) bertumpu pada pakem kelompok ini: PEP 8 adalah konvensi gaya Python. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi (maintainable code, refactoring) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi contoh penerapan gagasan aplikasi (maintainable code, refactoring) diambil kasus yang memuat aplikasi (maintainable code, lalu aplikasi (maintainable code, refactoring) dikerjakan mengikuti pakem komentar hanya menjelaskan mengapa, bukan apa sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi (maintainable code dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi (maintainable code, refactoring) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini contoh penerapan gagasan aplikasi (maintainable code, refactoring) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar aplikasi (maintainable code, refactoring)") dan subbab berikutnya ("Penerapan aplikasi (maintainable code, refactoring) pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar aplikasi (maintainable code, refactoring)" sebagai bekal masuk; tanpa bekal itu, aplikasi (maintainable code, refactoring) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan aplikasi (maintainable code, refactoring) pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Pemrograman dan Bahasa Pemrograman, subbab ini menempati simpul yang menghubungkan contoh penerapan gagasan aplikasi (maintainable code, refactoring) dengan pakem angka ajaib diganti konstanta bernama; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>D. Penerapan aplikasi (maintainable code, refactoring) pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (maintainable code, refactoring) secara tepat dalam rangkaian contoh penerapan gagasan aplikasi (maintainable code, refactoring). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok aplikasi (maintainable code tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan aplikasi (maintainable code dalam contoh penerapan gagasan aplikasi (maintainable code, refactoring)</li>
    <li>Pokok refactoring) pada kasus nyata pada subbab ini</li>
    <li>Kerangka: PEP 8 adalah konvensi gaya Python; kerangka kerja terkait: S pada SOLID: satu alasan untuk berubah</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi (maintainable code, refactoring) dipahami mengikuti pakem kelompok Pola Desain dan Kode Bersih — angka ajaib diganti konstanta bernama. Istilah penyusunnya — aplikasi (maintainable code; refactoring) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam contoh penerapan gagasan aplikasi (maintainable code, refactoring). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi (maintainable code, refactoring) bertumpu pada pakem kelompok ini: fungsi yang perlu kata dan saat dijelaskan sudah terlalu besar. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi (maintainable code, refactoring) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi contoh penerapan gagasan aplikasi (maintainable code, refactoring) diambil kasus yang memuat aplikasi (maintainable code, lalu aplikasi (maintainable code, refactoring) dikerjakan mengikuti pakem komentar hanya menjelaskan mengapa, bukan apa sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi (maintainable code dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi (maintainable code, refactoring) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam contoh penerapan gagasan aplikasi (maintainable code, refactoring). Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung aplikasi (maintainable code, refactoring)") dan subbab berikutnya ("Pertanyaan terbuka terkait aplikasi (maintainable code, refactoring)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung aplikasi (maintainable code, refactoring)" sebagai bekal masuk; tanpa bekal itu, aplikasi (maintainable code, refactoring) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait aplikasi (maintainable code, refactoring)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Pemrograman dan Bahasa Pemrograman, subbab ini menempati simpul yang menghubungkan contoh penerapan gagasan aplikasi (maintainable code, refactoring) dengan pakem kode baik: mudah dibaca, dipelihara, diperluas; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada aplikasi (maintainable code, refactoring), kekeliruan khas pembaca adalah tertukar antara aplikasi (maintainable code dan refactoring), serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>E. Pertanyaan terbuka terkait aplikasi (maintainable code, refactoring)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (maintainable code, refactoring) secara tepat dalam rangkaian contoh penerapan gagasan aplikasi (maintainable code, refactoring). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai aplikasi (maintainable code — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait aplikasi (maintainable code dalam contoh penerapan gagasan aplikasi (maintainable code, refactoring)</li>
    <li>Pokok refactoring) pada subbab ini</li>
    <li>Kerangka: angka ajaib diganti konstanta bernama; kerangka kerja terkait: komentar hanya menjelaskan mengapa, bukan apa</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aplikasi (maintainable code, refactoring) sebagaimana dirumuskan pakem kelompok Pola Desain dan Kode Bersih: komentar hanya menjelaskan mengapa, bukan apa. Pembaca dikenalkan pada kosakata pokoknya — aplikasi (maintainable code; refactoring) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di contoh penerapan gagasan aplikasi (maintainable code, refactoring), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aplikasi (maintainable code, refactoring) diringkas oleh pakem kelompok berikut: angka ajaib diganti konstanta bernama. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aplikasi (maintainable code, refactoring) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aplikasi (maintainable code dari awal sampai akhir: rumusan soal, penerapan pakem PEP 8 adalah konvensi gaya Python pada aplikasi (maintainable code, refactoring), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aplikasi (maintainable code yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aplikasi (maintainable code, refactoring) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini contoh penerapan gagasan aplikasi (maintainable code, refactoring) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Penerapan aplikasi (maintainable code, refactoring) pada kasus nyata") dan subbab berikutnya ("Sejarah singkat pemahaman tentang aplikasi (maintainable code, refactoring)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan aplikasi (maintainable code, refactoring) pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, aplikasi (maintainable code, refactoring) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang aplikasi (maintainable code, refactoring)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Pemrograman dan Bahasa Pemrograman ditopang oleh pakem S pada SOLID: satu alasan untuk berubah; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aplikasi (maintainable code, refactoring) sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>F. Sejarah singkat pemahaman tentang aplikasi (maintainable code, refactoring)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (maintainable code, refactoring) secara tepat dalam rangkaian contoh penerapan gagasan aplikasi (maintainable code, refactoring). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai aplikasi (maintainable code — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang aplikasi (maintainable code dalam contoh penerapan gagasan aplikasi (maintainable code, refactoring)</li>
    <li>Pokok refactoring) pada subbab ini</li>
    <li>Kerangka: angka ajaib diganti konstanta bernama; dimensi hitung terkait: PEP 8 adalah konvensi gaya Python</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi (maintainable code, refactoring) dipahami mengikuti pakem kelompok Pola Desain dan Kode Bersih — PEP 8 adalah konvensi gaya Python. Pembaca dikenalkan pada kosakata pokoknya — aplikasi (maintainable code; refactoring) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di contoh penerapan gagasan aplikasi (maintainable code, refactoring), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi (maintainable code, refactoring) bertumpu pada pakem kelompok ini: S pada SOLID: satu alasan untuk berubah. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi (maintainable code, refactoring) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi contoh penerapan gagasan aplikasi (maintainable code, refactoring) diambil kasus yang memuat aplikasi (maintainable code, lalu aplikasi (maintainable code, refactoring) dikerjakan mengikuti pakem fungsi yang perlu kata dan saat dijelaskan sudah terlalu besar sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi (maintainable code dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi (maintainable code, refactoring) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini contoh penerapan gagasan aplikasi (maintainable code, refactoring) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait aplikasi (maintainable code, refactoring)") dan subbab berikutnya ("Sintesis sementara mengenai aplikasi (maintainable code, refactoring)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait aplikasi (maintainable code, refactoring)" sebagai bekal masuk; tanpa bekal itu, aplikasi (maintainable code, refactoring) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai aplikasi (maintainable code, refactoring)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Pemrograman dan Bahasa Pemrograman, subbab ini menempati simpul yang menghubungkan contoh penerapan gagasan aplikasi (maintainable code, refactoring) dengan pakem kode baik: mudah dibaca, dipelihara, diperluas; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>G. Sintesis sementara mengenai aplikasi (maintainable code, refactoring)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (maintainable code, refactoring) secara tepat dalam rangkaian contoh penerapan gagasan aplikasi (maintainable code, refactoring). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok aplikasi (maintainable code tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai aplikasi (maintainable code dalam contoh penerapan gagasan aplikasi (maintainable code, refactoring)</li>
    <li>Pokok refactoring) pada subbab ini</li>
    <li>Kerangka: kode baik: mudah dibaca, dipelihara, diperluas; dimensi hitung terkait: fungsi yang perlu kata dan saat dijelaskan sudah terlalu besar</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aplikasi (maintainable code, refactoring) sebagaimana dirumuskan pakem kelompok Pola Desain dan Kode Bersih: komentar hanya menjelaskan mengapa, bukan apa. Pembaca dikenalkan pada kosakata pokoknya — aplikasi (maintainable code; refactoring) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di contoh penerapan gagasan aplikasi (maintainable code, refactoring), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aplikasi (maintainable code, refactoring) diringkas oleh pakem kelompok berikut: angka ajaib diganti konstanta bernama. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aplikasi (maintainable code, refactoring) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aplikasi (maintainable code dari awal sampai akhir: rumusan soal, penerapan pakem S pada SOLID: satu alasan untuk berubah pada aplikasi (maintainable code, refactoring), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aplikasi (maintainable code yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aplikasi (maintainable code, refactoring) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam contoh penerapan gagasan aplikasi (maintainable code, refactoring). Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang aplikasi (maintainable code, refactoring)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang aplikasi (maintainable code, refactoring)" sebagai bekal masuk; tanpa bekal itu, aplikasi (maintainable code, refactoring) kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal contoh penerapan gagasan aplikasi (maintainable code, refactoring) untuk dipakai pada bab berikutnya, "Contoh penerapan gagasan SOLID (single responsibility, open/closed, Liskov substitution". Kedudukan subbab ini pada cabang Pemrograman dan Bahasa Pemrograman ditopang oleh pakem fungsi yang perlu kata dan saat dijelaskan sudah terlalu besar; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aplikasi (maintainable code, refactoring) sebagai bahan mentahnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 13: Contoh penerapan gagasan SOLID (single responsibility, open/closed, Liskov substitution</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "SOLID: Single hingga Dependency Inversion" (Bidang Ilmu Komputer, cabang Pemrograman dan Bahasa Pemrograman, kelompok Pola Desain dan Kode Bersih). Isi bab bergerak melalui mekanisme SOLID (single responsibility, open/closed, Liskov substitution langkah demi langkah; Penerapan SOLID (single responsibility, open/closed, Liskov substitution pada kasus nyata; Pertanyaan terbuka terkait SOLID (single responsibility, open/closed, Liskov substitution; Sejarah singkat pemahaman tentang SOLID (single responsibility, open/closed, Liskov substitution. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan contoh penerapan gagasan SOLID (single responsibility, open/closed, Liskov substitution sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Mekanisme SOLID (single responsibility, open/closed, Liskov substitution langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan SOLID (single responsibility, open/closed, Liskov substitution secara tepat dalam rangkaian contoh penerapan gagasan SOLID (single responsibility, open/closed, Liskov substitution. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil SOLID (single responsibility dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme SOLID (single responsibility dalam contoh penerapan gagasan SOLID (single responsibility, open/closed, Liskov substitution</li>
    <li>Pokok open/closed pada subbab ini</li>
    <li>Pokok liskov substitution langkah demi langkah pada subbab ini</li>
    <li>Kerangka: fungsi yang perlu kata dan saat dijelaskan sudah terlalu besar; dimensi hitung terkait: angka ajaib diganti konstanta bernama</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah SOLID (single responsibility, open/closed, Liskov substitution, dibaca persis dalam pakem kelompok Pola Desain dan Kode Bersih: S pada SOLID: satu alasan untuk berubah. Pembaca dikenalkan pada kosakata pokoknya — SOLID (single responsibility; open/closed; liskov substitution — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di contoh penerapan gagasan SOLID (single responsibility, open/closed, Liskov substitution, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: fungsi yang perlu kata dan saat dijelaskan sudah terlalu besar. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks SOLID (single responsibility, open/closed, Liskov substitution.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada SOLID (single responsibility, open/closed, Liskov substitution, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang contoh penerapan gagasan SOLID (single responsibility, open/closed, Liskov substitution yang memuat SOLID (single responsibility: diketahui dan ditanyakan ditulis lebih dulu, pakem kode baik: mudah dibaca, dipelihara, diperluas diterapkan pada SOLID (single responsibility, open/closed, Liskov substitution baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada SOLID (single responsibility diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada SOLID (single responsibility, open/closed, Liskov substitution, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam contoh penerapan gagasan SOLID (single responsibility, open/closed, Liskov substitution. Ruang subbab berikutnya ("Penerapan SOLID (single responsibility, open/closed, Liskov substitution pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, SOLID (single responsibility, open/closed, Liskov substitution meletakkan bekal bagi seluruh rangkaian contoh penerapan gagasan SOLID (single responsibility, open/closed, Liskov substitution. Ke depan, hasilnya diteruskan ke "Penerapan SOLID (single responsibility, open/closed, Liskov substitution pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Pemrograman dan Bahasa Pemrograman, pokok ini bertumpu pada pakem angka ajaib diganti konstanta bernama dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada SOLID (single responsibility, open/closed, Liskov substitution ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (fungsi yang perlu kata dan saat dijelaskan sudah terlalu besar); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>B. Penerapan SOLID (single responsibility, open/closed, Liskov substitution pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan SOLID (single responsibility, open/closed, Liskov substitution secara tepat dalam rangkaian contoh penerapan gagasan SOLID (single responsibility, open/closed, Liskov substitution. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil SOLID (single responsibility dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan SOLID (single responsibility dalam contoh penerapan gagasan SOLID (single responsibility, open/closed, Liskov substitution</li>
    <li>Pokok open/closed pada subbab ini</li>
    <li>Pokok liskov substitution pada kasus nyata pada subbab ini</li>
    <li>Kerangka: PEP 8 adalah konvensi gaya Python; kerangka kerja terkait: angka ajaib diganti konstanta bernama</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti SOLID (single responsibility, open/closed, Liskov substitution sebagaimana dirumuskan pakem kelompok Pola Desain dan Kode Bersih: S pada SOLID: satu alasan untuk berubah. Unsur istilah yang menyusunnya (SOLID (single responsibility; open/closed; liskov substitution) diurai lebih dulu, sebab kekeliruan pada contoh penerapan gagasan SOLID (single responsibility, open/closed, Liskov substitution umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur SOLID (single responsibility, open/closed, Liskov substitution diringkas oleh pakem kelompok berikut: PEP 8 adalah konvensi gaya Python. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi SOLID (single responsibility, open/closed, Liskov substitution pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus SOLID (single responsibility dari awal sampai akhir: rumusan soal, penerapan pakem komentar hanya menjelaskan mengapa, bukan apa pada SOLID (single responsibility, open/closed, Liskov substitution, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data SOLID (single responsibility yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang SOLID (single responsibility, open/closed, Liskov substitution dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam contoh penerapan gagasan SOLID (single responsibility, open/closed, Liskov substitution. Ruang subbab sebelumnya ("Mekanisme SOLID (single responsibility, open/closed, Liskov substitution langkah demi langkah") dan subbab berikutnya ("Pertanyaan terbuka terkait SOLID (single responsibility, open/closed, Liskov substitution") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme SOLID (single responsibility, open/closed, Liskov substitution langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, SOLID (single responsibility, open/closed, Liskov substitution kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait SOLID (single responsibility, open/closed, Liskov substitution", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Pemrograman dan Bahasa Pemrograman ditopang oleh pakem angka ajaib diganti konstanta bernama; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil SOLID (single responsibility, open/closed, Liskov substitution sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada SOLID (single responsibility, open/closed, Liskov substitution rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam contoh penerapan gagasan SOLID (single responsibility, open/closed, Liskov substitution. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem PEP 8 adalah konvensi gaya Python, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>C. Pertanyaan terbuka terkait SOLID (single responsibility, open/closed, Liskov substitution</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan SOLID (single responsibility, open/closed, Liskov substitution secara tepat dalam rangkaian contoh penerapan gagasan SOLID (single responsibility, open/closed, Liskov substitution. Pada akhir subbab, pembaca sanggup membedakan SOLID (single responsibility dari open/closed dan memilih pendekatan yang tepat untuk masing-masing di dalam contoh penerapan gagasan SOLID (single responsibility, open/closed, Liskov substitution.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait SOLID (single responsibility dalam contoh penerapan gagasan SOLID (single responsibility, open/closed, Liskov substitution</li>
    <li>Pokok open/closed pada subbab ini</li>
    <li>Pokok liskov substitution pada subbab ini</li>
    <li>Kerangka: PEP 8 adalah konvensi gaya Python; dimensi hitung terkait: komentar hanya menjelaskan mengapa, bukan apa</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah SOLID (single responsibility, open/closed, Liskov substitution, dibaca persis dalam pakem kelompok Pola Desain dan Kode Bersih: S pada SOLID: satu alasan untuk berubah. Istilah penyusunnya — SOLID (single responsibility; open/closed; liskov substitution — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam contoh penerapan gagasan SOLID (single responsibility, open/closed, Liskov substitution. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: PEP 8 adalah konvensi gaya Python. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks SOLID (single responsibility, open/closed, Liskov substitution.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada SOLID (single responsibility, open/closed, Liskov substitution, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang contoh penerapan gagasan SOLID (single responsibility, open/closed, Liskov substitution yang memuat SOLID (single responsibility: diketahui dan ditanyakan ditulis lebih dulu, pakem angka ajaib diganti konstanta bernama diterapkan pada SOLID (single responsibility, open/closed, Liskov substitution baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada SOLID (single responsibility diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada SOLID (single responsibility, open/closed, Liskov substitution, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini contoh penerapan gagasan SOLID (single responsibility, open/closed, Liskov substitution dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Penerapan SOLID (single responsibility, open/closed, Liskov substitution pada kasus nyata") dan subbab berikutnya ("Sejarah singkat pemahaman tentang SOLID (single responsibility, open/closed, Liskov substitution") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan SOLID (single responsibility, open/closed, Liskov substitution pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, SOLID (single responsibility, open/closed, Liskov substitution kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang SOLID (single responsibility, open/closed, Liskov substitution", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Pemrograman dan Bahasa Pemrograman, pokok ini bertumpu pada pakem fungsi yang perlu kata dan saat dijelaskan sudah terlalu besar dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>D. Sejarah singkat pemahaman tentang SOLID (single responsibility, open/closed, Liskov substitution</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan SOLID (single responsibility, open/closed, Liskov substitution secara tepat dalam rangkaian contoh penerapan gagasan SOLID (single responsibility, open/closed, Liskov substitution. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil SOLID (single responsibility dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang SOLID (single responsibility dalam contoh penerapan gagasan SOLID (single responsibility, open/closed, Liskov substitution</li>
    <li>Pokok open/closed pada subbab ini</li>
    <li>Pokok liskov substitution pada subbab ini</li>
    <li>Kerangka: PEP 8 adalah konvensi gaya Python; kerangka kerja terkait: S pada SOLID: satu alasan untuk berubah</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah SOLID (single responsibility, open/closed, Liskov substitution, dibaca persis dalam pakem kelompok Pola Desain dan Kode Bersih: S pada SOLID: satu alasan untuk berubah. Pembaca dikenalkan pada kosakata pokoknya — SOLID (single responsibility; open/closed; liskov substitution — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di contoh penerapan gagasan SOLID (single responsibility, open/closed, Liskov substitution, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: PEP 8 adalah konvensi gaya Python. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks SOLID (single responsibility, open/closed, Liskov substitution.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada SOLID (single responsibility, open/closed, Liskov substitution, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang contoh penerapan gagasan SOLID (single responsibility, open/closed, Liskov substitution yang memuat SOLID (single responsibility: diketahui dan ditanyakan ditulis lebih dulu, pakem komentar hanya menjelaskan mengapa, bukan apa diterapkan pada SOLID (single responsibility, open/closed, Liskov substitution baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada SOLID (single responsibility diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada SOLID (single responsibility, open/closed, Liskov substitution, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini contoh penerapan gagasan SOLID (single responsibility, open/closed, Liskov substitution dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait SOLID (single responsibility, open/closed, Liskov substitution") dan subbab berikutnya ("Sintesis sementara mengenai SOLID (single responsibility, open/closed, Liskov substitution") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait SOLID (single responsibility, open/closed, Liskov substitution" sebagai bekal masuk; tanpa bekal itu, SOLID (single responsibility, open/closed, Liskov substitution kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai SOLID (single responsibility, open/closed, Liskov substitution", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Pemrograman dan Bahasa Pemrograman, pokok ini bertumpu pada pakem fungsi yang perlu kata dan saat dijelaskan sudah terlalu besar dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>E. Sintesis sementara mengenai SOLID (single responsibility, open/closed, Liskov substitution</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan SOLID (single responsibility, open/closed, Liskov substitution secara tepat dalam rangkaian contoh penerapan gagasan SOLID (single responsibility, open/closed, Liskov substitution. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai SOLID (single responsibility — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai SOLID (single responsibility dalam contoh penerapan gagasan SOLID (single responsibility, open/closed, Liskov substitution</li>
    <li>Pokok open/closed pada subbab ini</li>
    <li>Pokok liskov substitution pada subbab ini</li>
    <li>Kerangka: S pada SOLID: satu alasan untuk berubah; kerangka kerja terkait: angka ajaib diganti konstanta bernama</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah SOLID (single responsibility, open/closed, Liskov substitution, dibaca persis dalam pakem kelompok Pola Desain dan Kode Bersih: S pada SOLID: satu alasan untuk berubah. Istilah penyusunnya — SOLID (single responsibility; open/closed; liskov substitution — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam contoh penerapan gagasan SOLID (single responsibility, open/closed, Liskov substitution. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: komentar hanya menjelaskan mengapa, bukan apa. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks SOLID (single responsibility, open/closed, Liskov substitution.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada SOLID (single responsibility, open/closed, Liskov substitution, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang contoh penerapan gagasan SOLID (single responsibility, open/closed, Liskov substitution yang memuat SOLID (single responsibility: diketahui dan ditanyakan ditulis lebih dulu, pakem fungsi yang perlu kata dan saat dijelaskan sudah terlalu besar diterapkan pada SOLID (single responsibility, open/closed, Liskov substitution baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada SOLID (single responsibility diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada SOLID (single responsibility, open/closed, Liskov substitution, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini contoh penerapan gagasan SOLID (single responsibility, open/closed, Liskov substitution dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang SOLID (single responsibility, open/closed, Liskov substitution") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang SOLID (single responsibility, open/closed, Liskov substitution" sebagai bekal masuk; tanpa bekal itu, SOLID (single responsibility, open/closed, Liskov substitution kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal contoh penerapan gagasan SOLID (single responsibility, open/closed, Liskov substitution untuk dipakai pada bab berikutnya, "Pendalaman: SOLID (single responsibility, open/closed, Liskov substitution". Pada peta cabang Pemrograman dan Bahasa Pemrograman, pokok ini bertumpu pada pakem angka ajaib diganti konstanta bernama dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 14: Pendalaman: SOLID (single responsibility, open/closed, Liskov substitution</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "SOLID: Single hingga Dependency Inversion" (Bidang Ilmu Komputer, cabang Pemrograman dan Bahasa Pemrograman, kelompok Pola Desain dan Kode Bersih). Isi bab bergerak melalui besaran penentu dan hubungan dasar SOLID (single responsibility, open/closed, Liskov substitution; Bukti, data, dan contoh pendukung SOLID (single responsibility, open/closed, Liskov substitution; Batas keabsahan dan kegagalan model SOLID (single responsibility, open/closed, Liskov substitution; Salah tafsir yang lazim mengenai SOLID (single responsibility, open/closed, Liskov substitution. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan pendalaman: SOLID (single responsibility, open/closed, Liskov substitution sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar SOLID (single responsibility, open/closed, Liskov substitution</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan SOLID (single responsibility, open/closed, Liskov substitution secara tepat dalam rangkaian pendalaman: SOLID (single responsibility, open/closed, Liskov substitution. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil SOLID (single responsibility dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam pendalaman: SOLID (single responsibility, open/closed, Liskov substitution</li>
    <li>Pokok hubungan dasar SOLID (single responsibility pada subbab ini</li>
    <li>Pokok open/closed pada subbab ini</li>
    <li>Kerangka: S pada SOLID: satu alasan untuk berubah; kerangka kerja terkait: fungsi yang perlu kata dan saat dijelaskan sudah terlalu besar</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah SOLID (single responsibility, open/closed, Liskov substitution, dibaca persis dalam pakem kelompok Pola Desain dan Kode Bersih: S pada SOLID: satu alasan untuk berubah. Pembaca dikenalkan pada kosakata pokoknya — SOLID (single responsibility; open/closed; liskov substitution — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di pendalaman: SOLID (single responsibility, open/closed, Liskov substitution, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: angka ajaib diganti konstanta bernama. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks SOLID (single responsibility, open/closed, Liskov substitution.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada SOLID (single responsibility, open/closed, Liskov substitution, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang pendalaman: SOLID (single responsibility, open/closed, Liskov substitution yang memuat SOLID (single responsibility: diketahui dan ditanyakan ditulis lebih dulu, pakem kode baik: mudah dibaca, dipelihara, diperluas diterapkan pada SOLID (single responsibility, open/closed, Liskov substitution baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada SOLID (single responsibility diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada SOLID (single responsibility, open/closed, Liskov substitution, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pendalaman: SOLID (single responsibility, open/closed, Liskov substitution. Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung SOLID (single responsibility, open/closed, Liskov substitution") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, SOLID (single responsibility, open/closed, Liskov substitution meletakkan bekal bagi seluruh rangkaian pendalaman: SOLID (single responsibility, open/closed, Liskov substitution. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung SOLID (single responsibility, open/closed, Liskov substitution", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Pemrograman dan Bahasa Pemrograman, pokok ini bertumpu pada pakem PEP 8 adalah konvensi gaya Python dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada SOLID (single responsibility, open/closed, Liskov substitution ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (angka ajaib diganti konstanta bernama); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung SOLID (single responsibility, open/closed, Liskov substitution</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan SOLID (single responsibility, open/closed, Liskov substitution secara tepat dalam rangkaian pendalaman: SOLID (single responsibility, open/closed, Liskov substitution. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai SOLID (single responsibility — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam pendalaman: SOLID (single responsibility, open/closed, Liskov substitution</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung SOLID (single responsibility pada subbab ini</li>
    <li>Kerangka: S pada SOLID: satu alasan untuk berubah; dimensi hitung terkait: komentar hanya menjelaskan mengapa, bukan apa</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah SOLID (single responsibility, open/closed, Liskov substitution, dibaca persis dalam pakem kelompok Pola Desain dan Kode Bersih: S pada SOLID: satu alasan untuk berubah. Pembaca dikenalkan pada kosakata pokoknya — SOLID (single responsibility; open/closed; liskov substitution — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di pendalaman: SOLID (single responsibility, open/closed, Liskov substitution, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: angka ajaib diganti konstanta bernama. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks SOLID (single responsibility, open/closed, Liskov substitution.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada SOLID (single responsibility, open/closed, Liskov substitution, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang pendalaman: SOLID (single responsibility, open/closed, Liskov substitution yang memuat SOLID (single responsibility: diketahui dan ditanyakan ditulis lebih dulu, pakem komentar hanya menjelaskan mengapa, bukan apa diterapkan pada SOLID (single responsibility, open/closed, Liskov substitution baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada SOLID (single responsibility diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada SOLID (single responsibility, open/closed, Liskov substitution, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini pendalaman: SOLID (single responsibility, open/closed, Liskov substitution dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar SOLID (single responsibility, open/closed, Liskov substitution") dan subbab berikutnya ("Batas keabsahan dan kegagalan model SOLID (single responsibility, open/closed, Liskov substitution") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar SOLID (single responsibility, open/closed, Liskov substitution" sebagai bekal masuk; tanpa bekal itu, SOLID (single responsibility, open/closed, Liskov substitution kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model SOLID (single responsibility, open/closed, Liskov substitution", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Pemrograman dan Bahasa Pemrograman, pokok ini bertumpu pada pakem fungsi yang perlu kata dan saat dijelaskan sudah terlalu besar dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>C. Batas keabsahan dan kegagalan model SOLID (single responsibility, open/closed, Liskov substitution</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan SOLID (single responsibility, open/closed, Liskov substitution secara tepat dalam rangkaian pendalaman: SOLID (single responsibility, open/closed, Liskov substitution. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil SOLID (single responsibility dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam pendalaman: SOLID (single responsibility, open/closed, Liskov substitution</li>
    <li>Pokok kegagalan model SOLID (single responsibility pada subbab ini</li>
    <li>Pokok open/closed pada subbab ini</li>
    <li>Kerangka: S pada SOLID: satu alasan untuk berubah; kerangka kerja terkait: PEP 8 adalah konvensi gaya Python</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah SOLID (single responsibility, open/closed, Liskov substitution, dibaca persis dalam pakem kelompok Pola Desain dan Kode Bersih: S pada SOLID: satu alasan untuk berubah. Pembaca dikenalkan pada kosakata pokoknya — SOLID (single responsibility; open/closed; liskov substitution — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di pendalaman: SOLID (single responsibility, open/closed, Liskov substitution, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: PEP 8 adalah konvensi gaya Python. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks SOLID (single responsibility, open/closed, Liskov substitution.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada SOLID (single responsibility, open/closed, Liskov substitution, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang pendalaman: SOLID (single responsibility, open/closed, Liskov substitution yang memuat SOLID (single responsibility: diketahui dan ditanyakan ditulis lebih dulu, pakem komentar hanya menjelaskan mengapa, bukan apa diterapkan pada SOLID (single responsibility, open/closed, Liskov substitution baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada SOLID (single responsibility diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada SOLID (single responsibility, open/closed, Liskov substitution, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini pendalaman: SOLID (single responsibility, open/closed, Liskov substitution dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung SOLID (single responsibility, open/closed, Liskov substitution") dan subbab berikutnya ("Salah tafsir yang lazim mengenai SOLID (single responsibility, open/closed, Liskov substitution") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung SOLID (single responsibility, open/closed, Liskov substitution" sebagai bekal masuk; tanpa bekal itu, SOLID (single responsibility, open/closed, Liskov substitution kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai SOLID (single responsibility, open/closed, Liskov substitution", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Pemrograman dan Bahasa Pemrograman, pokok ini bertumpu pada pakem angka ajaib diganti konstanta bernama dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>D. Salah tafsir yang lazim mengenai SOLID (single responsibility, open/closed, Liskov substitution</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan SOLID (single responsibility, open/closed, Liskov substitution secara tepat dalam rangkaian pendalaman: SOLID (single responsibility, open/closed, Liskov substitution. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai SOLID (single responsibility — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai SOLID (single responsibility dalam pendalaman: SOLID (single responsibility, open/closed, Liskov substitution</li>
    <li>Pokok open/closed pada subbab ini</li>
    <li>Pokok liskov substitution pada subbab ini</li>
    <li>Kerangka: kode baik: mudah dibaca, dipelihara, diperluas; kerangka kerja terkait: komentar hanya menjelaskan mengapa, bukan apa</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: SOLID (single responsibility, open/closed, Liskov substitution dipahami mengikuti pakem kelompok Pola Desain dan Kode Bersih — S pada SOLID: satu alasan untuk berubah. Istilah penyusunnya — SOLID (single responsibility; open/closed; liskov substitution — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam pendalaman: SOLID (single responsibility, open/closed, Liskov substitution. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada SOLID (single responsibility, open/closed, Liskov substitution bertumpu pada pakem kelompok ini: angka ajaib diganti konstanta bernama. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal SOLID (single responsibility, open/closed, Liskov substitution dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi pendalaman: SOLID (single responsibility, open/closed, Liskov substitution diambil kasus yang memuat SOLID (single responsibility, lalu SOLID (single responsibility, open/closed, Liskov substitution dikerjakan mengikuti pakem kode baik: mudah dibaca, dipelihara, diperluas sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data SOLID (single responsibility dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga SOLID (single responsibility, open/closed, Liskov substitution harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pendalaman: SOLID (single responsibility, open/closed, Liskov substitution. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model SOLID (single responsibility, open/closed, Liskov substitution") dan subbab berikutnya ("Sejarah singkat pemahaman tentang SOLID (single responsibility, open/closed, Liskov substitution") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model SOLID (single responsibility, open/closed, Liskov substitution" sebagai bekal masuk; tanpa bekal itu, SOLID (single responsibility, open/closed, Liskov substitution kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang SOLID (single responsibility, open/closed, Liskov substitution", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Pemrograman dan Bahasa Pemrograman, subbab ini menempati simpul yang menghubungkan pendalaman: SOLID (single responsibility, open/closed, Liskov substitution dengan pakem PEP 8 adalah konvensi gaya Python; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada SOLID (single responsibility, open/closed, Liskov substitution, kekeliruan khas pembaca adalah tertukar antara SOLID (single responsibility dan open/closed, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>E. Sejarah singkat pemahaman tentang SOLID (single responsibility, open/closed, Liskov substitution</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan SOLID (single responsibility, open/closed, Liskov substitution secara tepat dalam rangkaian pendalaman: SOLID (single responsibility, open/closed, Liskov substitution. Pada akhir subbab, pembaca sanggup membedakan SOLID (single responsibility dari open/closed dan memilih pendekatan yang tepat untuk masing-masing di dalam pendalaman: SOLID (single responsibility, open/closed, Liskov substitution.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang SOLID (single responsibility dalam pendalaman: SOLID (single responsibility, open/closed, Liskov substitution</li>
    <li>Pokok open/closed pada subbab ini</li>
    <li>Pokok liskov substitution pada subbab ini</li>
    <li>Kerangka: PEP 8 adalah konvensi gaya Python; dimensi hitung terkait: fungsi yang perlu kata dan saat dijelaskan sudah terlalu besar</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti SOLID (single responsibility, open/closed, Liskov substitution sebagaimana dirumuskan pakem kelompok Pola Desain dan Kode Bersih: S pada SOLID: satu alasan untuk berubah. Pembaca dikenalkan pada kosakata pokoknya — SOLID (single responsibility; open/closed; liskov substitution — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di pendalaman: SOLID (single responsibility, open/closed, Liskov substitution, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur SOLID (single responsibility, open/closed, Liskov substitution diringkas oleh pakem kelompok berikut: fungsi yang perlu kata dan saat dijelaskan sudah terlalu besar. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi SOLID (single responsibility, open/closed, Liskov substitution pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus SOLID (single responsibility dari awal sampai akhir: rumusan soal, penerapan pakem angka ajaib diganti konstanta bernama pada SOLID (single responsibility, open/closed, Liskov substitution, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data SOLID (single responsibility yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang SOLID (single responsibility, open/closed, Liskov substitution dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pendalaman: SOLID (single responsibility, open/closed, Liskov substitution. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai SOLID (single responsibility, open/closed, Liskov substitution") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan SOLID (single responsibility, open/closed, Liskov substitution") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai SOLID (single responsibility, open/closed, Liskov substitution" sebagai bekal masuk; tanpa bekal itu, SOLID (single responsibility, open/closed, Liskov substitution kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan SOLID (single responsibility, open/closed, Liskov substitution", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Pemrograman dan Bahasa Pemrograman ditopang oleh pakem komentar hanya menjelaskan mengapa, bukan apa; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil SOLID (single responsibility, open/closed, Liskov substitution sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>F. Teknik pengukuran yang terkait dengan SOLID (single responsibility, open/closed, Liskov substitution</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan SOLID (single responsibility, open/closed, Liskov substitution secara tepat dalam rangkaian pendalaman: SOLID (single responsibility, open/closed, Liskov substitution. Pada akhir subbab, pembaca sanggup membedakan SOLID (single responsibility dari open/closed dan memilih pendekatan yang tepat untuk masing-masing di dalam pendalaman: SOLID (single responsibility, open/closed, Liskov substitution.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan SOLID (single responsibility dalam pendalaman: SOLID (single responsibility, open/closed, Liskov substitution</li>
    <li>Pokok open/closed pada subbab ini</li>
    <li>Pokok liskov substitution pada subbab ini</li>
    <li>Kerangka: PEP 8 adalah konvensi gaya Python; kerangka kerja terkait: S pada SOLID: satu alasan untuk berubah</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah SOLID (single responsibility, open/closed, Liskov substitution, dibaca persis dalam pakem kelompok Pola Desain dan Kode Bersih: S pada SOLID: satu alasan untuk berubah. Pembaca dikenalkan pada kosakata pokoknya — SOLID (single responsibility; open/closed; liskov substitution — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di pendalaman: SOLID (single responsibility, open/closed, Liskov substitution, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: angka ajaib diganti konstanta bernama. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks SOLID (single responsibility, open/closed, Liskov substitution.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada SOLID (single responsibility, open/closed, Liskov substitution, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang pendalaman: SOLID (single responsibility, open/closed, Liskov substitution yang memuat SOLID (single responsibility: diketahui dan ditanyakan ditulis lebih dulu, pakem fungsi yang perlu kata dan saat dijelaskan sudah terlalu besar diterapkan pada SOLID (single responsibility, open/closed, Liskov substitution baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada SOLID (single responsibility diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada SOLID (single responsibility, open/closed, Liskov substitution, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pendalaman: SOLID (single responsibility, open/closed, Liskov substitution. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang SOLID (single responsibility, open/closed, Liskov substitution") dan subbab berikutnya ("Sintesis sementara mengenai SOLID (single responsibility, open/closed, Liskov substitution") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang SOLID (single responsibility, open/closed, Liskov substitution" sebagai bekal masuk; tanpa bekal itu, SOLID (single responsibility, open/closed, Liskov substitution kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai SOLID (single responsibility, open/closed, Liskov substitution", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Pemrograman dan Bahasa Pemrograman, pokok ini bertumpu pada pakem PEP 8 adalah konvensi gaya Python dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada SOLID (single responsibility, open/closed, Liskov substitution ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (angka ajaib diganti konstanta bernama); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>G. Sintesis sementara mengenai SOLID (single responsibility, open/closed, Liskov substitution</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan SOLID (single responsibility, open/closed, Liskov substitution secara tepat dalam rangkaian pendalaman: SOLID (single responsibility, open/closed, Liskov substitution. Pada akhir subbab, pembaca sanggup membedakan SOLID (single responsibility dari open/closed dan memilih pendekatan yang tepat untuk masing-masing di dalam pendalaman: SOLID (single responsibility, open/closed, Liskov substitution.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai SOLID (single responsibility dalam pendalaman: SOLID (single responsibility, open/closed, Liskov substitution</li>
    <li>Pokok open/closed pada subbab ini</li>
    <li>Pokok liskov substitution pada subbab ini</li>
    <li>Kerangka: S pada SOLID: satu alasan untuk berubah; kerangka kerja terkait: PEP 8 adalah konvensi gaya Python</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti SOLID (single responsibility, open/closed, Liskov substitution sebagaimana dirumuskan pakem kelompok Pola Desain dan Kode Bersih: S pada SOLID: satu alasan untuk berubah. Istilah penyusunnya — SOLID (single responsibility; open/closed; liskov substitution — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam pendalaman: SOLID (single responsibility, open/closed, Liskov substitution. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur SOLID (single responsibility, open/closed, Liskov substitution diringkas oleh pakem kelompok berikut: komentar hanya menjelaskan mengapa, bukan apa. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi SOLID (single responsibility, open/closed, Liskov substitution pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus SOLID (single responsibility dari awal sampai akhir: rumusan soal, penerapan pakem angka ajaib diganti konstanta bernama pada SOLID (single responsibility, open/closed, Liskov substitution, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data SOLID (single responsibility yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang SOLID (single responsibility, open/closed, Liskov substitution dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pendalaman: SOLID (single responsibility, open/closed, Liskov substitution. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan SOLID (single responsibility, open/closed, Liskov substitution") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan SOLID (single responsibility, open/closed, Liskov substitution" sebagai bekal masuk; tanpa bekal itu, SOLID (single responsibility, open/closed, Liskov substitution kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal pendalaman: SOLID (single responsibility, open/closed, Liskov substitution untuk dipakai pada bab berikutnya, "Mekanisme di balik aplikasi (maintainable code, refactoring)". Kedudukan subbab ini pada cabang Pemrograman dan Bahasa Pemrograman ditopang oleh pakem PEP 8 adalah konvensi gaya Python; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil SOLID (single responsibility, open/closed, Liskov substitution sebagai bahan mentahnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 15: Mekanisme di balik aplikasi (maintainable code, refactoring)</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "SOLID: Single hingga Dependency Inversion" (Bidang Ilmu Komputer, cabang Pemrograman dan Bahasa Pemrograman, kelompok Pola Desain dan Kode Bersih). Isi bab bergerak melalui penerapan aplikasi (maintainable code, refactoring) pada kasus nyata; Batas keabsahan dan kegagalan model aplikasi (maintainable code, refactoring); Salah tafsir yang lazim mengenai aplikasi (maintainable code, refactoring); Pertanyaan terbuka terkait aplikasi (maintainable code, refactoring). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan mekanisme di balik aplikasi (maintainable code, refactoring) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Penerapan aplikasi (maintainable code, refactoring) pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (maintainable code, refactoring) secara tepat dalam rangkaian mekanisme di balik aplikasi (maintainable code, refactoring). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai aplikasi (maintainable code — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan aplikasi (maintainable code dalam mekanisme di balik aplikasi (maintainable code, refactoring)</li>
    <li>Pokok refactoring) pada kasus nyata pada subbab ini</li>
    <li>Kerangka: S pada SOLID: satu alasan untuk berubah; kerangka kerja terkait: kode baik: mudah dibaca, dipelihara, diperluas</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aplikasi (maintainable code, refactoring) sebagaimana dirumuskan pakem kelompok Pola Desain dan Kode Bersih: kode baik: mudah dibaca, dipelihara, diperluas. Istilah penyusunnya — aplikasi (maintainable code; refactoring) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam mekanisme di balik aplikasi (maintainable code, refactoring). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aplikasi (maintainable code, refactoring) diringkas oleh pakem kelompok berikut: angka ajaib diganti konstanta bernama. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aplikasi (maintainable code, refactoring) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aplikasi (maintainable code dari awal sampai akhir: rumusan soal, penerapan pakem komentar hanya menjelaskan mengapa, bukan apa pada aplikasi (maintainable code, refactoring), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aplikasi (maintainable code yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aplikasi (maintainable code, refactoring) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam mekanisme di balik aplikasi (maintainable code, refactoring). Ruang subbab berikutnya ("Batas keabsahan dan kegagalan model aplikasi (maintainable code, refactoring)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, aplikasi (maintainable code, refactoring) meletakkan bekal bagi seluruh rangkaian mekanisme di balik aplikasi (maintainable code, refactoring). Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model aplikasi (maintainable code, refactoring)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Pemrograman dan Bahasa Pemrograman ditopang oleh pakem PEP 8 adalah konvensi gaya Python; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aplikasi (maintainable code, refactoring) sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada aplikasi (maintainable code, refactoring) rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam mekanisme di balik aplikasi (maintainable code, refactoring). Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem angka ajaib diganti konstanta bernama, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>B. Batas keabsahan dan kegagalan model aplikasi (maintainable code, refactoring)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (maintainable code, refactoring) secara tepat dalam rangkaian mekanisme di balik aplikasi (maintainable code, refactoring). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok aplikasi (maintainable code tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam mekanisme di balik aplikasi (maintainable code, refactoring)</li>
    <li>Pokok kegagalan model aplikasi (maintainable code pada subbab ini</li>
    <li>Pokok refactoring) pada subbab ini</li>
    <li>Kerangka: fungsi yang perlu kata dan saat dijelaskan sudah terlalu besar; kerangka kerja terkait: kode baik: mudah dibaca, dipelihara, diperluas</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi (maintainable code, refactoring) dipahami mengikuti pakem kelompok Pola Desain dan Kode Bersih — angka ajaib diganti konstanta bernama. Unsur istilah yang menyusunnya (aplikasi (maintainable code; refactoring)) diurai lebih dulu, sebab kekeliruan pada mekanisme di balik aplikasi (maintainable code, refactoring) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi (maintainable code, refactoring) bertumpu pada pakem kelompok ini: fungsi yang perlu kata dan saat dijelaskan sudah terlalu besar. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi (maintainable code, refactoring) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi mekanisme di balik aplikasi (maintainable code, refactoring) diambil kasus yang memuat aplikasi (maintainable code, lalu aplikasi (maintainable code, refactoring) dikerjakan mengikuti pakem komentar hanya menjelaskan mengapa, bukan apa sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi (maintainable code dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi (maintainable code, refactoring) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam mekanisme di balik aplikasi (maintainable code, refactoring). Ruang subbab sebelumnya ("Penerapan aplikasi (maintainable code, refactoring) pada kasus nyata") dan subbab berikutnya ("Salah tafsir yang lazim mengenai aplikasi (maintainable code, refactoring)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan aplikasi (maintainable code, refactoring) pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, aplikasi (maintainable code, refactoring) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai aplikasi (maintainable code, refactoring)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Pemrograman dan Bahasa Pemrograman, subbab ini menempati simpul yang menghubungkan mekanisme di balik aplikasi (maintainable code, refactoring) dengan pakem kode baik: mudah dibaca, dipelihara, diperluas; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>C. Salah tafsir yang lazim mengenai aplikasi (maintainable code, refactoring)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (maintainable code, refactoring) secara tepat dalam rangkaian mekanisme di balik aplikasi (maintainable code, refactoring). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok aplikasi (maintainable code tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai aplikasi (maintainable code dalam mekanisme di balik aplikasi (maintainable code, refactoring)</li>
    <li>Pokok refactoring) pada subbab ini</li>
    <li>Kerangka: komentar hanya menjelaskan mengapa, bukan apa; kerangka kerja terkait: kode baik: mudah dibaca, dipelihara, diperluas</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi (maintainable code, refactoring), dibaca persis dalam pakem kelompok Pola Desain dan Kode Bersih: S pada SOLID: satu alasan untuk berubah. Istilah penyusunnya — aplikasi (maintainable code; refactoring) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam mekanisme di balik aplikasi (maintainable code, refactoring). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: fungsi yang perlu kata dan saat dijelaskan sudah terlalu besar. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi (maintainable code, refactoring).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi (maintainable code, refactoring), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang mekanisme di balik aplikasi (maintainable code, refactoring) yang memuat aplikasi (maintainable code: diketahui dan ditanyakan ditulis lebih dulu, pakem komentar hanya menjelaskan mengapa, bukan apa diterapkan pada aplikasi (maintainable code, refactoring) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi (maintainable code diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi (maintainable code, refactoring), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam mekanisme di balik aplikasi (maintainable code, refactoring). Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model aplikasi (maintainable code, refactoring)") dan subbab berikutnya ("Pertanyaan terbuka terkait aplikasi (maintainable code, refactoring)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model aplikasi (maintainable code, refactoring)" sebagai bekal masuk; tanpa bekal itu, aplikasi (maintainable code, refactoring) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait aplikasi (maintainable code, refactoring)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Pemrograman dan Bahasa Pemrograman, pokok ini bertumpu pada pakem PEP 8 adalah konvensi gaya Python dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada aplikasi (maintainable code, refactoring) ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (fungsi yang perlu kata dan saat dijelaskan sudah terlalu besar); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>D. Pertanyaan terbuka terkait aplikasi (maintainable code, refactoring)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (maintainable code, refactoring) secara tepat dalam rangkaian mekanisme di balik aplikasi (maintainable code, refactoring). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai aplikasi (maintainable code — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait aplikasi (maintainable code dalam mekanisme di balik aplikasi (maintainable code, refactoring)</li>
    <li>Pokok refactoring) pada subbab ini</li>
    <li>Kerangka: PEP 8 adalah konvensi gaya Python; kerangka kerja terkait: angka ajaib diganti konstanta bernama</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi (maintainable code, refactoring), dibaca persis dalam pakem kelompok Pola Desain dan Kode Bersih: fungsi yang perlu kata dan saat dijelaskan sudah terlalu besar. Unsur istilah yang menyusunnya (aplikasi (maintainable code; refactoring)) diurai lebih dulu, sebab kekeliruan pada mekanisme di balik aplikasi (maintainable code, refactoring) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: angka ajaib diganti konstanta bernama. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi (maintainable code, refactoring).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi (maintainable code, refactoring), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang mekanisme di balik aplikasi (maintainable code, refactoring) yang memuat aplikasi (maintainable code: diketahui dan ditanyakan ditulis lebih dulu, pakem PEP 8 adalah konvensi gaya Python diterapkan pada aplikasi (maintainable code, refactoring) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi (maintainable code diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi (maintainable code, refactoring), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam mekanisme di balik aplikasi (maintainable code, refactoring). Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai aplikasi (maintainable code, refactoring)") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam aplikasi (maintainable code, refactoring)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai aplikasi (maintainable code, refactoring)" sebagai bekal masuk; tanpa bekal itu, aplikasi (maintainable code, refactoring) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam aplikasi (maintainable code, refactoring)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Pemrograman dan Bahasa Pemrograman, pokok ini bertumpu pada pakem kode baik: mudah dibaca, dipelihara, diperluas dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>E. Perbandingan dengan pendekatan lain dalam aplikasi (maintainable code, refactoring)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (maintainable code, refactoring) secara tepat dalam rangkaian mekanisme di balik aplikasi (maintainable code, refactoring). Pada akhir subbab, pembaca sanggup membedakan aplikasi (maintainable code dari refactoring) dan memilih pendekatan yang tepat untuk masing-masing di dalam mekanisme di balik aplikasi (maintainable code, refactoring).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam aplikasi (maintainable code dalam mekanisme di balik aplikasi (maintainable code, refactoring)</li>
    <li>Pokok refactoring) pada subbab ini</li>
    <li>Kerangka: fungsi yang perlu kata dan saat dijelaskan sudah terlalu besar; dimensi hitung terkait: komentar hanya menjelaskan mengapa, bukan apa</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi (maintainable code, refactoring), dibaca persis dalam pakem kelompok Pola Desain dan Kode Bersih: kode baik: mudah dibaca, dipelihara, diperluas. Istilah penyusunnya — aplikasi (maintainable code; refactoring) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam mekanisme di balik aplikasi (maintainable code, refactoring). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: angka ajaib diganti konstanta bernama. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi (maintainable code, refactoring).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi (maintainable code, refactoring), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang mekanisme di balik aplikasi (maintainable code, refactoring) yang memuat aplikasi (maintainable code: diketahui dan ditanyakan ditulis lebih dulu, pakem komentar hanya menjelaskan mengapa, bukan apa diterapkan pada aplikasi (maintainable code, refactoring) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi (maintainable code diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi (maintainable code, refactoring), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam mekanisme di balik aplikasi (maintainable code, refactoring). Ruang subbab sebelumnya ("Pertanyaan terbuka terkait aplikasi (maintainable code, refactoring)") dan subbab berikutnya ("Sintesis sementara mengenai aplikasi (maintainable code, refactoring)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait aplikasi (maintainable code, refactoring)" sebagai bekal masuk; tanpa bekal itu, aplikasi (maintainable code, refactoring) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai aplikasi (maintainable code, refactoring)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Pemrograman dan Bahasa Pemrograman, pokok ini bertumpu pada pakem fungsi yang perlu kata dan saat dijelaskan sudah terlalu besar dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>F. Sintesis sementara mengenai aplikasi (maintainable code, refactoring)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (maintainable code, refactoring) secara tepat dalam rangkaian mekanisme di balik aplikasi (maintainable code, refactoring). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai aplikasi (maintainable code — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai aplikasi (maintainable code dalam mekanisme di balik aplikasi (maintainable code, refactoring)</li>
    <li>Pokok refactoring) pada subbab ini</li>
    <li>Kerangka: angka ajaib diganti konstanta bernama; dimensi hitung terkait: PEP 8 adalah konvensi gaya Python</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi (maintainable code, refactoring) dipahami mengikuti pakem kelompok Pola Desain dan Kode Bersih — fungsi yang perlu kata dan saat dijelaskan sudah terlalu besar. Istilah penyusunnya — aplikasi (maintainable code; refactoring) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam mekanisme di balik aplikasi (maintainable code, refactoring). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi (maintainable code, refactoring) bertumpu pada pakem kelompok ini: angka ajaib diganti konstanta bernama. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi (maintainable code, refactoring) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi mekanisme di balik aplikasi (maintainable code, refactoring) diambil kasus yang memuat aplikasi (maintainable code, lalu aplikasi (maintainable code, refactoring) dikerjakan mengikuti pakem PEP 8 adalah konvensi gaya Python sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi (maintainable code dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi (maintainable code, refactoring) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam mekanisme di balik aplikasi (maintainable code, refactoring). Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam aplikasi (maintainable code, refactoring)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Perbandingan dengan pendekatan lain dalam aplikasi (maintainable code, refactoring)" sebagai bekal masuk; tanpa bekal itu, aplikasi (maintainable code, refactoring) kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal mekanisme di balik aplikasi (maintainable code, refactoring) untuk dipakai pada bab berikutnya, "Pertanyaan terbuka seputar SOLID (single responsibility, open/closed, Liskov substitution". Dalam susunan cabang Pemrograman dan Bahasa Pemrograman, subbab ini menempati simpul yang menghubungkan mekanisme di balik aplikasi (maintainable code, refactoring) dengan pakem kode baik: mudah dibaca, dipelihara, diperluas; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 16: Pertanyaan terbuka seputar SOLID (single responsibility, open/closed, Liskov substitution</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "SOLID: Single hingga Dependency Inversion" (Bidang Ilmu Komputer, cabang Pemrograman dan Bahasa Pemrograman, kelompok Pola Desain dan Kode Bersih). Isi bab bergerak melalui pengertian SOLID (single responsibility, open/closed, Liskov substitution dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar SOLID (single responsibility, open/closed, Liskov substitution; Bukti, data, dan contoh pendukung SOLID (single responsibility, open/closed, Liskov substitution; Salah tafsir yang lazim mengenai SOLID (single responsibility, open/closed, Liskov substitution. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan pertanyaan terbuka seputar SOLID (single responsibility, open/closed, Liskov substitution sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian SOLID (single responsibility, open/closed, Liskov substitution dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan SOLID (single responsibility, open/closed, Liskov substitution secara tepat dalam rangkaian pertanyaan terbuka seputar SOLID (single responsibility, open/closed, Liskov substitution. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil SOLID (single responsibility dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian SOLID (single responsibility dalam pertanyaan terbuka seputar SOLID (single responsibility, open/closed, Liskov substitution</li>
    <li>Pokok open/closed pada subbab ini</li>
    <li>Pokok liskov substitution pada subbab ini</li>
    <li>Kerangka: PEP 8 adalah konvensi gaya Python; dimensi hitung terkait: komentar hanya menjelaskan mengapa, bukan apa</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah SOLID (single responsibility, open/closed, Liskov substitution, dibaca persis dalam pakem kelompok Pola Desain dan Kode Bersih: S pada SOLID: satu alasan untuk berubah. Pembaca dikenalkan pada kosakata pokoknya — SOLID (single responsibility; open/closed; liskov substitution — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di pertanyaan terbuka seputar SOLID (single responsibility, open/closed, Liskov substitution, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: PEP 8 adalah konvensi gaya Python. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks SOLID (single responsibility, open/closed, Liskov substitution.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada SOLID (single responsibility, open/closed, Liskov substitution, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang pertanyaan terbuka seputar SOLID (single responsibility, open/closed, Liskov substitution yang memuat SOLID (single responsibility: diketahui dan ditanyakan ditulis lebih dulu, pakem kode baik: mudah dibaca, dipelihara, diperluas diterapkan pada SOLID (single responsibility, open/closed, Liskov substitution baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada SOLID (single responsibility diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada SOLID (single responsibility, open/closed, Liskov substitution, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini pertanyaan terbuka seputar SOLID (single responsibility, open/closed, Liskov substitution dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar SOLID (single responsibility, open/closed, Liskov substitution") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, SOLID (single responsibility, open/closed, Liskov substitution meletakkan bekal bagi seluruh rangkaian pertanyaan terbuka seputar SOLID (single responsibility, open/closed, Liskov substitution. Ke depan, hasilnya diteruskan ke "Besaran penentu dan hubungan dasar SOLID (single responsibility, open/closed, Liskov substitution", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Pemrograman dan Bahasa Pemrograman, pokok ini bertumpu pada pakem komentar hanya menjelaskan mengapa, bukan apa dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar SOLID (single responsibility, open/closed, Liskov substitution</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan SOLID (single responsibility, open/closed, Liskov substitution secara tepat dalam rangkaian pertanyaan terbuka seputar SOLID (single responsibility, open/closed, Liskov substitution. Pada akhir subbab, pembaca sanggup membedakan SOLID (single responsibility dari open/closed dan memilih pendekatan yang tepat untuk masing-masing di dalam pertanyaan terbuka seputar SOLID (single responsibility, open/closed, Liskov substitution.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam pertanyaan terbuka seputar SOLID (single responsibility, open/closed, Liskov substitution</li>
    <li>Pokok hubungan dasar SOLID (single responsibility pada subbab ini</li>
    <li>Pokok open/closed pada subbab ini</li>
    <li>Kerangka: angka ajaib diganti konstanta bernama; dimensi hitung terkait: fungsi yang perlu kata dan saat dijelaskan sudah terlalu besar</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: SOLID (single responsibility, open/closed, Liskov substitution dipahami mengikuti pakem kelompok Pola Desain dan Kode Bersih — S pada SOLID: satu alasan untuk berubah. Pembaca dikenalkan pada kosakata pokoknya — SOLID (single responsibility; open/closed; liskov substitution — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di pertanyaan terbuka seputar SOLID (single responsibility, open/closed, Liskov substitution, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada SOLID (single responsibility, open/closed, Liskov substitution bertumpu pada pakem kelompok ini: angka ajaib diganti konstanta bernama. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal SOLID (single responsibility, open/closed, Liskov substitution dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi pertanyaan terbuka seputar SOLID (single responsibility, open/closed, Liskov substitution diambil kasus yang memuat SOLID (single responsibility, lalu SOLID (single responsibility, open/closed, Liskov substitution dikerjakan mengikuti pakem kode baik: mudah dibaca, dipelihara, diperluas sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data SOLID (single responsibility dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga SOLID (single responsibility, open/closed, Liskov substitution harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini pertanyaan terbuka seputar SOLID (single responsibility, open/closed, Liskov substitution dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pengertian SOLID (single responsibility, open/closed, Liskov substitution dan kedudukannya dalam bab ini") dan subbab berikutnya ("Bukti, data, dan contoh pendukung SOLID (single responsibility, open/closed, Liskov substitution") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian SOLID (single responsibility, open/closed, Liskov substitution dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, SOLID (single responsibility, open/closed, Liskov substitution kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung SOLID (single responsibility, open/closed, Liskov substitution", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Pemrograman dan Bahasa Pemrograman, subbab ini menempati simpul yang menghubungkan pertanyaan terbuka seputar SOLID (single responsibility, open/closed, Liskov substitution dengan pakem komentar hanya menjelaskan mengapa, bukan apa; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada SOLID (single responsibility, open/closed, Liskov substitution, kekeliruan khas pembaca adalah tertukar antara SOLID (single responsibility dan open/closed, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>C. Bukti, data, dan contoh pendukung SOLID (single responsibility, open/closed, Liskov substitution</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan SOLID (single responsibility, open/closed, Liskov substitution secara tepat dalam rangkaian pertanyaan terbuka seputar SOLID (single responsibility, open/closed, Liskov substitution. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai SOLID (single responsibility — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam pertanyaan terbuka seputar SOLID (single responsibility, open/closed, Liskov substitution</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung SOLID (single responsibility pada subbab ini</li>
    <li>Kerangka: S pada SOLID: satu alasan untuk berubah; kerangka kerja terkait: kode baik: mudah dibaca, dipelihara, diperluas</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: SOLID (single responsibility, open/closed, Liskov substitution dipahami mengikuti pakem kelompok Pola Desain dan Kode Bersih — S pada SOLID: satu alasan untuk berubah. Pembaca dikenalkan pada kosakata pokoknya — SOLID (single responsibility; open/closed; liskov substitution — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di pertanyaan terbuka seputar SOLID (single responsibility, open/closed, Liskov substitution, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada SOLID (single responsibility, open/closed, Liskov substitution bertumpu pada pakem kelompok ini: PEP 8 adalah konvensi gaya Python. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal SOLID (single responsibility, open/closed, Liskov substitution dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi pertanyaan terbuka seputar SOLID (single responsibility, open/closed, Liskov substitution diambil kasus yang memuat SOLID (single responsibility, lalu SOLID (single responsibility, open/closed, Liskov substitution dikerjakan mengikuti pakem angka ajaib diganti konstanta bernama sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data SOLID (single responsibility dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga SOLID (single responsibility, open/closed, Liskov substitution harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pertanyaan terbuka seputar SOLID (single responsibility, open/closed, Liskov substitution. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar SOLID (single responsibility, open/closed, Liskov substitution") dan subbab berikutnya ("Salah tafsir yang lazim mengenai SOLID (single responsibility, open/closed, Liskov substitution") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar SOLID (single responsibility, open/closed, Liskov substitution" sebagai bekal masuk; tanpa bekal itu, SOLID (single responsibility, open/closed, Liskov substitution kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai SOLID (single responsibility, open/closed, Liskov substitution", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Pemrograman dan Bahasa Pemrograman, subbab ini menempati simpul yang menghubungkan pertanyaan terbuka seputar SOLID (single responsibility, open/closed, Liskov substitution dengan pakem fungsi yang perlu kata dan saat dijelaskan sudah terlalu besar; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>D. Salah tafsir yang lazim mengenai SOLID (single responsibility, open/closed, Liskov substitution</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan SOLID (single responsibility, open/closed, Liskov substitution secara tepat dalam rangkaian pertanyaan terbuka seputar SOLID (single responsibility, open/closed, Liskov substitution. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok SOLID (single responsibility tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai SOLID (single responsibility dalam pertanyaan terbuka seputar SOLID (single responsibility, open/closed, Liskov substitution</li>
    <li>Pokok open/closed pada subbab ini</li>
    <li>Pokok liskov substitution pada subbab ini</li>
    <li>Kerangka: S pada SOLID: satu alasan untuk berubah; dimensi hitung terkait: fungsi yang perlu kata dan saat dijelaskan sudah terlalu besar</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah SOLID (single responsibility, open/closed, Liskov substitution, dibaca persis dalam pakem kelompok Pola Desain dan Kode Bersih: S pada SOLID: satu alasan untuk berubah. Istilah penyusunnya — SOLID (single responsibility; open/closed; liskov substitution — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam pertanyaan terbuka seputar SOLID (single responsibility, open/closed, Liskov substitution. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: komentar hanya menjelaskan mengapa, bukan apa. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks SOLID (single responsibility, open/closed, Liskov substitution.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada SOLID (single responsibility, open/closed, Liskov substitution, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang pertanyaan terbuka seputar SOLID (single responsibility, open/closed, Liskov substitution yang memuat SOLID (single responsibility: diketahui dan ditanyakan ditulis lebih dulu, pakem kode baik: mudah dibaca, dipelihara, diperluas diterapkan pada SOLID (single responsibility, open/closed, Liskov substitution baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada SOLID (single responsibility diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada SOLID (single responsibility, open/closed, Liskov substitution, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini pertanyaan terbuka seputar SOLID (single responsibility, open/closed, Liskov substitution dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung SOLID (single responsibility, open/closed, Liskov substitution") dan subbab berikutnya ("Sejarah singkat pemahaman tentang SOLID (single responsibility, open/closed, Liskov substitution") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung SOLID (single responsibility, open/closed, Liskov substitution" sebagai bekal masuk; tanpa bekal itu, SOLID (single responsibility, open/closed, Liskov substitution kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang SOLID (single responsibility, open/closed, Liskov substitution", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Pemrograman dan Bahasa Pemrograman, pokok ini bertumpu pada pakem angka ajaib diganti konstanta bernama dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada SOLID (single responsibility, open/closed, Liskov substitution ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (komentar hanya menjelaskan mengapa, bukan apa); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>E. Sejarah singkat pemahaman tentang SOLID (single responsibility, open/closed, Liskov substitution</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan SOLID (single responsibility, open/closed, Liskov substitution secara tepat dalam rangkaian pertanyaan terbuka seputar SOLID (single responsibility, open/closed, Liskov substitution. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil SOLID (single responsibility dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang SOLID (single responsibility dalam pertanyaan terbuka seputar SOLID (single responsibility, open/closed, Liskov substitution</li>
    <li>Pokok open/closed pada subbab ini</li>
    <li>Pokok liskov substitution pada subbab ini</li>
    <li>Kerangka: S pada SOLID: satu alasan untuk berubah; kerangka kerja terkait: kode baik: mudah dibaca, dipelihara, diperluas</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah SOLID (single responsibility, open/closed, Liskov substitution, dibaca persis dalam pakem kelompok Pola Desain dan Kode Bersih: S pada SOLID: satu alasan untuk berubah. Istilah penyusunnya — SOLID (single responsibility; open/closed; liskov substitution — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam pertanyaan terbuka seputar SOLID (single responsibility, open/closed, Liskov substitution. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: fungsi yang perlu kata dan saat dijelaskan sudah terlalu besar. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks SOLID (single responsibility, open/closed, Liskov substitution.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada SOLID (single responsibility, open/closed, Liskov substitution, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang pertanyaan terbuka seputar SOLID (single responsibility, open/closed, Liskov substitution yang memuat SOLID (single responsibility: diketahui dan ditanyakan ditulis lebih dulu, pakem angka ajaib diganti konstanta bernama diterapkan pada SOLID (single responsibility, open/closed, Liskov substitution baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada SOLID (single responsibility diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada SOLID (single responsibility, open/closed, Liskov substitution, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini pertanyaan terbuka seputar SOLID (single responsibility, open/closed, Liskov substitution dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai SOLID (single responsibility, open/closed, Liskov substitution") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam SOLID (single responsibility, open/closed, Liskov substitution") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai SOLID (single responsibility, open/closed, Liskov substitution" sebagai bekal masuk; tanpa bekal itu, SOLID (single responsibility, open/closed, Liskov substitution kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam SOLID (single responsibility, open/closed, Liskov substitution", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Pemrograman dan Bahasa Pemrograman, pokok ini bertumpu pada pakem kode baik: mudah dibaca, dipelihara, diperluas dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>F. Perbandingan dengan pendekatan lain dalam SOLID (single responsibility, open/closed, Liskov substitution</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan SOLID (single responsibility, open/closed, Liskov substitution secara tepat dalam rangkaian pertanyaan terbuka seputar SOLID (single responsibility, open/closed, Liskov substitution. Pada akhir subbab, pembaca sanggup membedakan SOLID (single responsibility dari open/closed dan memilih pendekatan yang tepat untuk masing-masing di dalam pertanyaan terbuka seputar SOLID (single responsibility, open/closed, Liskov substitution.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam SOLID (single responsibility dalam pertanyaan terbuka seputar SOLID (single responsibility, open/closed, Liskov substitution</li>
    <li>Pokok open/closed pada subbab ini</li>
    <li>Pokok liskov substitution pada subbab ini</li>
    <li>Kerangka: angka ajaib diganti konstanta bernama; dimensi hitung terkait: komentar hanya menjelaskan mengapa, bukan apa</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti SOLID (single responsibility, open/closed, Liskov substitution sebagaimana dirumuskan pakem kelompok Pola Desain dan Kode Bersih: S pada SOLID: satu alasan untuk berubah. Pembaca dikenalkan pada kosakata pokoknya — SOLID (single responsibility; open/closed; liskov substitution — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di pertanyaan terbuka seputar SOLID (single responsibility, open/closed, Liskov substitution, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur SOLID (single responsibility, open/closed, Liskov substitution diringkas oleh pakem kelompok berikut: fungsi yang perlu kata dan saat dijelaskan sudah terlalu besar. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi SOLID (single responsibility, open/closed, Liskov substitution pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus SOLID (single responsibility dari awal sampai akhir: rumusan soal, penerapan pakem kode baik: mudah dibaca, dipelihara, diperluas pada SOLID (single responsibility, open/closed, Liskov substitution, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data SOLID (single responsibility yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang SOLID (single responsibility, open/closed, Liskov substitution dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pertanyaan terbuka seputar SOLID (single responsibility, open/closed, Liskov substitution. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang SOLID (single responsibility, open/closed, Liskov substitution") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang SOLID (single responsibility, open/closed, Liskov substitution" sebagai bekal masuk; tanpa bekal itu, SOLID (single responsibility, open/closed, Liskov substitution kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal pertanyaan terbuka seputar SOLID (single responsibility, open/closed, Liskov substitution untuk dipakai pada bab berikutnya, "Model teoretis untuk aplikasi (maintainable code, refactoring)". Kedudukan subbab ini pada cabang Pemrograman dan Bahasa Pemrograman ditopang oleh pakem PEP 8 adalah konvensi gaya Python; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil SOLID (single responsibility, open/closed, Liskov substitution sebagai bahan mentahnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 17: Model teoretis untuk aplikasi (maintainable code, refactoring)</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "SOLID: Single hingga Dependency Inversion" (Bidang Ilmu Komputer, cabang Pemrograman dan Bahasa Pemrograman, kelompok Pola Desain dan Kode Bersih). Isi bab bergerak melalui mekanisme aplikasi (maintainable code, refactoring) langkah demi langkah; Penerapan aplikasi (maintainable code, refactoring) pada kasus nyata; Batas keabsahan dan kegagalan model aplikasi (maintainable code, refactoring); Salah tafsir yang lazim mengenai aplikasi (maintainable code, refactoring). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan model teoretis untuk aplikasi (maintainable code, refactoring) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Mekanisme aplikasi (maintainable code, refactoring) langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (maintainable code, refactoring) secara tepat dalam rangkaian model teoretis untuk aplikasi (maintainable code, refactoring). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok aplikasi (maintainable code tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme aplikasi (maintainable code dalam model teoretis untuk aplikasi (maintainable code, refactoring)</li>
    <li>Pokok refactoring) langkah demi langkah pada subbab ini</li>
    <li>Kerangka: angka ajaib diganti konstanta bernama; kerangka kerja terkait: kode baik: mudah dibaca, dipelihara, diperluas</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi (maintainable code, refactoring) dipahami mengikuti pakem kelompok Pola Desain dan Kode Bersih — PEP 8 adalah konvensi gaya Python. Unsur istilah yang menyusunnya (aplikasi (maintainable code; refactoring)) diurai lebih dulu, sebab kekeliruan pada model teoretis untuk aplikasi (maintainable code, refactoring) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi (maintainable code, refactoring) bertumpu pada pakem kelompok ini: fungsi yang perlu kata dan saat dijelaskan sudah terlalu besar. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi (maintainable code, refactoring) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi model teoretis untuk aplikasi (maintainable code, refactoring) diambil kasus yang memuat aplikasi (maintainable code, lalu aplikasi (maintainable code, refactoring) dikerjakan mengikuti pakem S pada SOLID: satu alasan untuk berubah sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi (maintainable code dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi (maintainable code, refactoring) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini model teoretis untuk aplikasi (maintainable code, refactoring) dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Penerapan aplikasi (maintainable code, refactoring) pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, aplikasi (maintainable code, refactoring) meletakkan bekal bagi seluruh rangkaian model teoretis untuk aplikasi (maintainable code, refactoring). Ke depan, hasilnya diteruskan ke "Penerapan aplikasi (maintainable code, refactoring) pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Pemrograman dan Bahasa Pemrograman, subbab ini menempati simpul yang menghubungkan model teoretis untuk aplikasi (maintainable code, refactoring) dengan pakem angka ajaib diganti konstanta bernama; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada aplikasi (maintainable code, refactoring), kekeliruan khas pembaca adalah tertukar antara aplikasi (maintainable code dan refactoring), serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>B. Penerapan aplikasi (maintainable code, refactoring) pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (maintainable code, refactoring) secara tepat dalam rangkaian model teoretis untuk aplikasi (maintainable code, refactoring). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok aplikasi (maintainable code tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan aplikasi (maintainable code dalam model teoretis untuk aplikasi (maintainable code, refactoring)</li>
    <li>Pokok refactoring) pada kasus nyata pada subbab ini</li>
    <li>Kerangka: angka ajaib diganti konstanta bernama; dimensi hitung terkait: kode baik: mudah dibaca, dipelihara, diperluas</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi (maintainable code, refactoring) dipahami mengikuti pakem kelompok Pola Desain dan Kode Bersih — S pada SOLID: satu alasan untuk berubah. Unsur istilah yang menyusunnya (aplikasi (maintainable code; refactoring)) diurai lebih dulu, sebab kekeliruan pada model teoretis untuk aplikasi (maintainable code, refactoring) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi (maintainable code, refactoring) bertumpu pada pakem kelompok ini: PEP 8 adalah konvensi gaya Python. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi (maintainable code, refactoring) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi model teoretis untuk aplikasi (maintainable code, refactoring) diambil kasus yang memuat aplikasi (maintainable code, lalu aplikasi (maintainable code, refactoring) dikerjakan mengikuti pakem angka ajaib diganti konstanta bernama sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi (maintainable code dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi (maintainable code, refactoring) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini model teoretis untuk aplikasi (maintainable code, refactoring) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Mekanisme aplikasi (maintainable code, refactoring) langkah demi langkah") dan subbab berikutnya ("Batas keabsahan dan kegagalan model aplikasi (maintainable code, refactoring)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme aplikasi (maintainable code, refactoring) langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, aplikasi (maintainable code, refactoring) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model aplikasi (maintainable code, refactoring)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Pemrograman dan Bahasa Pemrograman, subbab ini menempati simpul yang menghubungkan model teoretis untuk aplikasi (maintainable code, refactoring) dengan pakem kode baik: mudah dibaca, dipelihara, diperluas; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada aplikasi (maintainable code, refactoring), kekeliruan khas pembaca adalah tertukar antara aplikasi (maintainable code dan refactoring), serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>C. Batas keabsahan dan kegagalan model aplikasi (maintainable code, refactoring)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (maintainable code, refactoring) secara tepat dalam rangkaian model teoretis untuk aplikasi (maintainable code, refactoring). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok aplikasi (maintainable code tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam model teoretis untuk aplikasi (maintainable code, refactoring)</li>
    <li>Pokok kegagalan model aplikasi (maintainable code pada subbab ini</li>
    <li>Pokok refactoring) pada subbab ini</li>
    <li>Kerangka: fungsi yang perlu kata dan saat dijelaskan sudah terlalu besar; dimensi hitung terkait: S pada SOLID: satu alasan untuk berubah</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aplikasi (maintainable code, refactoring) sebagaimana dirumuskan pakem kelompok Pola Desain dan Kode Bersih: fungsi yang perlu kata dan saat dijelaskan sudah terlalu besar. Unsur istilah yang menyusunnya (aplikasi (maintainable code; refactoring)) diurai lebih dulu, sebab kekeliruan pada model teoretis untuk aplikasi (maintainable code, refactoring) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aplikasi (maintainable code, refactoring) diringkas oleh pakem kelompok berikut: kode baik: mudah dibaca, dipelihara, diperluas. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aplikasi (maintainable code, refactoring) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aplikasi (maintainable code dari awal sampai akhir: rumusan soal, penerapan pakem komentar hanya menjelaskan mengapa, bukan apa pada aplikasi (maintainable code, refactoring), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aplikasi (maintainable code yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aplikasi (maintainable code, refactoring) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam model teoretis untuk aplikasi (maintainable code, refactoring). Ruang subbab sebelumnya ("Penerapan aplikasi (maintainable code, refactoring) pada kasus nyata") dan subbab berikutnya ("Salah tafsir yang lazim mengenai aplikasi (maintainable code, refactoring)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan aplikasi (maintainable code, refactoring) pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, aplikasi (maintainable code, refactoring) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai aplikasi (maintainable code, refactoring)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Pemrograman dan Bahasa Pemrograman ditopang oleh pakem angka ajaib diganti konstanta bernama; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aplikasi (maintainable code, refactoring) sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>D. Salah tafsir yang lazim mengenai aplikasi (maintainable code, refactoring)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (maintainable code, refactoring) secara tepat dalam rangkaian model teoretis untuk aplikasi (maintainable code, refactoring). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai aplikasi (maintainable code — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai aplikasi (maintainable code dalam model teoretis untuk aplikasi (maintainable code, refactoring)</li>
    <li>Pokok refactoring) pada subbab ini</li>
    <li>Kerangka: S pada SOLID: satu alasan untuk berubah; dimensi hitung terkait: komentar hanya menjelaskan mengapa, bukan apa</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi (maintainable code, refactoring), dibaca persis dalam pakem kelompok Pola Desain dan Kode Bersih: PEP 8 adalah konvensi gaya Python. Unsur istilah yang menyusunnya (aplikasi (maintainable code; refactoring)) diurai lebih dulu, sebab kekeliruan pada model teoretis untuk aplikasi (maintainable code, refactoring) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: fungsi yang perlu kata dan saat dijelaskan sudah terlalu besar. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi (maintainable code, refactoring).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi (maintainable code, refactoring), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang model teoretis untuk aplikasi (maintainable code, refactoring) yang memuat aplikasi (maintainable code: diketahui dan ditanyakan ditulis lebih dulu, pakem S pada SOLID: satu alasan untuk berubah diterapkan pada aplikasi (maintainable code, refactoring) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi (maintainable code diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi (maintainable code, refactoring), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini model teoretis untuk aplikasi (maintainable code, refactoring) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model aplikasi (maintainable code, refactoring)") dan subbab berikutnya ("Sejarah singkat pemahaman tentang aplikasi (maintainable code, refactoring)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model aplikasi (maintainable code, refactoring)" sebagai bekal masuk; tanpa bekal itu, aplikasi (maintainable code, refactoring) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang aplikasi (maintainable code, refactoring)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Pemrograman dan Bahasa Pemrograman, pokok ini bertumpu pada pakem kode baik: mudah dibaca, dipelihara, diperluas dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada aplikasi (maintainable code, refactoring) ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (fungsi yang perlu kata dan saat dijelaskan sudah terlalu besar); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>E. Sejarah singkat pemahaman tentang aplikasi (maintainable code, refactoring)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (maintainable code, refactoring) secara tepat dalam rangkaian model teoretis untuk aplikasi (maintainable code, refactoring). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil aplikasi (maintainable code dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang aplikasi (maintainable code dalam model teoretis untuk aplikasi (maintainable code, refactoring)</li>
    <li>Pokok refactoring) pada subbab ini</li>
    <li>Kerangka: kode baik: mudah dibaca, dipelihara, diperluas; dimensi hitung terkait: angka ajaib diganti konstanta bernama</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi (maintainable code, refactoring), dibaca persis dalam pakem kelompok Pola Desain dan Kode Bersih: komentar hanya menjelaskan mengapa, bukan apa. Unsur istilah yang menyusunnya (aplikasi (maintainable code; refactoring)) diurai lebih dulu, sebab kekeliruan pada model teoretis untuk aplikasi (maintainable code, refactoring) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: PEP 8 adalah konvensi gaya Python. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi (maintainable code, refactoring).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi (maintainable code, refactoring), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang model teoretis untuk aplikasi (maintainable code, refactoring) yang memuat aplikasi (maintainable code: diketahui dan ditanyakan ditulis lebih dulu, pakem S pada SOLID: satu alasan untuk berubah diterapkan pada aplikasi (maintainable code, refactoring) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi (maintainable code diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi (maintainable code, refactoring), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam model teoretis untuk aplikasi (maintainable code, refactoring). Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai aplikasi (maintainable code, refactoring)") dan subbab berikutnya ("Sintesis sementara mengenai aplikasi (maintainable code, refactoring)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai aplikasi (maintainable code, refactoring)" sebagai bekal masuk; tanpa bekal itu, aplikasi (maintainable code, refactoring) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai aplikasi (maintainable code, refactoring)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Pemrograman dan Bahasa Pemrograman, pokok ini bertumpu pada pakem kode baik: mudah dibaca, dipelihara, diperluas dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>F. Sintesis sementara mengenai aplikasi (maintainable code, refactoring)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (maintainable code, refactoring) secara tepat dalam rangkaian model teoretis untuk aplikasi (maintainable code, refactoring). Pada akhir subbab, pembaca sanggup membedakan aplikasi (maintainable code dari refactoring) dan memilih pendekatan yang tepat untuk masing-masing di dalam model teoretis untuk aplikasi (maintainable code, refactoring).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai aplikasi (maintainable code dalam model teoretis untuk aplikasi (maintainable code, refactoring)</li>
    <li>Pokok refactoring) pada subbab ini</li>
    <li>Kerangka: PEP 8 adalah konvensi gaya Python; kerangka kerja terkait: angka ajaib diganti konstanta bernama</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aplikasi (maintainable code, refactoring) sebagaimana dirumuskan pakem kelompok Pola Desain dan Kode Bersih: kode baik: mudah dibaca, dipelihara, diperluas. Unsur istilah yang menyusunnya (aplikasi (maintainable code; refactoring)) diurai lebih dulu, sebab kekeliruan pada model teoretis untuk aplikasi (maintainable code, refactoring) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aplikasi (maintainable code, refactoring) diringkas oleh pakem kelompok berikut: S pada SOLID: satu alasan untuk berubah. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aplikasi (maintainable code, refactoring) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aplikasi (maintainable code dari awal sampai akhir: rumusan soal, penerapan pakem PEP 8 adalah konvensi gaya Python pada aplikasi (maintainable code, refactoring), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aplikasi (maintainable code yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aplikasi (maintainable code, refactoring) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini model teoretis untuk aplikasi (maintainable code, refactoring) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang aplikasi (maintainable code, refactoring)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang aplikasi (maintainable code, refactoring)" sebagai bekal masuk; tanpa bekal itu, aplikasi (maintainable code, refactoring) kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal model teoretis untuk aplikasi (maintainable code, refactoring) untuk dipakai pada bab berikutnya, "Salah tafsir yang lazim tentang SOLID (single responsibility, open/closed, Liskov substitution". Kedudukan subbab ini pada cabang Pemrograman dan Bahasa Pemrograman ditopang oleh pakem komentar hanya menjelaskan mengapa, bukan apa; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aplikasi (maintainable code, refactoring) sebagai bahan mentahnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 18: Salah tafsir yang lazim tentang SOLID (single responsibility, open/closed, Liskov substitution</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "SOLID: Single hingga Dependency Inversion" (Bidang Ilmu Komputer, cabang Pemrograman dan Bahasa Pemrograman, kelompok Pola Desain dan Kode Bersih). Isi bab bergerak melalui bukti, data, dan contoh pendukung SOLID (single responsibility, open/closed, Liskov substitution; Salah tafsir yang lazim mengenai SOLID (single responsibility, open/closed, Liskov substitution; Pertanyaan terbuka terkait SOLID (single responsibility, open/closed, Liskov substitution; Sejarah singkat pemahaman tentang SOLID (single responsibility, open/closed, Liskov substitution. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan salah tafsir yang lazim tentang SOLID (single responsibility, open/closed, Liskov substitution sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Bukti, data, dan contoh pendukung SOLID (single responsibility, open/closed, Liskov substitution</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan SOLID (single responsibility, open/closed, Liskov substitution secara tepat dalam rangkaian salah tafsir yang lazim tentang SOLID (single responsibility, open/closed, Liskov substitution. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai SOLID (single responsibility — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam salah tafsir yang lazim tentang SOLID (single responsibility, open/closed, Liskov substitution</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung SOLID (single responsibility pada subbab ini</li>
    <li>Kerangka: S pada SOLID: satu alasan untuk berubah; kerangka kerja terkait: PEP 8 adalah konvensi gaya Python</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah SOLID (single responsibility, open/closed, Liskov substitution, dibaca persis dalam pakem kelompok Pola Desain dan Kode Bersih: S pada SOLID: satu alasan untuk berubah. Unsur istilah yang menyusunnya (SOLID (single responsibility; open/closed; liskov substitution) diurai lebih dulu, sebab kekeliruan pada salah tafsir yang lazim tentang SOLID (single responsibility, open/closed, Liskov substitution umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: komentar hanya menjelaskan mengapa, bukan apa. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks SOLID (single responsibility, open/closed, Liskov substitution.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada SOLID (single responsibility, open/closed, Liskov substitution, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang salah tafsir yang lazim tentang SOLID (single responsibility, open/closed, Liskov substitution yang memuat SOLID (single responsibility: diketahui dan ditanyakan ditulis lebih dulu, pakem kode baik: mudah dibaca, dipelihara, diperluas diterapkan pada SOLID (single responsibility, open/closed, Liskov substitution baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada SOLID (single responsibility diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada SOLID (single responsibility, open/closed, Liskov substitution, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam salah tafsir yang lazim tentang SOLID (single responsibility, open/closed, Liskov substitution. Ruang subbab berikutnya ("Salah tafsir yang lazim mengenai SOLID (single responsibility, open/closed, Liskov substitution") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, SOLID (single responsibility, open/closed, Liskov substitution meletakkan bekal bagi seluruh rangkaian salah tafsir yang lazim tentang SOLID (single responsibility, open/closed, Liskov substitution. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai SOLID (single responsibility, open/closed, Liskov substitution", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Pemrograman dan Bahasa Pemrograman, pokok ini bertumpu pada pakem angka ajaib diganti konstanta bernama dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>B. Salah tafsir yang lazim mengenai SOLID (single responsibility, open/closed, Liskov substitution</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan SOLID (single responsibility, open/closed, Liskov substitution secara tepat dalam rangkaian salah tafsir yang lazim tentang SOLID (single responsibility, open/closed, Liskov substitution. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok SOLID (single responsibility tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai SOLID (single responsibility dalam salah tafsir yang lazim tentang SOLID (single responsibility, open/closed, Liskov substitution</li>
    <li>Pokok open/closed pada subbab ini</li>
    <li>Pokok liskov substitution pada subbab ini</li>
    <li>Kerangka: fungsi yang perlu kata dan saat dijelaskan sudah terlalu besar; kerangka kerja terkait: angka ajaib diganti konstanta bernama</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah SOLID (single responsibility, open/closed, Liskov substitution, dibaca persis dalam pakem kelompok Pola Desain dan Kode Bersih: S pada SOLID: satu alasan untuk berubah. Unsur istilah yang menyusunnya (SOLID (single responsibility; open/closed; liskov substitution) diurai lebih dulu, sebab kekeliruan pada salah tafsir yang lazim tentang SOLID (single responsibility, open/closed, Liskov substitution umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: PEP 8 adalah konvensi gaya Python. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks SOLID (single responsibility, open/closed, Liskov substitution.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada SOLID (single responsibility, open/closed, Liskov substitution, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang salah tafsir yang lazim tentang SOLID (single responsibility, open/closed, Liskov substitution yang memuat SOLID (single responsibility: diketahui dan ditanyakan ditulis lebih dulu, pakem komentar hanya menjelaskan mengapa, bukan apa diterapkan pada SOLID (single responsibility, open/closed, Liskov substitution baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada SOLID (single responsibility diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada SOLID (single responsibility, open/closed, Liskov substitution, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini salah tafsir yang lazim tentang SOLID (single responsibility, open/closed, Liskov substitution dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung SOLID (single responsibility, open/closed, Liskov substitution") dan subbab berikutnya ("Pertanyaan terbuka terkait SOLID (single responsibility, open/closed, Liskov substitution") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung SOLID (single responsibility, open/closed, Liskov substitution" sebagai bekal masuk; tanpa bekal itu, SOLID (single responsibility, open/closed, Liskov substitution kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait SOLID (single responsibility, open/closed, Liskov substitution", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Pemrograman dan Bahasa Pemrograman, pokok ini bertumpu pada pakem angka ajaib diganti konstanta bernama dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada SOLID (single responsibility, open/closed, Liskov substitution ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (PEP 8 adalah konvensi gaya Python); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>C. Pertanyaan terbuka terkait SOLID (single responsibility, open/closed, Liskov substitution</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan SOLID (single responsibility, open/closed, Liskov substitution secara tepat dalam rangkaian salah tafsir yang lazim tentang SOLID (single responsibility, open/closed, Liskov substitution. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok SOLID (single responsibility tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait SOLID (single responsibility dalam salah tafsir yang lazim tentang SOLID (single responsibility, open/closed, Liskov substitution</li>
    <li>Pokok open/closed pada subbab ini</li>
    <li>Pokok liskov substitution pada subbab ini</li>
    <li>Kerangka: PEP 8 adalah konvensi gaya Python; dimensi hitung terkait: angka ajaib diganti konstanta bernama</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah SOLID (single responsibility, open/closed, Liskov substitution, dibaca persis dalam pakem kelompok Pola Desain dan Kode Bersih: S pada SOLID: satu alasan untuk berubah. Pembaca dikenalkan pada kosakata pokoknya — SOLID (single responsibility; open/closed; liskov substitution — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di salah tafsir yang lazim tentang SOLID (single responsibility, open/closed, Liskov substitution, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: PEP 8 adalah konvensi gaya Python. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks SOLID (single responsibility, open/closed, Liskov substitution.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada SOLID (single responsibility, open/closed, Liskov substitution, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang salah tafsir yang lazim tentang SOLID (single responsibility, open/closed, Liskov substitution yang memuat SOLID (single responsibility: diketahui dan ditanyakan ditulis lebih dulu, pakem angka ajaib diganti konstanta bernama diterapkan pada SOLID (single responsibility, open/closed, Liskov substitution baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada SOLID (single responsibility diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada SOLID (single responsibility, open/closed, Liskov substitution, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam salah tafsir yang lazim tentang SOLID (single responsibility, open/closed, Liskov substitution. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai SOLID (single responsibility, open/closed, Liskov substitution") dan subbab berikutnya ("Sejarah singkat pemahaman tentang SOLID (single responsibility, open/closed, Liskov substitution") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai SOLID (single responsibility, open/closed, Liskov substitution" sebagai bekal masuk; tanpa bekal itu, SOLID (single responsibility, open/closed, Liskov substitution kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang SOLID (single responsibility, open/closed, Liskov substitution", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Pemrograman dan Bahasa Pemrograman, pokok ini bertumpu pada pakem kode baik: mudah dibaca, dipelihara, diperluas dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>D. Sejarah singkat pemahaman tentang SOLID (single responsibility, open/closed, Liskov substitution</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan SOLID (single responsibility, open/closed, Liskov substitution secara tepat dalam rangkaian salah tafsir yang lazim tentang SOLID (single responsibility, open/closed, Liskov substitution. Pada akhir subbab, pembaca sanggup membedakan SOLID (single responsibility dari open/closed dan memilih pendekatan yang tepat untuk masing-masing di dalam salah tafsir yang lazim tentang SOLID (single responsibility, open/closed, Liskov substitution.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang SOLID (single responsibility dalam salah tafsir yang lazim tentang SOLID (single responsibility, open/closed, Liskov substitution</li>
    <li>Pokok open/closed pada subbab ini</li>
    <li>Pokok liskov substitution pada subbab ini</li>
    <li>Kerangka: fungsi yang perlu kata dan saat dijelaskan sudah terlalu besar; kerangka kerja terkait: angka ajaib diganti konstanta bernama</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah SOLID (single responsibility, open/closed, Liskov substitution, dibaca persis dalam pakem kelompok Pola Desain dan Kode Bersih: S pada SOLID: satu alasan untuk berubah. Istilah penyusunnya — SOLID (single responsibility; open/closed; liskov substitution — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam salah tafsir yang lazim tentang SOLID (single responsibility, open/closed, Liskov substitution. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: PEP 8 adalah konvensi gaya Python. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks SOLID (single responsibility, open/closed, Liskov substitution.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada SOLID (single responsibility, open/closed, Liskov substitution, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang salah tafsir yang lazim tentang SOLID (single responsibility, open/closed, Liskov substitution yang memuat SOLID (single responsibility: diketahui dan ditanyakan ditulis lebih dulu, pakem fungsi yang perlu kata dan saat dijelaskan sudah terlalu besar diterapkan pada SOLID (single responsibility, open/closed, Liskov substitution baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada SOLID (single responsibility diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada SOLID (single responsibility, open/closed, Liskov substitution, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini salah tafsir yang lazim tentang SOLID (single responsibility, open/closed, Liskov substitution dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait SOLID (single responsibility, open/closed, Liskov substitution") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam SOLID (single responsibility, open/closed, Liskov substitution") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait SOLID (single responsibility, open/closed, Liskov substitution" sebagai bekal masuk; tanpa bekal itu, SOLID (single responsibility, open/closed, Liskov substitution kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam SOLID (single responsibility, open/closed, Liskov substitution", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Pemrograman dan Bahasa Pemrograman, pokok ini bertumpu pada pakem komentar hanya menjelaskan mengapa, bukan apa dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>E. Perbandingan dengan pendekatan lain dalam SOLID (single responsibility, open/closed, Liskov substitution</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan SOLID (single responsibility, open/closed, Liskov substitution secara tepat dalam rangkaian salah tafsir yang lazim tentang SOLID (single responsibility, open/closed, Liskov substitution. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil SOLID (single responsibility dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam SOLID (single responsibility dalam salah tafsir yang lazim tentang SOLID (single responsibility, open/closed, Liskov substitution</li>
    <li>Pokok open/closed pada subbab ini</li>
    <li>Pokok liskov substitution pada subbab ini</li>
    <li>Kerangka: angka ajaib diganti konstanta bernama; kerangka kerja terkait: PEP 8 adalah konvensi gaya Python</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah SOLID (single responsibility, open/closed, Liskov substitution, dibaca persis dalam pakem kelompok Pola Desain dan Kode Bersih: S pada SOLID: satu alasan untuk berubah. Unsur istilah yang menyusunnya (SOLID (single responsibility; open/closed; liskov substitution) diurai lebih dulu, sebab kekeliruan pada salah tafsir yang lazim tentang SOLID (single responsibility, open/closed, Liskov substitution umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: fungsi yang perlu kata dan saat dijelaskan sudah terlalu besar. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks SOLID (single responsibility, open/closed, Liskov substitution.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada SOLID (single responsibility, open/closed, Liskov substitution, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang salah tafsir yang lazim tentang SOLID (single responsibility, open/closed, Liskov substitution yang memuat SOLID (single responsibility: diketahui dan ditanyakan ditulis lebih dulu, pakem PEP 8 adalah konvensi gaya Python diterapkan pada SOLID (single responsibility, open/closed, Liskov substitution baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada SOLID (single responsibility diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada SOLID (single responsibility, open/closed, Liskov substitution, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam salah tafsir yang lazim tentang SOLID (single responsibility, open/closed, Liskov substitution. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang SOLID (single responsibility, open/closed, Liskov substitution") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang SOLID (single responsibility, open/closed, Liskov substitution" sebagai bekal masuk; tanpa bekal itu, SOLID (single responsibility, open/closed, Liskov substitution kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal salah tafsir yang lazim tentang SOLID (single responsibility, open/closed, Liskov substitution untuk dipakai pada bab berikutnya, "Perbandingan pendekatan dalam memahami aplikasi (maintainable code, refactoring)". Pada peta cabang Pemrograman dan Bahasa Pemrograman, pokok ini bertumpu pada pakem angka ajaib diganti konstanta bernama dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 19: Perbandingan pendekatan dalam memahami aplikasi (maintainable code, refactoring)</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "SOLID: Single hingga Dependency Inversion" (Bidang Ilmu Komputer, cabang Pemrograman dan Bahasa Pemrograman, kelompok Pola Desain dan Kode Bersih). Isi bab bergerak melalui bukti, data, dan contoh pendukung aplikasi (maintainable code, refactoring); Penerapan aplikasi (maintainable code, refactoring) pada kasus nyata; Batas keabsahan dan kegagalan model aplikasi (maintainable code, refactoring); Sejarah singkat pemahaman tentang aplikasi (maintainable code, refactoring). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan perbandingan pendekatan dalam memahami aplikasi (maintainable code, refactoring) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Bukti, data, dan contoh pendukung aplikasi (maintainable code, refactoring)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (maintainable code, refactoring) secara tepat dalam rangkaian perbandingan pendekatan dalam memahami aplikasi (maintainable code, refactoring). Pada akhir subbab, pembaca sanggup membedakan aplikasi (maintainable code dari refactoring) dan memilih pendekatan yang tepat untuk masing-masing di dalam perbandingan pendekatan dalam memahami aplikasi (maintainable code, refactoring).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam perbandingan pendekatan dalam memahami aplikasi (maintainable code, refactoring)</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung aplikasi (maintainable code pada subbab ini</li>
    <li>Kerangka: S pada SOLID: satu alasan untuk berubah; kerangka kerja terkait: komentar hanya menjelaskan mengapa, bukan apa</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi (maintainable code, refactoring) dipahami mengikuti pakem kelompok Pola Desain dan Kode Bersih — fungsi yang perlu kata dan saat dijelaskan sudah terlalu besar. Pembaca dikenalkan pada kosakata pokoknya — aplikasi (maintainable code; refactoring) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di perbandingan pendekatan dalam memahami aplikasi (maintainable code, refactoring), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi (maintainable code, refactoring) bertumpu pada pakem kelompok ini: komentar hanya menjelaskan mengapa, bukan apa. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi (maintainable code, refactoring) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi perbandingan pendekatan dalam memahami aplikasi (maintainable code, refactoring) diambil kasus yang memuat aplikasi (maintainable code, lalu aplikasi (maintainable code, refactoring) dikerjakan mengikuti pakem kode baik: mudah dibaca, dipelihara, diperluas sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi (maintainable code dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi (maintainable code, refactoring) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam perbandingan pendekatan dalam memahami aplikasi (maintainable code, refactoring). Ruang subbab berikutnya ("Penerapan aplikasi (maintainable code, refactoring) pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, aplikasi (maintainable code, refactoring) meletakkan bekal bagi seluruh rangkaian perbandingan pendekatan dalam memahami aplikasi (maintainable code, refactoring). Ke depan, hasilnya diteruskan ke "Penerapan aplikasi (maintainable code, refactoring) pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Pemrograman dan Bahasa Pemrograman, subbab ini menempati simpul yang menghubungkan perbandingan pendekatan dalam memahami aplikasi (maintainable code, refactoring) dengan pakem PEP 8 adalah konvensi gaya Python; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>B. Penerapan aplikasi (maintainable code, refactoring) pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (maintainable code, refactoring) secara tepat dalam rangkaian perbandingan pendekatan dalam memahami aplikasi (maintainable code, refactoring). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok aplikasi (maintainable code tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan aplikasi (maintainable code dalam perbandingan pendekatan dalam memahami aplikasi (maintainable code, refactoring)</li>
    <li>Pokok refactoring) pada kasus nyata pada subbab ini</li>
    <li>Kerangka: fungsi yang perlu kata dan saat dijelaskan sudah terlalu besar; kerangka kerja terkait: S pada SOLID: satu alasan untuk berubah</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi (maintainable code, refactoring), dibaca persis dalam pakem kelompok Pola Desain dan Kode Bersih: kode baik: mudah dibaca, dipelihara, diperluas. Pembaca dikenalkan pada kosakata pokoknya — aplikasi (maintainable code; refactoring) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di perbandingan pendekatan dalam memahami aplikasi (maintainable code, refactoring), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: fungsi yang perlu kata dan saat dijelaskan sudah terlalu besar. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi (maintainable code, refactoring).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi (maintainable code, refactoring), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang perbandingan pendekatan dalam memahami aplikasi (maintainable code, refactoring) yang memuat aplikasi (maintainable code: diketahui dan ditanyakan ditulis lebih dulu, pakem angka ajaib diganti konstanta bernama diterapkan pada aplikasi (maintainable code, refactoring) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi (maintainable code diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi (maintainable code, refactoring), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini perbandingan pendekatan dalam memahami aplikasi (maintainable code, refactoring) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung aplikasi (maintainable code, refactoring)") dan subbab berikutnya ("Batas keabsahan dan kegagalan model aplikasi (maintainable code, refactoring)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung aplikasi (maintainable code, refactoring)" sebagai bekal masuk; tanpa bekal itu, aplikasi (maintainable code, refactoring) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model aplikasi (maintainable code, refactoring)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Pemrograman dan Bahasa Pemrograman, pokok ini bertumpu pada pakem komentar hanya menjelaskan mengapa, bukan apa dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada aplikasi (maintainable code, refactoring) ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (fungsi yang perlu kata dan saat dijelaskan sudah terlalu besar); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>C. Batas keabsahan dan kegagalan model aplikasi (maintainable code, refactoring)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (maintainable code, refactoring) secara tepat dalam rangkaian perbandingan pendekatan dalam memahami aplikasi (maintainable code, refactoring). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil aplikasi (maintainable code dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam perbandingan pendekatan dalam memahami aplikasi (maintainable code, refactoring)</li>
    <li>Pokok kegagalan model aplikasi (maintainable code pada subbab ini</li>
    <li>Pokok refactoring) pada subbab ini</li>
    <li>Kerangka: angka ajaib diganti konstanta bernama; kerangka kerja terkait: komentar hanya menjelaskan mengapa, bukan apa</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi (maintainable code, refactoring) dipahami mengikuti pakem kelompok Pola Desain dan Kode Bersih — PEP 8 adalah konvensi gaya Python. Pembaca dikenalkan pada kosakata pokoknya — aplikasi (maintainable code; refactoring) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di perbandingan pendekatan dalam memahami aplikasi (maintainable code, refactoring), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi (maintainable code, refactoring) bertumpu pada pakem kelompok ini: fungsi yang perlu kata dan saat dijelaskan sudah terlalu besar. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi (maintainable code, refactoring) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi perbandingan pendekatan dalam memahami aplikasi (maintainable code, refactoring) diambil kasus yang memuat aplikasi (maintainable code, lalu aplikasi (maintainable code, refactoring) dikerjakan mengikuti pakem kode baik: mudah dibaca, dipelihara, diperluas sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi (maintainable code dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi (maintainable code, refactoring) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini perbandingan pendekatan dalam memahami aplikasi (maintainable code, refactoring) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Penerapan aplikasi (maintainable code, refactoring) pada kasus nyata") dan subbab berikutnya ("Sejarah singkat pemahaman tentang aplikasi (maintainable code, refactoring)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan aplikasi (maintainable code, refactoring) pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, aplikasi (maintainable code, refactoring) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang aplikasi (maintainable code, refactoring)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Pemrograman dan Bahasa Pemrograman, subbab ini menempati simpul yang menghubungkan perbandingan pendekatan dalam memahami aplikasi (maintainable code, refactoring) dengan pakem S pada SOLID: satu alasan untuk berubah; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>D. Sejarah singkat pemahaman tentang aplikasi (maintainable code, refactoring)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (maintainable code, refactoring) secara tepat dalam rangkaian perbandingan pendekatan dalam memahami aplikasi (maintainable code, refactoring). Pada akhir subbab, pembaca sanggup membedakan aplikasi (maintainable code dari refactoring) dan memilih pendekatan yang tepat untuk masing-masing di dalam perbandingan pendekatan dalam memahami aplikasi (maintainable code, refactoring).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang aplikasi (maintainable code dalam perbandingan pendekatan dalam memahami aplikasi (maintainable code, refactoring)</li>
    <li>Pokok refactoring) pada subbab ini</li>
    <li>Kerangka: komentar hanya menjelaskan mengapa, bukan apa; dimensi hitung terkait: angka ajaib diganti konstanta bernama</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi (maintainable code, refactoring), dibaca persis dalam pakem kelompok Pola Desain dan Kode Bersih: kode baik: mudah dibaca, dipelihara, diperluas. Istilah penyusunnya — aplikasi (maintainable code; refactoring) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam perbandingan pendekatan dalam memahami aplikasi (maintainable code, refactoring). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: komentar hanya menjelaskan mengapa, bukan apa. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi (maintainable code, refactoring).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi (maintainable code, refactoring), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang perbandingan pendekatan dalam memahami aplikasi (maintainable code, refactoring) yang memuat aplikasi (maintainable code: diketahui dan ditanyakan ditulis lebih dulu, pakem S pada SOLID: satu alasan untuk berubah diterapkan pada aplikasi (maintainable code, refactoring) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi (maintainable code diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi (maintainable code, refactoring), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini perbandingan pendekatan dalam memahami aplikasi (maintainable code, refactoring) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model aplikasi (maintainable code, refactoring)") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam aplikasi (maintainable code, refactoring)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model aplikasi (maintainable code, refactoring)" sebagai bekal masuk; tanpa bekal itu, aplikasi (maintainable code, refactoring) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam aplikasi (maintainable code, refactoring)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Pemrograman dan Bahasa Pemrograman, pokok ini bertumpu pada pakem angka ajaib diganti konstanta bernama dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>E. Perbandingan dengan pendekatan lain dalam aplikasi (maintainable code, refactoring)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (maintainable code, refactoring) secara tepat dalam rangkaian perbandingan pendekatan dalam memahami aplikasi (maintainable code, refactoring). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok aplikasi (maintainable code tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam aplikasi (maintainable code dalam perbandingan pendekatan dalam memahami aplikasi (maintainable code, refactoring)</li>
    <li>Pokok refactoring) pada subbab ini</li>
    <li>Kerangka: PEP 8 adalah konvensi gaya Python; dimensi hitung terkait: angka ajaib diganti konstanta bernama</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi (maintainable code, refactoring), dibaca persis dalam pakem kelompok Pola Desain dan Kode Bersih: kode baik: mudah dibaca, dipelihara, diperluas. Pembaca dikenalkan pada kosakata pokoknya — aplikasi (maintainable code; refactoring) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di perbandingan pendekatan dalam memahami aplikasi (maintainable code, refactoring), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: fungsi yang perlu kata dan saat dijelaskan sudah terlalu besar. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi (maintainable code, refactoring).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi (maintainable code, refactoring), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang perbandingan pendekatan dalam memahami aplikasi (maintainable code, refactoring) yang memuat aplikasi (maintainable code: diketahui dan ditanyakan ditulis lebih dulu, pakem PEP 8 adalah konvensi gaya Python diterapkan pada aplikasi (maintainable code, refactoring) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi (maintainable code diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi (maintainable code, refactoring), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam perbandingan pendekatan dalam memahami aplikasi (maintainable code, refactoring). Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang aplikasi (maintainable code, refactoring)") dan subbab berikutnya ("Sintesis sementara mengenai aplikasi (maintainable code, refactoring)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang aplikasi (maintainable code, refactoring)" sebagai bekal masuk; tanpa bekal itu, aplikasi (maintainable code, refactoring) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai aplikasi (maintainable code, refactoring)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Pemrograman dan Bahasa Pemrograman, pokok ini bertumpu pada pakem angka ajaib diganti konstanta bernama dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>F. Sintesis sementara mengenai aplikasi (maintainable code, refactoring)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (maintainable code, refactoring) secara tepat dalam rangkaian perbandingan pendekatan dalam memahami aplikasi (maintainable code, refactoring). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok aplikasi (maintainable code tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai aplikasi (maintainable code dalam perbandingan pendekatan dalam memahami aplikasi (maintainable code, refactoring)</li>
    <li>Pokok refactoring) pada subbab ini</li>
    <li>Kerangka: komentar hanya menjelaskan mengapa, bukan apa; dimensi hitung terkait: PEP 8 adalah konvensi gaya Python</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi (maintainable code, refactoring), dibaca persis dalam pakem kelompok Pola Desain dan Kode Bersih: fungsi yang perlu kata dan saat dijelaskan sudah terlalu besar. Unsur istilah yang menyusunnya (aplikasi (maintainable code; refactoring)) diurai lebih dulu, sebab kekeliruan pada perbandingan pendekatan dalam memahami aplikasi (maintainable code, refactoring) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: S pada SOLID: satu alasan untuk berubah. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi (maintainable code, refactoring).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi (maintainable code, refactoring), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang perbandingan pendekatan dalam memahami aplikasi (maintainable code, refactoring) yang memuat aplikasi (maintainable code: diketahui dan ditanyakan ditulis lebih dulu, pakem angka ajaib diganti konstanta bernama diterapkan pada aplikasi (maintainable code, refactoring) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi (maintainable code diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi (maintainable code, refactoring), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini perbandingan pendekatan dalam memahami aplikasi (maintainable code, refactoring) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam aplikasi (maintainable code, refactoring)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Perbandingan dengan pendekatan lain dalam aplikasi (maintainable code, refactoring)" sebagai bekal masuk; tanpa bekal itu, aplikasi (maintainable code, refactoring) kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal perbandingan pendekatan dalam memahami aplikasi (maintainable code, refactoring) untuk dipakai pada bab berikutnya, "Studi kasus: SOLID (single responsibility, open/closed, Liskov substitution pada sistem nyata". Pada peta cabang Pemrograman dan Bahasa Pemrograman, pokok ini bertumpu pada pakem komentar hanya menjelaskan mengapa, bukan apa dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 20: Studi kasus: SOLID (single responsibility, open/closed, Liskov substitution pada sistem nyata</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "SOLID: Single hingga Dependency Inversion" (Bidang Ilmu Komputer, cabang Pemrograman dan Bahasa Pemrograman, kelompok Pola Desain dan Kode Bersih). Isi bab bergerak melalui mekanisme SOLID (single responsibility, open/closed, Liskov substitution langkah demi langkah; Bukti, data, dan contoh pendukung SOLID (single responsibility, open/closed, Liskov substitution; Penerapan SOLID (single responsibility, open/closed, Liskov substitution pada kasus nyata; Salah tafsir yang lazim mengenai SOLID (single responsibility, open/closed, Liskov substitution. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan studi kasus: SOLID (single responsibility, open/closed, Liskov substitution pada sistem nyata sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Mekanisme SOLID (single responsibility, open/closed, Liskov substitution langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan SOLID (single responsibility, open/closed, Liskov substitution secara tepat dalam rangkaian studi kasus: SOLID (single responsibility, open/closed, Liskov substitution pada sistem nyata. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok SOLID (single responsibility tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme SOLID (single responsibility dalam studi kasus: SOLID (single responsibility, open/closed, Liskov substitution pada sistem nyata</li>
    <li>Pokok open/closed pada subbab ini</li>
    <li>Pokok liskov substitution langkah demi langkah pada subbab ini</li>
    <li>Kerangka: S pada SOLID: satu alasan untuk berubah; kerangka kerja terkait: PEP 8 adalah konvensi gaya Python</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: SOLID (single responsibility, open/closed, Liskov substitution dipahami mengikuti pakem kelompok Pola Desain dan Kode Bersih — S pada SOLID: satu alasan untuk berubah. Unsur istilah yang menyusunnya (SOLID (single responsibility; open/closed; liskov substitution) diurai lebih dulu, sebab kekeliruan pada studi kasus: SOLID (single responsibility, open/closed, Liskov substitution pada sistem nyata umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada SOLID (single responsibility, open/closed, Liskov substitution bertumpu pada pakem kelompok ini: fungsi yang perlu kata dan saat dijelaskan sudah terlalu besar. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal SOLID (single responsibility, open/closed, Liskov substitution dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi studi kasus: SOLID (single responsibility, open/closed, Liskov substitution pada sistem nyata diambil kasus yang memuat SOLID (single responsibility, lalu SOLID (single responsibility, open/closed, Liskov substitution dikerjakan mengikuti pakem angka ajaib diganti konstanta bernama sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data SOLID (single responsibility dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga SOLID (single responsibility, open/closed, Liskov substitution harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini studi kasus: SOLID (single responsibility, open/closed, Liskov substitution pada sistem nyata dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung SOLID (single responsibility, open/closed, Liskov substitution") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, SOLID (single responsibility, open/closed, Liskov substitution meletakkan bekal bagi seluruh rangkaian studi kasus: SOLID (single responsibility, open/closed, Liskov substitution pada sistem nyata. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung SOLID (single responsibility, open/closed, Liskov substitution", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Pemrograman dan Bahasa Pemrograman, subbab ini menempati simpul yang menghubungkan studi kasus: SOLID (single responsibility, open/closed, Liskov substitution pada sistem nyata dengan pakem komentar hanya menjelaskan mengapa, bukan apa; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada SOLID (single responsibility, open/closed, Liskov substitution, kekeliruan khas pembaca adalah tertukar antara SOLID (single responsibility dan open/closed, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung SOLID (single responsibility, open/closed, Liskov substitution</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan SOLID (single responsibility, open/closed, Liskov substitution secara tepat dalam rangkaian studi kasus: SOLID (single responsibility, open/closed, Liskov substitution pada sistem nyata. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil SOLID (single responsibility dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam studi kasus: SOLID (single responsibility, open/closed, Liskov substitution pada sistem nyata</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung SOLID (single responsibility pada subbab ini</li>
    <li>Kerangka: fungsi yang perlu kata dan saat dijelaskan sudah terlalu besar; kerangka kerja terkait: S pada SOLID: satu alasan untuk berubah</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: SOLID (single responsibility, open/closed, Liskov substitution dipahami mengikuti pakem kelompok Pola Desain dan Kode Bersih — S pada SOLID: satu alasan untuk berubah. Unsur istilah yang menyusunnya (SOLID (single responsibility; open/closed; liskov substitution) diurai lebih dulu, sebab kekeliruan pada studi kasus: SOLID (single responsibility, open/closed, Liskov substitution pada sistem nyata umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada SOLID (single responsibility, open/closed, Liskov substitution bertumpu pada pakem kelompok ini: komentar hanya menjelaskan mengapa, bukan apa. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal SOLID (single responsibility, open/closed, Liskov substitution dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi studi kasus: SOLID (single responsibility, open/closed, Liskov substitution pada sistem nyata diambil kasus yang memuat SOLID (single responsibility, lalu SOLID (single responsibility, open/closed, Liskov substitution dikerjakan mengikuti pakem fungsi yang perlu kata dan saat dijelaskan sudah terlalu besar sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data SOLID (single responsibility dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga SOLID (single responsibility, open/closed, Liskov substitution harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini studi kasus: SOLID (single responsibility, open/closed, Liskov substitution pada sistem nyata dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Mekanisme SOLID (single responsibility, open/closed, Liskov substitution langkah demi langkah") dan subbab berikutnya ("Penerapan SOLID (single responsibility, open/closed, Liskov substitution pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme SOLID (single responsibility, open/closed, Liskov substitution langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, SOLID (single responsibility, open/closed, Liskov substitution kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan SOLID (single responsibility, open/closed, Liskov substitution pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Pemrograman dan Bahasa Pemrograman, subbab ini menempati simpul yang menghubungkan studi kasus: SOLID (single responsibility, open/closed, Liskov substitution pada sistem nyata dengan pakem kode baik: mudah dibaca, dipelihara, diperluas; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>C. Penerapan SOLID (single responsibility, open/closed, Liskov substitution pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan SOLID (single responsibility, open/closed, Liskov substitution secara tepat dalam rangkaian studi kasus: SOLID (single responsibility, open/closed, Liskov substitution pada sistem nyata. Pada akhir subbab, pembaca sanggup membedakan SOLID (single responsibility dari open/closed dan memilih pendekatan yang tepat untuk masing-masing di dalam studi kasus: SOLID (single responsibility, open/closed, Liskov substitution pada sistem nyata.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan SOLID (single responsibility dalam studi kasus: SOLID (single responsibility, open/closed, Liskov substitution pada sistem nyata</li>
    <li>Pokok open/closed pada subbab ini</li>
    <li>Pokok liskov substitution pada kasus nyata pada subbab ini</li>
    <li>Kerangka: S pada SOLID: satu alasan untuk berubah; kerangka kerja terkait: komentar hanya menjelaskan mengapa, bukan apa</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti SOLID (single responsibility, open/closed, Liskov substitution sebagaimana dirumuskan pakem kelompok Pola Desain dan Kode Bersih: S pada SOLID: satu alasan untuk berubah. Pembaca dikenalkan pada kosakata pokoknya — SOLID (single responsibility; open/closed; liskov substitution — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di studi kasus: SOLID (single responsibility, open/closed, Liskov substitution pada sistem nyata, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur SOLID (single responsibility, open/closed, Liskov substitution diringkas oleh pakem kelompok berikut: kode baik: mudah dibaca, dipelihara, diperluas. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi SOLID (single responsibility, open/closed, Liskov substitution pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus SOLID (single responsibility dari awal sampai akhir: rumusan soal, penerapan pakem PEP 8 adalah konvensi gaya Python pada SOLID (single responsibility, open/closed, Liskov substitution, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data SOLID (single responsibility yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang SOLID (single responsibility, open/closed, Liskov substitution dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam studi kasus: SOLID (single responsibility, open/closed, Liskov substitution pada sistem nyata. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung SOLID (single responsibility, open/closed, Liskov substitution") dan subbab berikutnya ("Salah tafsir yang lazim mengenai SOLID (single responsibility, open/closed, Liskov substitution") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung SOLID (single responsibility, open/closed, Liskov substitution" sebagai bekal masuk; tanpa bekal itu, SOLID (single responsibility, open/closed, Liskov substitution kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai SOLID (single responsibility, open/closed, Liskov substitution", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Pemrograman dan Bahasa Pemrograman ditopang oleh pakem komentar hanya menjelaskan mengapa, bukan apa; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil SOLID (single responsibility, open/closed, Liskov substitution sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada SOLID (single responsibility, open/closed, Liskov substitution rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam studi kasus: SOLID (single responsibility, open/closed, Liskov substitution pada sistem nyata. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem kode baik: mudah dibaca, dipelihara, diperluas, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>D. Salah tafsir yang lazim mengenai SOLID (single responsibility, open/closed, Liskov substitution</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan SOLID (single responsibility, open/closed, Liskov substitution secara tepat dalam rangkaian studi kasus: SOLID (single responsibility, open/closed, Liskov substitution pada sistem nyata. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok SOLID (single responsibility tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai SOLID (single responsibility dalam studi kasus: SOLID (single responsibility, open/closed, Liskov substitution pada sistem nyata</li>
    <li>Pokok open/closed pada subbab ini</li>
    <li>Pokok liskov substitution pada subbab ini</li>
    <li>Kerangka: komentar hanya menjelaskan mengapa, bukan apa; dimensi hitung terkait: kode baik: mudah dibaca, dipelihara, diperluas</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: SOLID (single responsibility, open/closed, Liskov substitution dipahami mengikuti pakem kelompok Pola Desain dan Kode Bersih — S pada SOLID: satu alasan untuk berubah. Pembaca dikenalkan pada kosakata pokoknya — SOLID (single responsibility; open/closed; liskov substitution — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di studi kasus: SOLID (single responsibility, open/closed, Liskov substitution pada sistem nyata, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada SOLID (single responsibility, open/closed, Liskov substitution bertumpu pada pakem kelompok ini: fungsi yang perlu kata dan saat dijelaskan sudah terlalu besar. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal SOLID (single responsibility, open/closed, Liskov substitution dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi studi kasus: SOLID (single responsibility, open/closed, Liskov substitution pada sistem nyata diambil kasus yang memuat SOLID (single responsibility, lalu SOLID (single responsibility, open/closed, Liskov substitution dikerjakan mengikuti pakem angka ajaib diganti konstanta bernama sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data SOLID (single responsibility dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga SOLID (single responsibility, open/closed, Liskov substitution harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam studi kasus: SOLID (single responsibility, open/closed, Liskov substitution pada sistem nyata. Ruang subbab sebelumnya ("Penerapan SOLID (single responsibility, open/closed, Liskov substitution pada kasus nyata") dan subbab berikutnya ("Pertanyaan terbuka terkait SOLID (single responsibility, open/closed, Liskov substitution") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan SOLID (single responsibility, open/closed, Liskov substitution pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, SOLID (single responsibility, open/closed, Liskov substitution kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait SOLID (single responsibility, open/closed, Liskov substitution", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Pemrograman dan Bahasa Pemrograman, subbab ini menempati simpul yang menghubungkan studi kasus: SOLID (single responsibility, open/closed, Liskov substitution pada sistem nyata dengan pakem kode baik: mudah dibaca, dipelihara, diperluas; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada SOLID (single responsibility, open/closed, Liskov substitution, kekeliruan khas pembaca adalah tertukar antara SOLID (single responsibility dan open/closed, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>E. Pertanyaan terbuka terkait SOLID (single responsibility, open/closed, Liskov substitution</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan SOLID (single responsibility, open/closed, Liskov substitution secara tepat dalam rangkaian studi kasus: SOLID (single responsibility, open/closed, Liskov substitution pada sistem nyata. Pada akhir subbab, pembaca sanggup membedakan SOLID (single responsibility dari open/closed dan memilih pendekatan yang tepat untuk masing-masing di dalam studi kasus: SOLID (single responsibility, open/closed, Liskov substitution pada sistem nyata.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait SOLID (single responsibility dalam studi kasus: SOLID (single responsibility, open/closed, Liskov substitution pada sistem nyata</li>
    <li>Pokok open/closed pada subbab ini</li>
    <li>Pokok liskov substitution pada subbab ini</li>
    <li>Kerangka: angka ajaib diganti konstanta bernama; kerangka kerja terkait: kode baik: mudah dibaca, dipelihara, diperluas</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah SOLID (single responsibility, open/closed, Liskov substitution, dibaca persis dalam pakem kelompok Pola Desain dan Kode Bersih: S pada SOLID: satu alasan untuk berubah. Pembaca dikenalkan pada kosakata pokoknya — SOLID (single responsibility; open/closed; liskov substitution — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di studi kasus: SOLID (single responsibility, open/closed, Liskov substitution pada sistem nyata, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: komentar hanya menjelaskan mengapa, bukan apa. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks SOLID (single responsibility, open/closed, Liskov substitution.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada SOLID (single responsibility, open/closed, Liskov substitution, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang studi kasus: SOLID (single responsibility, open/closed, Liskov substitution pada sistem nyata yang memuat SOLID (single responsibility: diketahui dan ditanyakan ditulis lebih dulu, pakem kode baik: mudah dibaca, dipelihara, diperluas diterapkan pada SOLID (single responsibility, open/closed, Liskov substitution baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada SOLID (single responsibility diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada SOLID (single responsibility, open/closed, Liskov substitution, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam studi kasus: SOLID (single responsibility, open/closed, Liskov substitution pada sistem nyata. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai SOLID (single responsibility, open/closed, Liskov substitution") dan subbab berikutnya ("Sejarah singkat pemahaman tentang SOLID (single responsibility, open/closed, Liskov substitution") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai SOLID (single responsibility, open/closed, Liskov substitution" sebagai bekal masuk; tanpa bekal itu, SOLID (single responsibility, open/closed, Liskov substitution kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang SOLID (single responsibility, open/closed, Liskov substitution", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Pemrograman dan Bahasa Pemrograman, pokok ini bertumpu pada pakem fungsi yang perlu kata dan saat dijelaskan sudah terlalu besar dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>F. Sejarah singkat pemahaman tentang SOLID (single responsibility, open/closed, Liskov substitution</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan SOLID (single responsibility, open/closed, Liskov substitution secara tepat dalam rangkaian studi kasus: SOLID (single responsibility, open/closed, Liskov substitution pada sistem nyata. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok SOLID (single responsibility tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang SOLID (single responsibility dalam studi kasus: SOLID (single responsibility, open/closed, Liskov substitution pada sistem nyata</li>
    <li>Pokok open/closed pada subbab ini</li>
    <li>Pokok liskov substitution pada subbab ini</li>
    <li>Kerangka: komentar hanya menjelaskan mengapa, bukan apa; dimensi hitung terkait: fungsi yang perlu kata dan saat dijelaskan sudah terlalu besar</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah SOLID (single responsibility, open/closed, Liskov substitution, dibaca persis dalam pakem kelompok Pola Desain dan Kode Bersih: S pada SOLID: satu alasan untuk berubah. Istilah penyusunnya — SOLID (single responsibility; open/closed; liskov substitution — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam studi kasus: SOLID (single responsibility, open/closed, Liskov substitution pada sistem nyata. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: PEP 8 adalah konvensi gaya Python. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks SOLID (single responsibility, open/closed, Liskov substitution.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada SOLID (single responsibility, open/closed, Liskov substitution, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang studi kasus: SOLID (single responsibility, open/closed, Liskov substitution pada sistem nyata yang memuat SOLID (single responsibility: diketahui dan ditanyakan ditulis lebih dulu, pakem komentar hanya menjelaskan mengapa, bukan apa diterapkan pada SOLID (single responsibility, open/closed, Liskov substitution baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada SOLID (single responsibility diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada SOLID (single responsibility, open/closed, Liskov substitution, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini studi kasus: SOLID (single responsibility, open/closed, Liskov substitution pada sistem nyata dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait SOLID (single responsibility, open/closed, Liskov substitution") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam SOLID (single responsibility, open/closed, Liskov substitution") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait SOLID (single responsibility, open/closed, Liskov substitution" sebagai bekal masuk; tanpa bekal itu, SOLID (single responsibility, open/closed, Liskov substitution kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam SOLID (single responsibility, open/closed, Liskov substitution", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Pemrograman dan Bahasa Pemrograman, pokok ini bertumpu pada pakem fungsi yang perlu kata dan saat dijelaskan sudah terlalu besar dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>G. Perbandingan dengan pendekatan lain dalam SOLID (single responsibility, open/closed, Liskov substitution</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan SOLID (single responsibility, open/closed, Liskov substitution secara tepat dalam rangkaian studi kasus: SOLID (single responsibility, open/closed, Liskov substitution pada sistem nyata. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok SOLID (single responsibility tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam SOLID (single responsibility dalam studi kasus: SOLID (single responsibility, open/closed, Liskov substitution pada sistem nyata</li>
    <li>Pokok open/closed pada subbab ini</li>
    <li>Pokok liskov substitution pada subbab ini</li>
    <li>Kerangka: PEP 8 adalah konvensi gaya Python; dimensi hitung terkait: fungsi yang perlu kata dan saat dijelaskan sudah terlalu besar</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti SOLID (single responsibility, open/closed, Liskov substitution sebagaimana dirumuskan pakem kelompok Pola Desain dan Kode Bersih: S pada SOLID: satu alasan untuk berubah. Istilah penyusunnya — SOLID (single responsibility; open/closed; liskov substitution — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam studi kasus: SOLID (single responsibility, open/closed, Liskov substitution pada sistem nyata. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur SOLID (single responsibility, open/closed, Liskov substitution diringkas oleh pakem kelompok berikut: angka ajaib diganti konstanta bernama. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi SOLID (single responsibility, open/closed, Liskov substitution pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus SOLID (single responsibility dari awal sampai akhir: rumusan soal, penerapan pakem kode baik: mudah dibaca, dipelihara, diperluas pada SOLID (single responsibility, open/closed, Liskov substitution, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data SOLID (single responsibility yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang SOLID (single responsibility, open/closed, Liskov substitution dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam studi kasus: SOLID (single responsibility, open/closed, Liskov substitution pada sistem nyata. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang SOLID (single responsibility, open/closed, Liskov substitution") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang SOLID (single responsibility, open/closed, Liskov substitution" sebagai bekal masuk; tanpa bekal itu, SOLID (single responsibility, open/closed, Liskov substitution kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal studi kasus: SOLID (single responsibility, open/closed, Liskov substitution pada sistem nyata untuk dipakai pada bab berikutnya, "Sejarah perkembangan pemahaman tentang SOLID (single responsibility, open/closed, Liskov substitution". Kedudukan subbab ini pada cabang Pemrograman dan Bahasa Pemrograman ditopang oleh pakem fungsi yang perlu kata dan saat dijelaskan sudah terlalu besar; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil SOLID (single responsibility, open/closed, Liskov substitution sebagai bahan mentahnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 21: Sejarah perkembangan pemahaman tentang SOLID (single responsibility, open/closed, Liskov substitution</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "SOLID: Single hingga Dependency Inversion" (Bidang Ilmu Komputer, cabang Pemrograman dan Bahasa Pemrograman, kelompok Pola Desain dan Kode Bersih). Isi bab bergerak melalui pengertian SOLID (single responsibility, open/closed, Liskov substitution dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar SOLID (single responsibility, open/closed, Liskov substitution; Bukti, data, dan contoh pendukung SOLID (single responsibility, open/closed, Liskov substitution; Penerapan SOLID (single responsibility, open/closed, Liskov substitution pada kasus nyata. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan sejarah perkembangan pemahaman tentang SOLID (single responsibility, open/closed, Liskov substitution sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian SOLID (single responsibility, open/closed, Liskov substitution dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan SOLID (single responsibility, open/closed, Liskov substitution secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang SOLID (single responsibility, open/closed, Liskov substitution. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok SOLID (single responsibility tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian SOLID (single responsibility dalam sejarah perkembangan pemahaman tentang SOLID (single responsibility, open/closed, Liskov substitution</li>
    <li>Pokok open/closed pada subbab ini</li>
    <li>Pokok liskov substitution pada subbab ini</li>
    <li>Kerangka: PEP 8 adalah konvensi gaya Python; dimensi hitung terkait: kode baik: mudah dibaca, dipelihara, diperluas</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti SOLID (single responsibility, open/closed, Liskov substitution sebagaimana dirumuskan pakem kelompok Pola Desain dan Kode Bersih: S pada SOLID: satu alasan untuk berubah. Pembaca dikenalkan pada kosakata pokoknya — SOLID (single responsibility; open/closed; liskov substitution — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di sejarah perkembangan pemahaman tentang SOLID (single responsibility, open/closed, Liskov substitution, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur SOLID (single responsibility, open/closed, Liskov substitution diringkas oleh pakem kelompok berikut: komentar hanya menjelaskan mengapa, bukan apa. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi SOLID (single responsibility, open/closed, Liskov substitution pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus SOLID (single responsibility dari awal sampai akhir: rumusan soal, penerapan pakem fungsi yang perlu kata dan saat dijelaskan sudah terlalu besar pada SOLID (single responsibility, open/closed, Liskov substitution, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data SOLID (single responsibility yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang SOLID (single responsibility, open/closed, Liskov substitution dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam sejarah perkembangan pemahaman tentang SOLID (single responsibility, open/closed, Liskov substitution. Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar SOLID (single responsibility, open/closed, Liskov substitution") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, SOLID (single responsibility, open/closed, Liskov substitution meletakkan bekal bagi seluruh rangkaian sejarah perkembangan pemahaman tentang SOLID (single responsibility, open/closed, Liskov substitution. Ke depan, hasilnya diteruskan ke "Besaran penentu dan hubungan dasar SOLID (single responsibility, open/closed, Liskov substitution", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Pemrograman dan Bahasa Pemrograman ditopang oleh pakem kode baik: mudah dibaca, dipelihara, diperluas; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil SOLID (single responsibility, open/closed, Liskov substitution sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar SOLID (single responsibility, open/closed, Liskov substitution</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan SOLID (single responsibility, open/closed, Liskov substitution secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang SOLID (single responsibility, open/closed, Liskov substitution. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok SOLID (single responsibility tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam sejarah perkembangan pemahaman tentang SOLID (single responsibility, open/closed, Liskov substitution</li>
    <li>Pokok hubungan dasar SOLID (single responsibility pada subbab ini</li>
    <li>Pokok open/closed pada subbab ini</li>
    <li>Kerangka: PEP 8 adalah konvensi gaya Python; kerangka kerja terkait: angka ajaib diganti konstanta bernama</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: SOLID (single responsibility, open/closed, Liskov substitution dipahami mengikuti pakem kelompok Pola Desain dan Kode Bersih — S pada SOLID: satu alasan untuk berubah. Pembaca dikenalkan pada kosakata pokoknya — SOLID (single responsibility; open/closed; liskov substitution — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di sejarah perkembangan pemahaman tentang SOLID (single responsibility, open/closed, Liskov substitution, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada SOLID (single responsibility, open/closed, Liskov substitution bertumpu pada pakem kelompok ini: komentar hanya menjelaskan mengapa, bukan apa. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal SOLID (single responsibility, open/closed, Liskov substitution dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi sejarah perkembangan pemahaman tentang SOLID (single responsibility, open/closed, Liskov substitution diambil kasus yang memuat SOLID (single responsibility, lalu SOLID (single responsibility, open/closed, Liskov substitution dikerjakan mengikuti pakem kode baik: mudah dibaca, dipelihara, diperluas sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data SOLID (single responsibility dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga SOLID (single responsibility, open/closed, Liskov substitution harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam sejarah perkembangan pemahaman tentang SOLID (single responsibility, open/closed, Liskov substitution. Ruang subbab sebelumnya ("Pengertian SOLID (single responsibility, open/closed, Liskov substitution dan kedudukannya dalam bab ini") dan subbab berikutnya ("Bukti, data, dan contoh pendukung SOLID (single responsibility, open/closed, Liskov substitution") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian SOLID (single responsibility, open/closed, Liskov substitution dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, SOLID (single responsibility, open/closed, Liskov substitution kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung SOLID (single responsibility, open/closed, Liskov substitution", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Pemrograman dan Bahasa Pemrograman, subbab ini menempati simpul yang menghubungkan sejarah perkembangan pemahaman tentang SOLID (single responsibility, open/closed, Liskov substitution dengan pakem angka ajaib diganti konstanta bernama; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada SOLID (single responsibility, open/closed, Liskov substitution, kekeliruan khas pembaca adalah tertukar antara SOLID (single responsibility dan open/closed, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>C. Bukti, data, dan contoh pendukung SOLID (single responsibility, open/closed, Liskov substitution</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan SOLID (single responsibility, open/closed, Liskov substitution secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang SOLID (single responsibility, open/closed, Liskov substitution. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil SOLID (single responsibility dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam sejarah perkembangan pemahaman tentang SOLID (single responsibility, open/closed, Liskov substitution</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung SOLID (single responsibility pada subbab ini</li>
    <li>Kerangka: komentar hanya menjelaskan mengapa, bukan apa; kerangka kerja terkait: PEP 8 adalah konvensi gaya Python</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti SOLID (single responsibility, open/closed, Liskov substitution sebagaimana dirumuskan pakem kelompok Pola Desain dan Kode Bersih: S pada SOLID: satu alasan untuk berubah. Istilah penyusunnya — SOLID (single responsibility; open/closed; liskov substitution — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam sejarah perkembangan pemahaman tentang SOLID (single responsibility, open/closed, Liskov substitution. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur SOLID (single responsibility, open/closed, Liskov substitution diringkas oleh pakem kelompok berikut: komentar hanya menjelaskan mengapa, bukan apa. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi SOLID (single responsibility, open/closed, Liskov substitution pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus SOLID (single responsibility dari awal sampai akhir: rumusan soal, penerapan pakem angka ajaib diganti konstanta bernama pada SOLID (single responsibility, open/closed, Liskov substitution, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data SOLID (single responsibility yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang SOLID (single responsibility, open/closed, Liskov substitution dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam sejarah perkembangan pemahaman tentang SOLID (single responsibility, open/closed, Liskov substitution. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar SOLID (single responsibility, open/closed, Liskov substitution") dan subbab berikutnya ("Penerapan SOLID (single responsibility, open/closed, Liskov substitution pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar SOLID (single responsibility, open/closed, Liskov substitution" sebagai bekal masuk; tanpa bekal itu, SOLID (single responsibility, open/closed, Liskov substitution kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan SOLID (single responsibility, open/closed, Liskov substitution pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Pemrograman dan Bahasa Pemrograman ditopang oleh pakem fungsi yang perlu kata dan saat dijelaskan sudah terlalu besar; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil SOLID (single responsibility, open/closed, Liskov substitution sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>D. Penerapan SOLID (single responsibility, open/closed, Liskov substitution pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan SOLID (single responsibility, open/closed, Liskov substitution secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang SOLID (single responsibility, open/closed, Liskov substitution. Pada akhir subbab, pembaca sanggup membedakan SOLID (single responsibility dari open/closed dan memilih pendekatan yang tepat untuk masing-masing di dalam sejarah perkembangan pemahaman tentang SOLID (single responsibility, open/closed, Liskov substitution.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan SOLID (single responsibility dalam sejarah perkembangan pemahaman tentang SOLID (single responsibility, open/closed, Liskov substitution</li>
    <li>Pokok open/closed pada subbab ini</li>
    <li>Pokok liskov substitution pada kasus nyata pada subbab ini</li>
    <li>Kerangka: komentar hanya menjelaskan mengapa, bukan apa; dimensi hitung terkait: fungsi yang perlu kata dan saat dijelaskan sudah terlalu besar</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah SOLID (single responsibility, open/closed, Liskov substitution, dibaca persis dalam pakem kelompok Pola Desain dan Kode Bersih: S pada SOLID: satu alasan untuk berubah. Istilah penyusunnya — SOLID (single responsibility; open/closed; liskov substitution — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam sejarah perkembangan pemahaman tentang SOLID (single responsibility, open/closed, Liskov substitution. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: kode baik: mudah dibaca, dipelihara, diperluas. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks SOLID (single responsibility, open/closed, Liskov substitution.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada SOLID (single responsibility, open/closed, Liskov substitution, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang sejarah perkembangan pemahaman tentang SOLID (single responsibility, open/closed, Liskov substitution yang memuat SOLID (single responsibility: diketahui dan ditanyakan ditulis lebih dulu, pakem fungsi yang perlu kata dan saat dijelaskan sudah terlalu besar diterapkan pada SOLID (single responsibility, open/closed, Liskov substitution baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada SOLID (single responsibility diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada SOLID (single responsibility, open/closed, Liskov substitution, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam sejarah perkembangan pemahaman tentang SOLID (single responsibility, open/closed, Liskov substitution. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung SOLID (single responsibility, open/closed, Liskov substitution") dan subbab berikutnya ("Batas keabsahan dan kegagalan model SOLID (single responsibility, open/closed, Liskov substitution") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung SOLID (single responsibility, open/closed, Liskov substitution" sebagai bekal masuk; tanpa bekal itu, SOLID (single responsibility, open/closed, Liskov substitution kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model SOLID (single responsibility, open/closed, Liskov substitution", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Pemrograman dan Bahasa Pemrograman, pokok ini bertumpu pada pakem komentar hanya menjelaskan mengapa, bukan apa dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada SOLID (single responsibility, open/closed, Liskov substitution ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (kode baik: mudah dibaca, dipelihara, diperluas); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>E. Batas keabsahan dan kegagalan model SOLID (single responsibility, open/closed, Liskov substitution</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan SOLID (single responsibility, open/closed, Liskov substitution secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang SOLID (single responsibility, open/closed, Liskov substitution. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok SOLID (single responsibility tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam sejarah perkembangan pemahaman tentang SOLID (single responsibility, open/closed, Liskov substitution</li>
    <li>Pokok kegagalan model SOLID (single responsibility pada subbab ini</li>
    <li>Pokok open/closed pada subbab ini</li>
    <li>Kerangka: angka ajaib diganti konstanta bernama; kerangka kerja terkait: PEP 8 adalah konvensi gaya Python</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah SOLID (single responsibility, open/closed, Liskov substitution, dibaca persis dalam pakem kelompok Pola Desain dan Kode Bersih: S pada SOLID: satu alasan untuk berubah. Unsur istilah yang menyusunnya (SOLID (single responsibility; open/closed; liskov substitution) diurai lebih dulu, sebab kekeliruan pada sejarah perkembangan pemahaman tentang SOLID (single responsibility, open/closed, Liskov substitution umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: komentar hanya menjelaskan mengapa, bukan apa. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks SOLID (single responsibility, open/closed, Liskov substitution.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada SOLID (single responsibility, open/closed, Liskov substitution, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang sejarah perkembangan pemahaman tentang SOLID (single responsibility, open/closed, Liskov substitution yang memuat SOLID (single responsibility: diketahui dan ditanyakan ditulis lebih dulu, pakem kode baik: mudah dibaca, dipelihara, diperluas diterapkan pada SOLID (single responsibility, open/closed, Liskov substitution baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada SOLID (single responsibility diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada SOLID (single responsibility, open/closed, Liskov substitution, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini sejarah perkembangan pemahaman tentang SOLID (single responsibility, open/closed, Liskov substitution dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Penerapan SOLID (single responsibility, open/closed, Liskov substitution pada kasus nyata") dan subbab berikutnya ("Salah tafsir yang lazim mengenai SOLID (single responsibility, open/closed, Liskov substitution") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan SOLID (single responsibility, open/closed, Liskov substitution pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, SOLID (single responsibility, open/closed, Liskov substitution kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai SOLID (single responsibility, open/closed, Liskov substitution", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Pemrograman dan Bahasa Pemrograman, pokok ini bertumpu pada pakem angka ajaib diganti konstanta bernama dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>F. Salah tafsir yang lazim mengenai SOLID (single responsibility, open/closed, Liskov substitution</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan SOLID (single responsibility, open/closed, Liskov substitution secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang SOLID (single responsibility, open/closed, Liskov substitution. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai SOLID (single responsibility — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai SOLID (single responsibility dalam sejarah perkembangan pemahaman tentang SOLID (single responsibility, open/closed, Liskov substitution</li>
    <li>Pokok open/closed pada subbab ini</li>
    <li>Pokok liskov substitution pada subbab ini</li>
    <li>Kerangka: angka ajaib diganti konstanta bernama; dimensi hitung terkait: PEP 8 adalah konvensi gaya Python</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti SOLID (single responsibility, open/closed, Liskov substitution sebagaimana dirumuskan pakem kelompok Pola Desain dan Kode Bersih: S pada SOLID: satu alasan untuk berubah. Pembaca dikenalkan pada kosakata pokoknya — SOLID (single responsibility; open/closed; liskov substitution — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di sejarah perkembangan pemahaman tentang SOLID (single responsibility, open/closed, Liskov substitution, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur SOLID (single responsibility, open/closed, Liskov substitution diringkas oleh pakem kelompok berikut: komentar hanya menjelaskan mengapa, bukan apa. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi SOLID (single responsibility, open/closed, Liskov substitution pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus SOLID (single responsibility dari awal sampai akhir: rumusan soal, penerapan pakem fungsi yang perlu kata dan saat dijelaskan sudah terlalu besar pada SOLID (single responsibility, open/closed, Liskov substitution, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data SOLID (single responsibility yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang SOLID (single responsibility, open/closed, Liskov substitution dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam sejarah perkembangan pemahaman tentang SOLID (single responsibility, open/closed, Liskov substitution. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model SOLID (single responsibility, open/closed, Liskov substitution") dan subbab berikutnya ("Sejarah singkat pemahaman tentang SOLID (single responsibility, open/closed, Liskov substitution") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model SOLID (single responsibility, open/closed, Liskov substitution" sebagai bekal masuk; tanpa bekal itu, SOLID (single responsibility, open/closed, Liskov substitution kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang SOLID (single responsibility, open/closed, Liskov substitution", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Pemrograman dan Bahasa Pemrograman ditopang oleh pakem kode baik: mudah dibaca, dipelihara, diperluas; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil SOLID (single responsibility, open/closed, Liskov substitution sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada SOLID (single responsibility, open/closed, Liskov substitution rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam sejarah perkembangan pemahaman tentang SOLID (single responsibility, open/closed, Liskov substitution. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem komentar hanya menjelaskan mengapa, bukan apa, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>G. Sejarah singkat pemahaman tentang SOLID (single responsibility, open/closed, Liskov substitution</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan SOLID (single responsibility, open/closed, Liskov substitution secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang SOLID (single responsibility, open/closed, Liskov substitution. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok SOLID (single responsibility tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang SOLID (single responsibility dalam sejarah perkembangan pemahaman tentang SOLID (single responsibility, open/closed, Liskov substitution</li>
    <li>Pokok open/closed pada subbab ini</li>
    <li>Pokok liskov substitution pada subbab ini</li>
    <li>Kerangka: PEP 8 adalah konvensi gaya Python; dimensi hitung terkait: S pada SOLID: satu alasan untuk berubah</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah SOLID (single responsibility, open/closed, Liskov substitution, dibaca persis dalam pakem kelompok Pola Desain dan Kode Bersih: S pada SOLID: satu alasan untuk berubah. Istilah penyusunnya — SOLID (single responsibility; open/closed; liskov substitution — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam sejarah perkembangan pemahaman tentang SOLID (single responsibility, open/closed, Liskov substitution. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: PEP 8 adalah konvensi gaya Python. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks SOLID (single responsibility, open/closed, Liskov substitution.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada SOLID (single responsibility, open/closed, Liskov substitution, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang sejarah perkembangan pemahaman tentang SOLID (single responsibility, open/closed, Liskov substitution yang memuat SOLID (single responsibility: diketahui dan ditanyakan ditulis lebih dulu, pakem kode baik: mudah dibaca, dipelihara, diperluas diterapkan pada SOLID (single responsibility, open/closed, Liskov substitution baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada SOLID (single responsibility diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada SOLID (single responsibility, open/closed, Liskov substitution, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini sejarah perkembangan pemahaman tentang SOLID (single responsibility, open/closed, Liskov substitution dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai SOLID (single responsibility, open/closed, Liskov substitution") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai SOLID (single responsibility, open/closed, Liskov substitution" sebagai bekal masuk; tanpa bekal itu, SOLID (single responsibility, open/closed, Liskov substitution kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal sejarah perkembangan pemahaman tentang SOLID (single responsibility, open/closed, Liskov substitution untuk dipakai pada bab berikutnya, "Sintesis dan pertanyaan terbuka: SOLID: Single hingga Dependency Inversion". Pada peta cabang Pemrograman dan Bahasa Pemrograman, pokok ini bertumpu pada pakem angka ajaib diganti konstanta bernama dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 22: Sintesis dan pertanyaan terbuka: SOLID: Single hingga Dependency Inversion</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "SOLID: Single hingga Dependency Inversion" (Bidang Ilmu Komputer, cabang Pemrograman dan Bahasa Pemrograman, kelompok Pola Desain dan Kode Bersih). Isi bab bergerak melalui bukti, data, dan contoh pendukung sintesis dan pertanyaan terbuka buku ini; Penerapan sintesis dan pertanyaan terbuka buku ini pada kasus nyata; Salah tafsir yang lazim mengenai sintesis dan pertanyaan terbuka buku ini; Perbandingan dengan pendekatan lain dalam sintesis dan pertanyaan terbuka buku ini. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan sintesis dan pertanyaan terbuka: SOLID: Single hingga Dependency Inversion sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Bukti, data, dan contoh pendukung sintesis dan pertanyaan terbuka buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: SOLID: Single hingga Dependency Inversion. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai sintesis — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam sintesis dan pertanyaan terbuka: SOLID: Single hingga Dependency Inversion</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung sintesis pada subbab ini</li>
    <li>Kerangka: komentar hanya menjelaskan mengapa, bukan apa; kerangka kerja terkait: kode baik: mudah dibaca, dipelihara, diperluas</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah sintesis dan pertanyaan terbuka buku ini, dibaca persis dalam pakem kelompok Pola Desain dan Kode Bersih: S pada SOLID: satu alasan untuk berubah. Istilah penyusunnya — sintesis; pertanyaan terbuka buku ini — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam sintesis dan pertanyaan terbuka: SOLID: Single hingga Dependency Inversion. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: kode baik: mudah dibaca, dipelihara, diperluas. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks sintesis dan pertanyaan terbuka buku ini.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada sintesis dan pertanyaan terbuka buku ini, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang sintesis dan pertanyaan terbuka: SOLID: Single hingga Dependency Inversion yang memuat sintesis: diketahui dan ditanyakan ditulis lebih dulu, pakem fungsi yang perlu kata dan saat dijelaskan sudah terlalu besar diterapkan pada sintesis dan pertanyaan terbuka buku ini baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada sintesis diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada sintesis dan pertanyaan terbuka buku ini, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam sintesis dan pertanyaan terbuka: SOLID: Single hingga Dependency Inversion. Ruang subbab berikutnya ("Penerapan sintesis dan pertanyaan terbuka buku ini pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, sintesis dan pertanyaan terbuka buku ini meletakkan bekal bagi seluruh rangkaian sintesis dan pertanyaan terbuka: SOLID: Single hingga Dependency Inversion. Ke depan, hasilnya diteruskan ke "Penerapan sintesis dan pertanyaan terbuka buku ini pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Pemrograman dan Bahasa Pemrograman, pokok ini bertumpu pada pakem komentar hanya menjelaskan mengapa, bukan apa dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>B. Penerapan sintesis dan pertanyaan terbuka buku ini pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: SOLID: Single hingga Dependency Inversion. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai sintesis — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan sintesis dalam sintesis dan pertanyaan terbuka: SOLID: Single hingga Dependency Inversion</li>
    <li>Pokok pertanyaan terbuka buku ini pada kasus nyata pada subbab ini</li>
    <li>Kerangka: S pada SOLID: satu alasan untuk berubah; dimensi hitung terkait: fungsi yang perlu kata dan saat dijelaskan sudah terlalu besar</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: sintesis dan pertanyaan terbuka buku ini dipahami mengikuti pakem kelompok Pola Desain dan Kode Bersih — S pada SOLID: satu alasan untuk berubah. Unsur istilah yang menyusunnya (sintesis; pertanyaan terbuka buku ini) diurai lebih dulu, sebab kekeliruan pada sintesis dan pertanyaan terbuka: SOLID: Single hingga Dependency Inversion umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada sintesis dan pertanyaan terbuka buku ini bertumpu pada pakem kelompok ini: kode baik: mudah dibaca, dipelihara, diperluas. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal sintesis dan pertanyaan terbuka buku ini dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi sintesis dan pertanyaan terbuka: SOLID: Single hingga Dependency Inversion diambil kasus yang memuat sintesis, lalu sintesis dan pertanyaan terbuka buku ini dikerjakan mengikuti pakem angka ajaib diganti konstanta bernama sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data sintesis dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga sintesis dan pertanyaan terbuka buku ini harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam sintesis dan pertanyaan terbuka: SOLID: Single hingga Dependency Inversion. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung sintesis dan pertanyaan terbuka buku ini") dan subbab berikutnya ("Salah tafsir yang lazim mengenai sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung sintesis dan pertanyaan terbuka buku ini" sebagai bekal masuk; tanpa bekal itu, sintesis dan pertanyaan terbuka buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai sintesis dan pertanyaan terbuka buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Pemrograman dan Bahasa Pemrograman, subbab ini menempati simpul yang menghubungkan sintesis dan pertanyaan terbuka: SOLID: Single hingga Dependency Inversion dengan pakem fungsi yang perlu kata dan saat dijelaskan sudah terlalu besar; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada sintesis dan pertanyaan terbuka buku ini, kekeliruan khas pembaca adalah tertukar antara sintesis dan pertanyaan terbuka buku ini, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>C. Salah tafsir yang lazim mengenai sintesis dan pertanyaan terbuka buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: SOLID: Single hingga Dependency Inversion. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai sintesis — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai sintesis dalam sintesis dan pertanyaan terbuka: SOLID: Single hingga Dependency Inversion</li>
    <li>Pokok pertanyaan terbuka buku ini pada subbab ini</li>
    <li>Kerangka: kode baik: mudah dibaca, dipelihara, diperluas; dimensi hitung terkait: angka ajaib diganti konstanta bernama</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: sintesis dan pertanyaan terbuka buku ini dipahami mengikuti pakem kelompok Pola Desain dan Kode Bersih — S pada SOLID: satu alasan untuk berubah. Istilah penyusunnya — sintesis; pertanyaan terbuka buku ini — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam sintesis dan pertanyaan terbuka: SOLID: Single hingga Dependency Inversion. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada sintesis dan pertanyaan terbuka buku ini bertumpu pada pakem kelompok ini: angka ajaib diganti konstanta bernama. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal sintesis dan pertanyaan terbuka buku ini dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi sintesis dan pertanyaan terbuka: SOLID: Single hingga Dependency Inversion diambil kasus yang memuat sintesis, lalu sintesis dan pertanyaan terbuka buku ini dikerjakan mengikuti pakem PEP 8 adalah konvensi gaya Python sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data sintesis dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga sintesis dan pertanyaan terbuka buku ini harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam sintesis dan pertanyaan terbuka: SOLID: Single hingga Dependency Inversion. Ruang subbab sebelumnya ("Penerapan sintesis dan pertanyaan terbuka buku ini pada kasus nyata") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan sintesis dan pertanyaan terbuka buku ini pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, sintesis dan pertanyaan terbuka buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam sintesis dan pertanyaan terbuka buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Pemrograman dan Bahasa Pemrograman, subbab ini menempati simpul yang menghubungkan sintesis dan pertanyaan terbuka: SOLID: Single hingga Dependency Inversion dengan pakem kode baik: mudah dibaca, dipelihara, diperluas; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada sintesis dan pertanyaan terbuka buku ini, kekeliruan khas pembaca adalah tertukar antara sintesis dan pertanyaan terbuka buku ini, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>D. Perbandingan dengan pendekatan lain dalam sintesis dan pertanyaan terbuka buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: SOLID: Single hingga Dependency Inversion. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai sintesis — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam sintesis dalam sintesis dan pertanyaan terbuka: SOLID: Single hingga Dependency Inversion</li>
    <li>Pokok pertanyaan terbuka buku ini pada subbab ini</li>
    <li>Kerangka: komentar hanya menjelaskan mengapa, bukan apa; dimensi hitung terkait: S pada SOLID: satu alasan untuk berubah</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah sintesis dan pertanyaan terbuka buku ini, dibaca persis dalam pakem kelompok Pola Desain dan Kode Bersih: S pada SOLID: satu alasan untuk berubah. Unsur istilah yang menyusunnya (sintesis; pertanyaan terbuka buku ini) diurai lebih dulu, sebab kekeliruan pada sintesis dan pertanyaan terbuka: SOLID: Single hingga Dependency Inversion umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: fungsi yang perlu kata dan saat dijelaskan sudah terlalu besar. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks sintesis dan pertanyaan terbuka buku ini.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada sintesis dan pertanyaan terbuka buku ini, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang sintesis dan pertanyaan terbuka: SOLID: Single hingga Dependency Inversion yang memuat sintesis: diketahui dan ditanyakan ditulis lebih dulu, pakem angka ajaib diganti konstanta bernama diterapkan pada sintesis dan pertanyaan terbuka buku ini baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada sintesis diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada sintesis dan pertanyaan terbuka buku ini, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini sintesis dan pertanyaan terbuka: SOLID: Single hingga Dependency Inversion dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai sintesis dan pertanyaan terbuka buku ini") dan subbab berikutnya ("Sintesis sementara mengenai sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai sintesis dan pertanyaan terbuka buku ini" sebagai bekal masuk; tanpa bekal itu, sintesis dan pertanyaan terbuka buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai sintesis dan pertanyaan terbuka buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Pemrograman dan Bahasa Pemrograman, pokok ini bertumpu pada pakem PEP 8 adalah konvensi gaya Python dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>E. Sintesis sementara mengenai sintesis dan pertanyaan terbuka buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: SOLID: Single hingga Dependency Inversion. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai sintesis — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai sintesis dalam sintesis dan pertanyaan terbuka: SOLID: Single hingga Dependency Inversion</li>
    <li>Pokok pertanyaan terbuka buku ini pada subbab ini</li>
    <li>Kerangka: kode baik: mudah dibaca, dipelihara, diperluas; dimensi hitung terkait: PEP 8 adalah konvensi gaya Python</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: sintesis dan pertanyaan terbuka buku ini dipahami mengikuti pakem kelompok Pola Desain dan Kode Bersih — S pada SOLID: satu alasan untuk berubah. Istilah penyusunnya — sintesis; pertanyaan terbuka buku ini — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam sintesis dan pertanyaan terbuka: SOLID: Single hingga Dependency Inversion. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada sintesis dan pertanyaan terbuka buku ini bertumpu pada pakem kelompok ini: angka ajaib diganti konstanta bernama. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal sintesis dan pertanyaan terbuka buku ini dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi sintesis dan pertanyaan terbuka: SOLID: Single hingga Dependency Inversion diambil kasus yang memuat sintesis, lalu sintesis dan pertanyaan terbuka buku ini dikerjakan mengikuti pakem PEP 8 adalah konvensi gaya Python sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data sintesis dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga sintesis dan pertanyaan terbuka buku ini harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam sintesis dan pertanyaan terbuka: SOLID: Single hingga Dependency Inversion. Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Perbandingan dengan pendekatan lain dalam sintesis dan pertanyaan terbuka buku ini" sebagai bekal masuk; tanpa bekal itu, sintesis dan pertanyaan terbuka buku ini kehilangan titik berangkatnya. Sebagai subbab penutup, pokok ini menjadi bekal akhir buku dan jembatan ke buku lain dalam kelompok Pola Desain dan Kode Bersih. Dalam susunan cabang Pemrograman dan Bahasa Pemrograman, subbab ini menempati simpul yang menghubungkan sintesis dan pertanyaan terbuka: SOLID: Single hingga Dependency Inversion dengan pakem komentar hanya menjelaskan mengapa, bukan apa; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>
