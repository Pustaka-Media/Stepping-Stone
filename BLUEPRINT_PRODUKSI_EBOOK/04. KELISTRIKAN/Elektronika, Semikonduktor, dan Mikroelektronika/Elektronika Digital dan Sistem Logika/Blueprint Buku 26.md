<h1>Gerbang Logika Dasar: NAND sebagai Gerbang Universal</h1>

<h2>Daftar Bab Buku 26</h2>

<p><strong>Batas Cakupan:</strong> Tabel kebenaran; symbol logic; universal gate (NAND/NOR); XOR untuk parity; implementasi CMOS dan TTL. TIDAK membahas CMOS design detail (dibahas di rumpun Desain IC Digital, VLSI, dan FPGA (Elektronika, Semikonduktor, dan Mikroelektronika))</p>

<details>
<summary><h2>Bab 1: Peta dan kedudukan bahasan: gerbang Logika Dasar: NAND sebagai Gerbang Universal</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Gerbang Logika Dasar: NAND sebagai Gerbang Universal" (Bidang Kelistrikan, cabang Elektronika, Semikonduktor, dan Mikroelektronika, kelompok Elektronika Digital dan Sistem Logika). Isi bab bergerak melalui pengertian peta dan kedudukan bahasan buku ini dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar peta dan kedudukan bahasan buku ini; Penerapan peta dan kedudukan bahasan buku ini pada kasus nyata; Salah tafsir yang lazim mengenai peta dan kedudukan bahasan buku ini. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan peta dan kedudukan bahasan: gerbang Logika Dasar: NAND sebagai Gerbang Universal sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian peta dan kedudukan bahasan buku ini dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: gerbang Logika Dasar: NAND sebagai Gerbang Universal. Pada akhir subbab, pembaca sanggup membedakan peta dari kedudukan bahasan buku ini dan memilih pendekatan yang tepat untuk masing-masing di dalam peta dan kedudukan bahasan: gerbang Logika Dasar: NAND sebagai Gerbang Universal.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian peta dalam peta dan kedudukan bahasan: gerbang Logika Dasar: NAND sebagai Gerbang Universal</li>
    <li>Pokok kedudukan bahasan buku ini pada subbab ini</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: encoder dan decoder saling berkebalikan fungsi; kerangka kerja terkait: multiplexer memilih satu dari banyak masukan</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: peta dan kedudukan bahasan buku ini dipahami mengikuti pakem kelompok Elektronika Digital dan Sistem Logika — NAND dan NOR adalah gerbang universal. Unsur istilah yang menyusunnya (peta; kedudukan bahasan buku ini) diurai lebih dulu, sebab kekeliruan pada peta dan kedudukan bahasan: gerbang Logika Dasar: NAND sebagai Gerbang Universal umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada peta dan kedudukan bahasan buku ini bertumpu pada pakem kelompok ini: peta Karnaugh menyederhanakan ekspresi Boolean. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal peta dan kedudukan bahasan buku ini dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi peta dan kedudukan bahasan: gerbang Logika Dasar: NAND sebagai Gerbang Universal diambil kasus yang memuat peta, lalu peta dan kedudukan bahasan buku ini dikerjakan mengikuti pakem flip-flop menyimpan satu bit; register dan counter dibangun darinya sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data peta dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga peta dan kedudukan bahasan buku ini harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam peta dan kedudukan bahasan: gerbang Logika Dasar: NAND sebagai Gerbang Universal. Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, peta dan kedudukan bahasan buku ini meletakkan bekal bagi seluruh rangkaian peta dan kedudukan bahasan: gerbang Logika Dasar: NAND sebagai Gerbang Universal. Ke depan, hasilnya diteruskan ke "Besaran penentu dan hubungan dasar peta dan kedudukan bahasan buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Elektronika, Semikonduktor, dan Mikroelektronika, subbab ini menempati simpul yang menghubungkan peta dan kedudukan bahasan: gerbang Logika Dasar: NAND sebagai Gerbang Universal dengan pakem encoder dan decoder saling berkebalikan fungsi; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar peta dan kedudukan bahasan buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: gerbang Logika Dasar: NAND sebagai Gerbang Universal. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok peta tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam peta dan kedudukan bahasan: gerbang Logika Dasar: NAND sebagai Gerbang Universal</li>
    <li>Pokok hubungan dasar peta pada subbab ini</li>
    <li>Pokok kedudukan bahasan buku ini pada subbab ini</li>
    <li>Kerangka: peta Karnaugh menyederhanakan ekspresi Boolean; dimensi hitung terkait: encoder dan decoder saling berkebalikan fungsi</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah peta dan kedudukan bahasan buku ini, dibaca persis dalam pakem kelompok Elektronika Digital dan Sistem Logika: NAND dan NOR adalah gerbang universal. Istilah penyusunnya — peta; kedudukan bahasan buku ini — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam peta dan kedudukan bahasan: gerbang Logika Dasar: NAND sebagai Gerbang Universal. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: peta Karnaugh menyederhanakan ekspresi Boolean. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks peta dan kedudukan bahasan buku ini.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada peta dan kedudukan bahasan buku ini, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang peta dan kedudukan bahasan: gerbang Logika Dasar: NAND sebagai Gerbang Universal yang memuat peta: diketahui dan ditanyakan ditulis lebih dulu, pakem flip-flop menyimpan satu bit; register dan counter dibangun darinya diterapkan pada peta dan kedudukan bahasan buku ini baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada peta diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada peta dan kedudukan bahasan buku ini, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini peta dan kedudukan bahasan: gerbang Logika Dasar: NAND sebagai Gerbang Universal dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pengertian peta dan kedudukan bahasan buku ini dan kedudukannya dalam bab ini") dan subbab berikutnya ("Penerapan peta dan kedudukan bahasan buku ini pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian peta dan kedudukan bahasan buku ini dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, peta dan kedudukan bahasan buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan peta dan kedudukan bahasan buku ini pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Elektronika, Semikonduktor, dan Mikroelektronika, pokok ini bertumpu pada pakem multiplexer memilih satu dari banyak masukan dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada peta dan kedudukan bahasan buku ini ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (peta Karnaugh menyederhanakan ekspresi Boolean); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>C. Penerapan peta dan kedudukan bahasan buku ini pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: gerbang Logika Dasar: NAND sebagai Gerbang Universal. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok peta tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan peta dalam peta dan kedudukan bahasan: gerbang Logika Dasar: NAND sebagai Gerbang Universal</li>
    <li>Pokok kedudukan bahasan buku ini pada kasus nyata pada subbab ini</li>
    <li>Kerangka: encoder dan decoder saling berkebalikan fungsi; dimensi hitung terkait: NAND dan NOR adalah gerbang universal</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti peta dan kedudukan bahasan buku ini sebagaimana dirumuskan pakem kelompok Elektronika Digital dan Sistem Logika: NAND dan NOR adalah gerbang universal. Unsur istilah yang menyusunnya (peta; kedudukan bahasan buku ini) diurai lebih dulu, sebab kekeliruan pada peta dan kedudukan bahasan: gerbang Logika Dasar: NAND sebagai Gerbang Universal umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur peta dan kedudukan bahasan buku ini diringkas oleh pakem kelompok berikut: peta Karnaugh menyederhanakan ekspresi Boolean. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi peta dan kedudukan bahasan buku ini pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus peta dari awal sampai akhir: rumusan soal, penerapan pakem hukum De Morgan menukar AND-OR lewat inversi pada peta dan kedudukan bahasan buku ini, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data peta yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang peta dan kedudukan bahasan buku ini dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam peta dan kedudukan bahasan: gerbang Logika Dasar: NAND sebagai Gerbang Universal. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar peta dan kedudukan bahasan buku ini") dan subbab berikutnya ("Salah tafsir yang lazim mengenai peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar peta dan kedudukan bahasan buku ini" sebagai bekal masuk; tanpa bekal itu, peta dan kedudukan bahasan buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai peta dan kedudukan bahasan buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Elektronika, Semikonduktor, dan Mikroelektronika ditopang oleh pakem flip-flop menyimpan satu bit; register dan counter dibangun darinya; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil peta dan kedudukan bahasan buku ini sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada peta dan kedudukan bahasan buku ini rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam peta dan kedudukan bahasan: gerbang Logika Dasar: NAND sebagai Gerbang Universal. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem peta Karnaugh menyederhanakan ekspresi Boolean, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>D. Salah tafsir yang lazim mengenai peta dan kedudukan bahasan buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: gerbang Logika Dasar: NAND sebagai Gerbang Universal. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil peta dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai peta dalam peta dan kedudukan bahasan: gerbang Logika Dasar: NAND sebagai Gerbang Universal</li>
    <li>Pokok kedudukan bahasan buku ini pada subbab ini</li>
    <li>Kerangka: hukum De Morgan menukar AND-OR lewat inversi; kerangka kerja terkait: flip-flop menyimpan satu bit; register dan counter dibangun darinya</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: peta dan kedudukan bahasan buku ini dipahami mengikuti pakem kelompok Elektronika Digital dan Sistem Logika — NAND dan NOR adalah gerbang universal. Istilah penyusunnya — peta; kedudukan bahasan buku ini — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam peta dan kedudukan bahasan: gerbang Logika Dasar: NAND sebagai Gerbang Universal. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada peta dan kedudukan bahasan buku ini bertumpu pada pakem kelompok ini: peta Karnaugh menyederhanakan ekspresi Boolean. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal peta dan kedudukan bahasan buku ini dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi peta dan kedudukan bahasan: gerbang Logika Dasar: NAND sebagai Gerbang Universal diambil kasus yang memuat peta, lalu peta dan kedudukan bahasan buku ini dikerjakan mengikuti pakem multiplexer memilih satu dari banyak masukan sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data peta dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga peta dan kedudukan bahasan buku ini harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam peta dan kedudukan bahasan: gerbang Logika Dasar: NAND sebagai Gerbang Universal. Ruang subbab sebelumnya ("Penerapan peta dan kedudukan bahasan buku ini pada kasus nyata") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan peta dan kedudukan bahasan buku ini pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, peta dan kedudukan bahasan buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan peta dan kedudukan bahasan buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Elektronika, Semikonduktor, dan Mikroelektronika, subbab ini menempati simpul yang menghubungkan peta dan kedudukan bahasan: gerbang Logika Dasar: NAND sebagai Gerbang Universal dengan pakem encoder dan decoder saling berkebalikan fungsi; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada peta dan kedudukan bahasan buku ini, kekeliruan khas pembaca adalah tertukar antara peta dan kedudukan bahasan buku ini, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>E. Teknik pengukuran yang terkait dengan peta dan kedudukan bahasan buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: gerbang Logika Dasar: NAND sebagai Gerbang Universal. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai peta — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan peta dalam peta dan kedudukan bahasan: gerbang Logika Dasar: NAND sebagai Gerbang Universal</li>
    <li>Pokok kedudukan bahasan buku ini pada subbab ini</li>
    <li>Kerangka: multiplexer memilih satu dari banyak masukan; kerangka kerja terkait: encoder dan decoder saling berkebalikan fungsi</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah peta dan kedudukan bahasan buku ini, dibaca persis dalam pakem kelompok Elektronika Digital dan Sistem Logika: NAND dan NOR adalah gerbang universal. Unsur istilah yang menyusunnya (peta; kedudukan bahasan buku ini) diurai lebih dulu, sebab kekeliruan pada peta dan kedudukan bahasan: gerbang Logika Dasar: NAND sebagai Gerbang Universal umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: peta Karnaugh menyederhanakan ekspresi Boolean. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks peta dan kedudukan bahasan buku ini.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada peta dan kedudukan bahasan buku ini, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang peta dan kedudukan bahasan: gerbang Logika Dasar: NAND sebagai Gerbang Universal yang memuat peta: diketahui dan ditanyakan ditulis lebih dulu, pakem encoder dan decoder saling berkebalikan fungsi diterapkan pada peta dan kedudukan bahasan buku ini baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada peta diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada peta dan kedudukan bahasan buku ini, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini peta dan kedudukan bahasan: gerbang Logika Dasar: NAND sebagai Gerbang Universal dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai peta dan kedudukan bahasan buku ini") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai peta dan kedudukan bahasan buku ini" sebagai bekal masuk; tanpa bekal itu, peta dan kedudukan bahasan buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam peta dan kedudukan bahasan buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Elektronika, Semikonduktor, dan Mikroelektronika, pokok ini bertumpu pada pakem tabel kebenaran mendahului penyederhanaan rangkaian dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada peta dan kedudukan bahasan buku ini ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (peta Karnaugh menyederhanakan ekspresi Boolean); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>F. Perbandingan dengan pendekatan lain dalam peta dan kedudukan bahasan buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: gerbang Logika Dasar: NAND sebagai Gerbang Universal. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil peta dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam peta dalam peta dan kedudukan bahasan: gerbang Logika Dasar: NAND sebagai Gerbang Universal</li>
    <li>Pokok kedudukan bahasan buku ini pada subbab ini</li>
    <li>Kerangka: encoder dan decoder saling berkebalikan fungsi; dimensi hitung terkait: multiplexer memilih satu dari banyak masukan</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti peta dan kedudukan bahasan buku ini sebagaimana dirumuskan pakem kelompok Elektronika Digital dan Sistem Logika: NAND dan NOR adalah gerbang universal. Unsur istilah yang menyusunnya (peta; kedudukan bahasan buku ini) diurai lebih dulu, sebab kekeliruan pada peta dan kedudukan bahasan: gerbang Logika Dasar: NAND sebagai Gerbang Universal umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur peta dan kedudukan bahasan buku ini diringkas oleh pakem kelompok berikut: peta Karnaugh menyederhanakan ekspresi Boolean. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi peta dan kedudukan bahasan buku ini pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus peta dari awal sampai akhir: rumusan soal, penerapan pakem encoder dan decoder saling berkebalikan fungsi pada peta dan kedudukan bahasan buku ini, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data peta yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang peta dan kedudukan bahasan buku ini dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam peta dan kedudukan bahasan: gerbang Logika Dasar: NAND sebagai Gerbang Universal. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan peta dan kedudukan bahasan buku ini") dan subbab berikutnya ("Sintesis sementara mengenai peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan peta dan kedudukan bahasan buku ini" sebagai bekal masuk; tanpa bekal itu, peta dan kedudukan bahasan buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai peta dan kedudukan bahasan buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Elektronika, Semikonduktor, dan Mikroelektronika ditopang oleh pakem hukum De Morgan menukar AND-OR lewat inversi; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil peta dan kedudukan bahasan buku ini sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>G. Sintesis sementara mengenai peta dan kedudukan bahasan buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: gerbang Logika Dasar: NAND sebagai Gerbang Universal. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok peta tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai peta dalam peta dan kedudukan bahasan: gerbang Logika Dasar: NAND sebagai Gerbang Universal</li>
    <li>Pokok kedudukan bahasan buku ini pada subbab ini</li>
    <li>Kerangka: tabel kebenaran mendahului penyederhanaan rangkaian; kerangka kerja terkait: hukum De Morgan menukar AND-OR lewat inversi</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah peta dan kedudukan bahasan buku ini, dibaca persis dalam pakem kelompok Elektronika Digital dan Sistem Logika: NAND dan NOR adalah gerbang universal. Pembaca dikenalkan pada kosakata pokoknya — peta; kedudukan bahasan buku ini — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di peta dan kedudukan bahasan: gerbang Logika Dasar: NAND sebagai Gerbang Universal, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: peta Karnaugh menyederhanakan ekspresi Boolean. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks peta dan kedudukan bahasan buku ini.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada peta dan kedudukan bahasan buku ini, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang peta dan kedudukan bahasan: gerbang Logika Dasar: NAND sebagai Gerbang Universal yang memuat peta: diketahui dan ditanyakan ditulis lebih dulu, pakem tabel kebenaran mendahului penyederhanaan rangkaian diterapkan pada peta dan kedudukan bahasan buku ini baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada peta diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada peta dan kedudukan bahasan buku ini, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam peta dan kedudukan bahasan: gerbang Logika Dasar: NAND sebagai Gerbang Universal. Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Perbandingan dengan pendekatan lain dalam peta dan kedudukan bahasan buku ini" sebagai bekal masuk; tanpa bekal itu, peta dan kedudukan bahasan buku ini kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal peta dan kedudukan bahasan: gerbang Logika Dasar: NAND sebagai Gerbang Universal untuk dipakai pada bab berikutnya, "Parameter penentu dan sensitivitasnya pada universal gate (NAND/NOR)". Pada peta cabang Elektronika, Semikonduktor, dan Mikroelektronika, pokok ini bertumpu pada pakem encoder dan decoder saling berkebalikan fungsi dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 2: Parameter penentu dan sensitivitasnya pada universal gate (NAND/NOR)</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Gerbang Logika Dasar: NAND sebagai Gerbang Universal" (Bidang Kelistrikan, cabang Elektronika, Semikonduktor, dan Mikroelektronika, kelompok Elektronika Digital dan Sistem Logika). Isi bab bergerak melalui besaran penentu dan hubungan dasar universal gate (NAND/NOR); Mekanisme universal gate (NAND/NOR) langkah demi langkah; Bukti, data, dan contoh pendukung universal gate (NAND/NOR); Penerapan universal gate (NAND/NOR) pada kasus nyata. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan parameter penentu dan sensitivitasnya pada universal gate (NAND/NOR) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar universal gate (NAND/NOR)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan universal gate (NAND/NOR) secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada universal gate (NAND/NOR). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai universal gate (NAND/NOR) — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam parameter penentu dan sensitivitasnya pada universal gate (NAND/NOR)</li>
    <li>Pokok hubungan dasar universal gate (NAND/NOR) pada subbab ini</li>
    <li>Kerangka: peta Karnaugh menyederhanakan ekspresi Boolean; dimensi hitung terkait: multiplexer memilih satu dari banyak masukan</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah universal gate (NAND/NOR), dibaca persis dalam pakem kelompok Elektronika Digital dan Sistem Logika: NAND dan NOR adalah gerbang universal. Unsur istilah yang menyusunnya (universal gate (NAND/NOR)) diurai lebih dulu, sebab kekeliruan pada parameter penentu dan sensitivitasnya pada universal gate (NAND/NOR) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: tabel kebenaran mendahului penyederhanaan rangkaian. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks universal gate (NAND/NOR).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada universal gate (NAND/NOR), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang parameter penentu dan sensitivitasnya pada universal gate (NAND/NOR) yang memuat universal gate (NAND/NOR): diketahui dan ditanyakan ditulis lebih dulu, pakem flip-flop menyimpan satu bit; register dan counter dibangun darinya diterapkan pada universal gate (NAND/NOR) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada universal gate (NAND/NOR) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada universal gate (NAND/NOR), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam parameter penentu dan sensitivitasnya pada universal gate (NAND/NOR). Ruang subbab berikutnya ("Mekanisme universal gate (NAND/NOR) langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, universal gate (NAND/NOR) meletakkan bekal bagi seluruh rangkaian parameter penentu dan sensitivitasnya pada universal gate (NAND/NOR). Ke depan, hasilnya diteruskan ke "Mekanisme universal gate (NAND/NOR) langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Elektronika, Semikonduktor, dan Mikroelektronika, pokok ini bertumpu pada pakem multiplexer memilih satu dari banyak masukan dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada universal gate (NAND/NOR) ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (tabel kebenaran mendahului penyederhanaan rangkaian); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>B. Mekanisme universal gate (NAND/NOR) langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan universal gate (NAND/NOR) secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada universal gate (NAND/NOR). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai universal gate (NAND/NOR) — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme universal gate (NAND/NOR) langkah demi langkah dalam parameter penentu dan sensitivitasnya pada universal gate (NAND/NOR)</li>
    <li>Kerangka: hukum De Morgan menukar AND-OR lewat inversi; kerangka kerja terkait: NAND dan NOR adalah gerbang universal</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: universal gate (NAND/NOR) dipahami mengikuti pakem kelompok Elektronika Digital dan Sistem Logika — NAND dan NOR adalah gerbang universal. Istilah penyusunnya — universal gate (NAND/NOR) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam parameter penentu dan sensitivitasnya pada universal gate (NAND/NOR). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada universal gate (NAND/NOR) bertumpu pada pakem kelompok ini: tabel kebenaran mendahului penyederhanaan rangkaian. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal universal gate (NAND/NOR) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi parameter penentu dan sensitivitasnya pada universal gate (NAND/NOR) diambil kasus yang memuat universal gate (NAND/NOR), lalu universal gate (NAND/NOR) dikerjakan mengikuti pakem hukum De Morgan menukar AND-OR lewat inversi sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data universal gate (NAND/NOR) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga universal gate (NAND/NOR) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam parameter penentu dan sensitivitasnya pada universal gate (NAND/NOR). Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar universal gate (NAND/NOR)") dan subbab berikutnya ("Bukti, data, dan contoh pendukung universal gate (NAND/NOR)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar universal gate (NAND/NOR)" sebagai bekal masuk; tanpa bekal itu, universal gate (NAND/NOR) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung universal gate (NAND/NOR)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Elektronika, Semikonduktor, dan Mikroelektronika, subbab ini menempati simpul yang menghubungkan parameter penentu dan sensitivitasnya pada universal gate (NAND/NOR) dengan pakem encoder dan decoder saling berkebalikan fungsi; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada universal gate (NAND/NOR), kekeliruan khas pembaca adalah tertukar antara universal gate (NAND/NOR) dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>C. Bukti, data, dan contoh pendukung universal gate (NAND/NOR)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan universal gate (NAND/NOR) secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada universal gate (NAND/NOR). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil universal gate (NAND/NOR) dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam parameter penentu dan sensitivitasnya pada universal gate (NAND/NOR)</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung universal gate (NAND/NOR) pada subbab ini</li>
    <li>Kerangka: peta Karnaugh menyederhanakan ekspresi Boolean; kerangka kerja terkait: NAND dan NOR adalah gerbang universal</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti universal gate (NAND/NOR) sebagaimana dirumuskan pakem kelompok Elektronika Digital dan Sistem Logika: NAND dan NOR adalah gerbang universal. Unsur istilah yang menyusunnya (universal gate (NAND/NOR)) diurai lebih dulu, sebab kekeliruan pada parameter penentu dan sensitivitasnya pada universal gate (NAND/NOR) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur universal gate (NAND/NOR) diringkas oleh pakem kelompok berikut: flip-flop menyimpan satu bit; register dan counter dibangun darinya. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi universal gate (NAND/NOR) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus universal gate (NAND/NOR) dari awal sampai akhir: rumusan soal, penerapan pakem tabel kebenaran mendahului penyederhanaan rangkaian pada universal gate (NAND/NOR), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data universal gate (NAND/NOR) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang universal gate (NAND/NOR) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam parameter penentu dan sensitivitasnya pada universal gate (NAND/NOR). Ruang subbab sebelumnya ("Mekanisme universal gate (NAND/NOR) langkah demi langkah") dan subbab berikutnya ("Penerapan universal gate (NAND/NOR) pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme universal gate (NAND/NOR) langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, universal gate (NAND/NOR) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan universal gate (NAND/NOR) pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Elektronika, Semikonduktor, dan Mikroelektronika ditopang oleh pakem multiplexer memilih satu dari banyak masukan; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil universal gate (NAND/NOR) sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>D. Penerapan universal gate (NAND/NOR) pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan universal gate (NAND/NOR) secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada universal gate (NAND/NOR). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil universal gate (NAND/NOR) dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan universal gate (NAND/NOR) pada kasus nyata dalam parameter penentu dan sensitivitasnya pada universal gate (NAND/NOR)</li>
    <li>Kerangka: peta Karnaugh menyederhanakan ekspresi Boolean; dimensi hitung terkait: flip-flop menyimpan satu bit; register dan counter dibangun darinya</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti universal gate (NAND/NOR) sebagaimana dirumuskan pakem kelompok Elektronika Digital dan Sistem Logika: NAND dan NOR adalah gerbang universal. Istilah penyusunnya — universal gate (NAND/NOR) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam parameter penentu dan sensitivitasnya pada universal gate (NAND/NOR). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur universal gate (NAND/NOR) diringkas oleh pakem kelompok berikut: encoder dan decoder saling berkebalikan fungsi. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi universal gate (NAND/NOR) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus universal gate (NAND/NOR) dari awal sampai akhir: rumusan soal, penerapan pakem peta Karnaugh menyederhanakan ekspresi Boolean pada universal gate (NAND/NOR), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data universal gate (NAND/NOR) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang universal gate (NAND/NOR) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini parameter penentu dan sensitivitasnya pada universal gate (NAND/NOR) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung universal gate (NAND/NOR)") dan subbab berikutnya ("Pertanyaan terbuka terkait universal gate (NAND/NOR)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung universal gate (NAND/NOR)" sebagai bekal masuk; tanpa bekal itu, universal gate (NAND/NOR) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait universal gate (NAND/NOR)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Elektronika, Semikonduktor, dan Mikroelektronika ditopang oleh pakem tabel kebenaran mendahului penyederhanaan rangkaian; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil universal gate (NAND/NOR) sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada universal gate (NAND/NOR) rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam parameter penentu dan sensitivitasnya pada universal gate (NAND/NOR). Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem encoder dan decoder saling berkebalikan fungsi, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>E. Pertanyaan terbuka terkait universal gate (NAND/NOR)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan universal gate (NAND/NOR) secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada universal gate (NAND/NOR). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok universal gate (NAND/NOR) tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait universal gate (NAND/NOR) dalam parameter penentu dan sensitivitasnya pada universal gate (NAND/NOR)</li>
    <li>Kerangka: encoder dan decoder saling berkebalikan fungsi; dimensi hitung terkait: hukum De Morgan menukar AND-OR lewat inversi</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: universal gate (NAND/NOR) dipahami mengikuti pakem kelompok Elektronika Digital dan Sistem Logika — NAND dan NOR adalah gerbang universal. Pembaca dikenalkan pada kosakata pokoknya — universal gate (NAND/NOR) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di parameter penentu dan sensitivitasnya pada universal gate (NAND/NOR), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada universal gate (NAND/NOR) bertumpu pada pakem kelompok ini: peta Karnaugh menyederhanakan ekspresi Boolean. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal universal gate (NAND/NOR) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi parameter penentu dan sensitivitasnya pada universal gate (NAND/NOR) diambil kasus yang memuat universal gate (NAND/NOR), lalu universal gate (NAND/NOR) dikerjakan mengikuti pakem encoder dan decoder saling berkebalikan fungsi sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data universal gate (NAND/NOR) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga universal gate (NAND/NOR) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam parameter penentu dan sensitivitasnya pada universal gate (NAND/NOR). Ruang subbab sebelumnya ("Penerapan universal gate (NAND/NOR) pada kasus nyata") dan subbab berikutnya ("Sejarah singkat pemahaman tentang universal gate (NAND/NOR)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan universal gate (NAND/NOR) pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, universal gate (NAND/NOR) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang universal gate (NAND/NOR)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Elektronika, Semikonduktor, dan Mikroelektronika, subbab ini menempati simpul yang menghubungkan parameter penentu dan sensitivitasnya pada universal gate (NAND/NOR) dengan pakem flip-flop menyimpan satu bit; register dan counter dibangun darinya; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>F. Sejarah singkat pemahaman tentang universal gate (NAND/NOR)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan universal gate (NAND/NOR) secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada universal gate (NAND/NOR). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil universal gate (NAND/NOR) dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang universal gate (NAND/NOR) dalam parameter penentu dan sensitivitasnya pada universal gate (NAND/NOR)</li>
    <li>Kerangka: tabel kebenaran mendahului penyederhanaan rangkaian; dimensi hitung terkait: peta Karnaugh menyederhanakan ekspresi Boolean</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti universal gate (NAND/NOR) sebagaimana dirumuskan pakem kelompok Elektronika Digital dan Sistem Logika: NAND dan NOR adalah gerbang universal. Pembaca dikenalkan pada kosakata pokoknya — universal gate (NAND/NOR) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di parameter penentu dan sensitivitasnya pada universal gate (NAND/NOR), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur universal gate (NAND/NOR) diringkas oleh pakem kelompok berikut: peta Karnaugh menyederhanakan ekspresi Boolean. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi universal gate (NAND/NOR) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus universal gate (NAND/NOR) dari awal sampai akhir: rumusan soal, penerapan pakem multiplexer memilih satu dari banyak masukan pada universal gate (NAND/NOR), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data universal gate (NAND/NOR) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang universal gate (NAND/NOR) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam parameter penentu dan sensitivitasnya pada universal gate (NAND/NOR). Ruang subbab sebelumnya ("Pertanyaan terbuka terkait universal gate (NAND/NOR)") dan subbab berikutnya ("Sintesis sementara mengenai universal gate (NAND/NOR)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait universal gate (NAND/NOR)" sebagai bekal masuk; tanpa bekal itu, universal gate (NAND/NOR) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai universal gate (NAND/NOR)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Elektronika, Semikonduktor, dan Mikroelektronika ditopang oleh pakem hukum De Morgan menukar AND-OR lewat inversi; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil universal gate (NAND/NOR) sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>G. Sintesis sementara mengenai universal gate (NAND/NOR)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan universal gate (NAND/NOR) secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada universal gate (NAND/NOR). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok universal gate (NAND/NOR) tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai universal gate (NAND/NOR) dalam parameter penentu dan sensitivitasnya pada universal gate (NAND/NOR)</li>
    <li>Kerangka: peta Karnaugh menyederhanakan ekspresi Boolean; dimensi hitung terkait: multiplexer memilih satu dari banyak masukan</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: universal gate (NAND/NOR) dipahami mengikuti pakem kelompok Elektronika Digital dan Sistem Logika — NAND dan NOR adalah gerbang universal. Unsur istilah yang menyusunnya (universal gate (NAND/NOR)) diurai lebih dulu, sebab kekeliruan pada parameter penentu dan sensitivitasnya pada universal gate (NAND/NOR) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada universal gate (NAND/NOR) bertumpu pada pakem kelompok ini: flip-flop menyimpan satu bit; register dan counter dibangun darinya. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal universal gate (NAND/NOR) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi parameter penentu dan sensitivitasnya pada universal gate (NAND/NOR) diambil kasus yang memuat universal gate (NAND/NOR), lalu universal gate (NAND/NOR) dikerjakan mengikuti pakem encoder dan decoder saling berkebalikan fungsi sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data universal gate (NAND/NOR) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga universal gate (NAND/NOR) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam parameter penentu dan sensitivitasnya pada universal gate (NAND/NOR). Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang universal gate (NAND/NOR)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang universal gate (NAND/NOR)" sebagai bekal masuk; tanpa bekal itu, universal gate (NAND/NOR) kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal parameter penentu dan sensitivitasnya pada universal gate (NAND/NOR) untuk dipakai pada bab berikutnya, "Salah tafsir yang lazim tentang symbol logic". Dalam susunan cabang Elektronika, Semikonduktor, dan Mikroelektronika, subbab ini menempati simpul yang menghubungkan parameter penentu dan sensitivitasnya pada universal gate (NAND/NOR) dengan pakem hukum De Morgan menukar AND-OR lewat inversi; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 3: Salah tafsir yang lazim tentang symbol logic</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Gerbang Logika Dasar: NAND sebagai Gerbang Universal" (Bidang Kelistrikan, cabang Elektronika, Semikonduktor, dan Mikroelektronika, kelompok Elektronika Digital dan Sistem Logika). Isi bab bergerak melalui mekanisme symbol logic langkah demi langkah; Pertanyaan terbuka terkait symbol logic; Sejarah singkat pemahaman tentang symbol logic; Perbandingan dengan pendekatan lain dalam symbol logic. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan salah tafsir yang lazim tentang symbol logic sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Mekanisme symbol logic langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan symbol logic secara tepat dalam rangkaian salah tafsir yang lazim tentang symbol logic. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai symbol logic — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme symbol logic langkah demi langkah dalam salah tafsir yang lazim tentang symbol logic</li>
    <li>Kerangka: encoder dan decoder saling berkebalikan fungsi; kerangka kerja terkait: flip-flop menyimpan satu bit; register dan counter dibangun darinya</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: symbol logic dipahami mengikuti pakem kelompok Elektronika Digital dan Sistem Logika — encoder dan decoder saling berkebalikan fungsi. Pembaca dikenalkan pada kosakata pokoknya — symbol logic — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di salah tafsir yang lazim tentang symbol logic, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada symbol logic bertumpu pada pakem kelompok ini: tabel kebenaran mendahului penyederhanaan rangkaian. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal symbol logic dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi salah tafsir yang lazim tentang symbol logic diambil kasus yang memuat symbol logic, lalu symbol logic dikerjakan mengikuti pakem multiplexer memilih satu dari banyak masukan sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data symbol logic dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga symbol logic harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam salah tafsir yang lazim tentang symbol logic. Ruang subbab berikutnya ("Pertanyaan terbuka terkait symbol logic") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, symbol logic meletakkan bekal bagi seluruh rangkaian salah tafsir yang lazim tentang symbol logic. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait symbol logic", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Elektronika, Semikonduktor, dan Mikroelektronika, subbab ini menempati simpul yang menghubungkan salah tafsir yang lazim tentang symbol logic dengan pakem NAND dan NOR adalah gerbang universal; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada symbol logic, kekeliruan khas pembaca adalah tertukar antara symbol logic dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>B. Pertanyaan terbuka terkait symbol logic</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan symbol logic secara tepat dalam rangkaian salah tafsir yang lazim tentang symbol logic. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil symbol logic dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait symbol logic dalam salah tafsir yang lazim tentang symbol logic</li>
    <li>Kerangka: encoder dan decoder saling berkebalikan fungsi; kerangka kerja terkait: hukum De Morgan menukar AND-OR lewat inversi</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti symbol logic sebagaimana dirumuskan pakem kelompok Elektronika Digital dan Sistem Logika: hukum De Morgan menukar AND-OR lewat inversi. Istilah penyusunnya — symbol logic — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam salah tafsir yang lazim tentang symbol logic. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur symbol logic diringkas oleh pakem kelompok berikut: NAND dan NOR adalah gerbang universal. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi symbol logic pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus symbol logic dari awal sampai akhir: rumusan soal, penerapan pakem multiplexer memilih satu dari banyak masukan pada symbol logic, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data symbol logic yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang symbol logic dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam salah tafsir yang lazim tentang symbol logic. Ruang subbab sebelumnya ("Mekanisme symbol logic langkah demi langkah") dan subbab berikutnya ("Sejarah singkat pemahaman tentang symbol logic") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme symbol logic langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, symbol logic kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang symbol logic", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Elektronika, Semikonduktor, dan Mikroelektronika ditopang oleh pakem encoder dan decoder saling berkebalikan fungsi; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil symbol logic sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>C. Sejarah singkat pemahaman tentang symbol logic</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan symbol logic secara tepat dalam rangkaian salah tafsir yang lazim tentang symbol logic. Pada akhir subbab, pembaca sanggup membedakan symbol logic dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam salah tafsir yang lazim tentang symbol logic.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang symbol logic dalam salah tafsir yang lazim tentang symbol logic</li>
    <li>Kerangka: tabel kebenaran mendahului penyederhanaan rangkaian; kerangka kerja terkait: multiplexer memilih satu dari banyak masukan</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah symbol logic, dibaca persis dalam pakem kelompok Elektronika Digital dan Sistem Logika: tabel kebenaran mendahului penyederhanaan rangkaian. Istilah penyusunnya — symbol logic — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam salah tafsir yang lazim tentang symbol logic. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: flip-flop menyimpan satu bit; register dan counter dibangun darinya. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks symbol logic.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada symbol logic, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang salah tafsir yang lazim tentang symbol logic yang memuat symbol logic: diketahui dan ditanyakan ditulis lebih dulu, pakem hukum De Morgan menukar AND-OR lewat inversi diterapkan pada symbol logic baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada symbol logic diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada symbol logic, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam salah tafsir yang lazim tentang symbol logic. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait symbol logic") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam symbol logic") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait symbol logic" sebagai bekal masuk; tanpa bekal itu, symbol logic kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam symbol logic", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Elektronika, Semikonduktor, dan Mikroelektronika, pokok ini bertumpu pada pakem peta Karnaugh menyederhanakan ekspresi Boolean dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>D. Perbandingan dengan pendekatan lain dalam symbol logic</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan symbol logic secara tepat dalam rangkaian salah tafsir yang lazim tentang symbol logic. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai symbol logic — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam symbol logic dalam salah tafsir yang lazim tentang symbol logic</li>
    <li>Kerangka: peta Karnaugh menyederhanakan ekspresi Boolean; kerangka kerja terkait: NAND dan NOR adalah gerbang universal</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah symbol logic, dibaca persis dalam pakem kelompok Elektronika Digital dan Sistem Logika: multiplexer memilih satu dari banyak masukan. Unsur istilah yang menyusunnya (symbol logic) diurai lebih dulu, sebab kekeliruan pada salah tafsir yang lazim tentang symbol logic umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: NAND dan NOR adalah gerbang universal. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks symbol logic.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada symbol logic, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang salah tafsir yang lazim tentang symbol logic yang memuat symbol logic: diketahui dan ditanyakan ditulis lebih dulu, pakem tabel kebenaran mendahului penyederhanaan rangkaian diterapkan pada symbol logic baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada symbol logic diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada symbol logic, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam salah tafsir yang lazim tentang symbol logic. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang symbol logic") dan subbab berikutnya ("Sintesis sementara mengenai symbol logic") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang symbol logic" sebagai bekal masuk; tanpa bekal itu, symbol logic kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai symbol logic", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Elektronika, Semikonduktor, dan Mikroelektronika, pokok ini bertumpu pada pakem encoder dan decoder saling berkebalikan fungsi dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>E. Sintesis sementara mengenai symbol logic</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan symbol logic secara tepat dalam rangkaian salah tafsir yang lazim tentang symbol logic. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil symbol logic dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai symbol logic dalam salah tafsir yang lazim tentang symbol logic</li>
    <li>Kerangka: hukum De Morgan menukar AND-OR lewat inversi; dimensi hitung terkait: flip-flop menyimpan satu bit; register dan counter dibangun darinya</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti symbol logic sebagaimana dirumuskan pakem kelompok Elektronika Digital dan Sistem Logika: multiplexer memilih satu dari banyak masukan. Istilah penyusunnya — symbol logic — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam salah tafsir yang lazim tentang symbol logic. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur symbol logic diringkas oleh pakem kelompok berikut: NAND dan NOR adalah gerbang universal. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi symbol logic pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus symbol logic dari awal sampai akhir: rumusan soal, penerapan pakem peta Karnaugh menyederhanakan ekspresi Boolean pada symbol logic, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data symbol logic yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang symbol logic dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini salah tafsir yang lazim tentang symbol logic dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam symbol logic") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Perbandingan dengan pendekatan lain dalam symbol logic" sebagai bekal masuk; tanpa bekal itu, symbol logic kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal salah tafsir yang lazim tentang symbol logic untuk dipakai pada bab berikutnya, "Pertanyaan terbuka seputar symbol logic". Kedudukan subbab ini pada cabang Elektronika, Semikonduktor, dan Mikroelektronika ditopang oleh pakem tabel kebenaran mendahului penyederhanaan rangkaian; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil symbol logic sebagai bahan mentahnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 4: Pertanyaan terbuka seputar symbol logic</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Gerbang Logika Dasar: NAND sebagai Gerbang Universal" (Bidang Kelistrikan, cabang Elektronika, Semikonduktor, dan Mikroelektronika, kelompok Elektronika Digital dan Sistem Logika). Isi bab bergerak melalui mekanisme symbol logic langkah demi langkah; Bukti, data, dan contoh pendukung symbol logic; Batas keabsahan dan kegagalan model symbol logic; Salah tafsir yang lazim mengenai symbol logic. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan pertanyaan terbuka seputar symbol logic sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Mekanisme symbol logic langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan symbol logic secara tepat dalam rangkaian pertanyaan terbuka seputar symbol logic. Pada akhir subbab, pembaca sanggup membedakan symbol logic dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam pertanyaan terbuka seputar symbol logic.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme symbol logic langkah demi langkah dalam pertanyaan terbuka seputar symbol logic</li>
    <li>Kerangka: multiplexer memilih satu dari banyak masukan; kerangka kerja terkait: peta Karnaugh menyederhanakan ekspresi Boolean</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: symbol logic dipahami mengikuti pakem kelompok Elektronika Digital dan Sistem Logika — tabel kebenaran mendahului penyederhanaan rangkaian. Istilah penyusunnya — symbol logic — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam pertanyaan terbuka seputar symbol logic. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada symbol logic bertumpu pada pakem kelompok ini: multiplexer memilih satu dari banyak masukan. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal symbol logic dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi pertanyaan terbuka seputar symbol logic diambil kasus yang memuat symbol logic, lalu symbol logic dikerjakan mengikuti pakem hukum De Morgan menukar AND-OR lewat inversi sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data symbol logic dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga symbol logic harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pertanyaan terbuka seputar symbol logic. Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung symbol logic") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, symbol logic meletakkan bekal bagi seluruh rangkaian pertanyaan terbuka seputar symbol logic. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung symbol logic", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Elektronika, Semikonduktor, dan Mikroelektronika, subbab ini menempati simpul yang menghubungkan pertanyaan terbuka seputar symbol logic dengan pakem NAND dan NOR adalah gerbang universal; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada symbol logic, kekeliruan khas pembaca adalah tertukar antara symbol logic dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung symbol logic</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan symbol logic secara tepat dalam rangkaian pertanyaan terbuka seputar symbol logic. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil symbol logic dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam pertanyaan terbuka seputar symbol logic</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung symbol logic pada subbab ini</li>
    <li>Kerangka: tabel kebenaran mendahului penyederhanaan rangkaian; dimensi hitung terkait: NAND dan NOR adalah gerbang universal</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti symbol logic sebagaimana dirumuskan pakem kelompok Elektronika Digital dan Sistem Logika: hukum De Morgan menukar AND-OR lewat inversi. Pembaca dikenalkan pada kosakata pokoknya — symbol logic — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di pertanyaan terbuka seputar symbol logic, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur symbol logic diringkas oleh pakem kelompok berikut: encoder dan decoder saling berkebalikan fungsi. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi symbol logic pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus symbol logic dari awal sampai akhir: rumusan soal, penerapan pakem tabel kebenaran mendahului penyederhanaan rangkaian pada symbol logic, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data symbol logic yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang symbol logic dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini pertanyaan terbuka seputar symbol logic dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Mekanisme symbol logic langkah demi langkah") dan subbab berikutnya ("Batas keabsahan dan kegagalan model symbol logic") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme symbol logic langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, symbol logic kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model symbol logic", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Elektronika, Semikonduktor, dan Mikroelektronika ditopang oleh pakem flip-flop menyimpan satu bit; register dan counter dibangun darinya; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil symbol logic sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>C. Batas keabsahan dan kegagalan model symbol logic</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan symbol logic secara tepat dalam rangkaian pertanyaan terbuka seputar symbol logic. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil symbol logic dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam pertanyaan terbuka seputar symbol logic</li>
    <li>Pokok kegagalan model symbol logic pada subbab ini</li>
    <li>Kerangka: NAND dan NOR adalah gerbang universal; kerangka kerja terkait: encoder dan decoder saling berkebalikan fungsi</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah symbol logic, dibaca persis dalam pakem kelompok Elektronika Digital dan Sistem Logika: peta Karnaugh menyederhanakan ekspresi Boolean. Istilah penyusunnya — symbol logic — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam pertanyaan terbuka seputar symbol logic. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: hukum De Morgan menukar AND-OR lewat inversi. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks symbol logic.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada symbol logic, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang pertanyaan terbuka seputar symbol logic yang memuat symbol logic: diketahui dan ditanyakan ditulis lebih dulu, pakem NAND dan NOR adalah gerbang universal diterapkan pada symbol logic baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada symbol logic diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada symbol logic, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini pertanyaan terbuka seputar symbol logic dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung symbol logic") dan subbab berikutnya ("Salah tafsir yang lazim mengenai symbol logic") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung symbol logic" sebagai bekal masuk; tanpa bekal itu, symbol logic kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai symbol logic", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Elektronika, Semikonduktor, dan Mikroelektronika, pokok ini bertumpu pada pakem tabel kebenaran mendahului penyederhanaan rangkaian dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>D. Salah tafsir yang lazim mengenai symbol logic</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan symbol logic secara tepat dalam rangkaian pertanyaan terbuka seputar symbol logic. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok symbol logic tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai symbol logic dalam pertanyaan terbuka seputar symbol logic</li>
    <li>Kerangka: peta Karnaugh menyederhanakan ekspresi Boolean; dimensi hitung terkait: hukum De Morgan menukar AND-OR lewat inversi</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah symbol logic, dibaca persis dalam pakem kelompok Elektronika Digital dan Sistem Logika: tabel kebenaran mendahului penyederhanaan rangkaian. Unsur istilah yang menyusunnya (symbol logic) diurai lebih dulu, sebab kekeliruan pada pertanyaan terbuka seputar symbol logic umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: encoder dan decoder saling berkebalikan fungsi. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks symbol logic.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada symbol logic, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang pertanyaan terbuka seputar symbol logic yang memuat symbol logic: diketahui dan ditanyakan ditulis lebih dulu, pakem NAND dan NOR adalah gerbang universal diterapkan pada symbol logic baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada symbol logic diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada symbol logic, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pertanyaan terbuka seputar symbol logic. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model symbol logic") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam symbol logic") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model symbol logic" sebagai bekal masuk; tanpa bekal itu, symbol logic kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam symbol logic", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Elektronika, Semikonduktor, dan Mikroelektronika, pokok ini bertumpu pada pakem multiplexer memilih satu dari banyak masukan dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada symbol logic ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (encoder dan decoder saling berkebalikan fungsi); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>E. Perbandingan dengan pendekatan lain dalam symbol logic</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan symbol logic secara tepat dalam rangkaian pertanyaan terbuka seputar symbol logic. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai symbol logic — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam symbol logic dalam pertanyaan terbuka seputar symbol logic</li>
    <li>Kerangka: peta Karnaugh menyederhanakan ekspresi Boolean; kerangka kerja terkait: multiplexer memilih satu dari banyak masukan</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah symbol logic, dibaca persis dalam pakem kelompok Elektronika Digital dan Sistem Logika: peta Karnaugh menyederhanakan ekspresi Boolean. Istilah penyusunnya — symbol logic — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam pertanyaan terbuka seputar symbol logic. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: multiplexer memilih satu dari banyak masukan. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks symbol logic.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada symbol logic, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang pertanyaan terbuka seputar symbol logic yang memuat symbol logic: diketahui dan ditanyakan ditulis lebih dulu, pakem encoder dan decoder saling berkebalikan fungsi diterapkan pada symbol logic baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada symbol logic diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada symbol logic, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pertanyaan terbuka seputar symbol logic. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai symbol logic") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai symbol logic" sebagai bekal masuk; tanpa bekal itu, symbol logic kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal pertanyaan terbuka seputar symbol logic untuk dipakai pada bab berikutnya, "Teknik analisis terkait symbol logic". Pada peta cabang Elektronika, Semikonduktor, dan Mikroelektronika, pokok ini bertumpu pada pakem NAND dan NOR adalah gerbang universal dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 5: Teknik analisis terkait symbol logic</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Gerbang Logika Dasar: NAND sebagai Gerbang Universal" (Bidang Kelistrikan, cabang Elektronika, Semikonduktor, dan Mikroelektronika, kelompok Elektronika Digital dan Sistem Logika). Isi bab bergerak melalui pengertian symbol logic dan kedudukannya dalam bab ini; Mekanisme symbol logic langkah demi langkah; Penerapan symbol logic pada kasus nyata; Salah tafsir yang lazim mengenai symbol logic. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan teknik analisis terkait symbol logic sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian symbol logic dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan symbol logic secara tepat dalam rangkaian teknik analisis terkait symbol logic. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai symbol logic — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian symbol logic dalam teknik analisis terkait symbol logic</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: tabel kebenaran mendahului penyederhanaan rangkaian; kerangka kerja terkait: encoder dan decoder saling berkebalikan fungsi</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti symbol logic sebagaimana dirumuskan pakem kelompok Elektronika Digital dan Sistem Logika: encoder dan decoder saling berkebalikan fungsi. Pembaca dikenalkan pada kosakata pokoknya — symbol logic — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di teknik analisis terkait symbol logic, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur symbol logic diringkas oleh pakem kelompok berikut: NAND dan NOR adalah gerbang universal. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi symbol logic pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus symbol logic dari awal sampai akhir: rumusan soal, penerapan pakem flip-flop menyimpan satu bit; register dan counter dibangun darinya pada symbol logic, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data symbol logic yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang symbol logic dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam teknik analisis terkait symbol logic. Ruang subbab berikutnya ("Mekanisme symbol logic langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, symbol logic meletakkan bekal bagi seluruh rangkaian teknik analisis terkait symbol logic. Ke depan, hasilnya diteruskan ke "Mekanisme symbol logic langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Elektronika, Semikonduktor, dan Mikroelektronika ditopang oleh pakem tabel kebenaran mendahului penyederhanaan rangkaian; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil symbol logic sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>B. Mekanisme symbol logic langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan symbol logic secara tepat dalam rangkaian teknik analisis terkait symbol logic. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil symbol logic dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme symbol logic langkah demi langkah dalam teknik analisis terkait symbol logic</li>
    <li>Kerangka: multiplexer memilih satu dari banyak masukan; dimensi hitung terkait: peta Karnaugh menyederhanakan ekspresi Boolean</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah symbol logic, dibaca persis dalam pakem kelompok Elektronika Digital dan Sistem Logika: hukum De Morgan menukar AND-OR lewat inversi. Pembaca dikenalkan pada kosakata pokoknya — symbol logic — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di teknik analisis terkait symbol logic, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: NAND dan NOR adalah gerbang universal. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks symbol logic.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada symbol logic, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang teknik analisis terkait symbol logic yang memuat symbol logic: diketahui dan ditanyakan ditulis lebih dulu, pakem tabel kebenaran mendahului penyederhanaan rangkaian diterapkan pada symbol logic baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada symbol logic diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada symbol logic, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam teknik analisis terkait symbol logic. Ruang subbab sebelumnya ("Pengertian symbol logic dan kedudukannya dalam bab ini") dan subbab berikutnya ("Penerapan symbol logic pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian symbol logic dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, symbol logic kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan symbol logic pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Elektronika, Semikonduktor, dan Mikroelektronika, pokok ini bertumpu pada pakem peta Karnaugh menyederhanakan ekspresi Boolean dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada symbol logic ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (NAND dan NOR adalah gerbang universal); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>C. Penerapan symbol logic pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan symbol logic secara tepat dalam rangkaian teknik analisis terkait symbol logic. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai symbol logic — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan symbol logic pada kasus nyata dalam teknik analisis terkait symbol logic</li>
    <li>Kerangka: NAND dan NOR adalah gerbang universal; kerangka kerja terkait: flip-flop menyimpan satu bit; register dan counter dibangun darinya</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah symbol logic, dibaca persis dalam pakem kelompok Elektronika Digital dan Sistem Logika: multiplexer memilih satu dari banyak masukan. Unsur istilah yang menyusunnya (symbol logic) diurai lebih dulu, sebab kekeliruan pada teknik analisis terkait symbol logic umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: peta Karnaugh menyederhanakan ekspresi Boolean. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks symbol logic.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada symbol logic, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang teknik analisis terkait symbol logic yang memuat symbol logic: diketahui dan ditanyakan ditulis lebih dulu, pakem encoder dan decoder saling berkebalikan fungsi diterapkan pada symbol logic baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada symbol logic diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada symbol logic, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam teknik analisis terkait symbol logic. Ruang subbab sebelumnya ("Mekanisme symbol logic langkah demi langkah") dan subbab berikutnya ("Salah tafsir yang lazim mengenai symbol logic") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme symbol logic langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, symbol logic kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai symbol logic", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Elektronika, Semikonduktor, dan Mikroelektronika, pokok ini bertumpu pada pakem hukum De Morgan menukar AND-OR lewat inversi dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada symbol logic ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (peta Karnaugh menyederhanakan ekspresi Boolean); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>D. Salah tafsir yang lazim mengenai symbol logic</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan symbol logic secara tepat dalam rangkaian teknik analisis terkait symbol logic. Pada akhir subbab, pembaca sanggup membedakan symbol logic dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam teknik analisis terkait symbol logic.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai symbol logic dalam teknik analisis terkait symbol logic</li>
    <li>Kerangka: multiplexer memilih satu dari banyak masukan; dimensi hitung terkait: hukum De Morgan menukar AND-OR lewat inversi</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah symbol logic, dibaca persis dalam pakem kelompok Elektronika Digital dan Sistem Logika: flip-flop menyimpan satu bit; register dan counter dibangun darinya. Istilah penyusunnya — symbol logic — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam teknik analisis terkait symbol logic. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: peta Karnaugh menyederhanakan ekspresi Boolean. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks symbol logic.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada symbol logic, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang teknik analisis terkait symbol logic yang memuat symbol logic: diketahui dan ditanyakan ditulis lebih dulu, pakem encoder dan decoder saling berkebalikan fungsi diterapkan pada symbol logic baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada symbol logic diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada symbol logic, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini teknik analisis terkait symbol logic dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Penerapan symbol logic pada kasus nyata") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam symbol logic") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan symbol logic pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, symbol logic kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam symbol logic", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Elektronika, Semikonduktor, dan Mikroelektronika, pokok ini bertumpu pada pakem multiplexer memilih satu dari banyak masukan dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada symbol logic ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (peta Karnaugh menyederhanakan ekspresi Boolean); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>E. Perbandingan dengan pendekatan lain dalam symbol logic</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan symbol logic secara tepat dalam rangkaian teknik analisis terkait symbol logic. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai symbol logic — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam symbol logic dalam teknik analisis terkait symbol logic</li>
    <li>Kerangka: peta Karnaugh menyederhanakan ekspresi Boolean; kerangka kerja terkait: NAND dan NOR adalah gerbang universal</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: symbol logic dipahami mengikuti pakem kelompok Elektronika Digital dan Sistem Logika — peta Karnaugh menyederhanakan ekspresi Boolean. Unsur istilah yang menyusunnya (symbol logic) diurai lebih dulu, sebab kekeliruan pada teknik analisis terkait symbol logic umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada symbol logic bertumpu pada pakem kelompok ini: hukum De Morgan menukar AND-OR lewat inversi. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal symbol logic dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi teknik analisis terkait symbol logic diambil kasus yang memuat symbol logic, lalu symbol logic dikerjakan mengikuti pakem flip-flop menyimpan satu bit; register dan counter dibangun darinya sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data symbol logic dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga symbol logic harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam teknik analisis terkait symbol logic. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai symbol logic") dan subbab berikutnya ("Sintesis sementara mengenai symbol logic") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai symbol logic" sebagai bekal masuk; tanpa bekal itu, symbol logic kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai symbol logic", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Elektronika, Semikonduktor, dan Mikroelektronika, subbab ini menempati simpul yang menghubungkan teknik analisis terkait symbol logic dengan pakem multiplexer memilih satu dari banyak masukan; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>F. Sintesis sementara mengenai symbol logic</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan symbol logic secara tepat dalam rangkaian teknik analisis terkait symbol logic. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil symbol logic dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai symbol logic dalam teknik analisis terkait symbol logic</li>
    <li>Kerangka: flip-flop menyimpan satu bit; register dan counter dibangun darinya; kerangka kerja terkait: multiplexer memilih satu dari banyak masukan</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah symbol logic, dibaca persis dalam pakem kelompok Elektronika Digital dan Sistem Logika: flip-flop menyimpan satu bit; register dan counter dibangun darinya. Istilah penyusunnya — symbol logic — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam teknik analisis terkait symbol logic. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: tabel kebenaran mendahului penyederhanaan rangkaian. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks symbol logic.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada symbol logic, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang teknik analisis terkait symbol logic yang memuat symbol logic: diketahui dan ditanyakan ditulis lebih dulu, pakem peta Karnaugh menyederhanakan ekspresi Boolean diterapkan pada symbol logic baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada symbol logic diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada symbol logic, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini teknik analisis terkait symbol logic dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam symbol logic") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Perbandingan dengan pendekatan lain dalam symbol logic" sebagai bekal masuk; tanpa bekal itu, symbol logic kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal teknik analisis terkait symbol logic untuk dipakai pada bab berikutnya, "Batas keabsahan uraian tentang tabel kebenaran". Pada peta cabang Elektronika, Semikonduktor, dan Mikroelektronika, pokok ini bertumpu pada pakem multiplexer memilih satu dari banyak masukan dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 6: Batas keabsahan uraian tentang tabel kebenaran</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Gerbang Logika Dasar: NAND sebagai Gerbang Universal" (Bidang Kelistrikan, cabang Elektronika, Semikonduktor, dan Mikroelektronika, kelompok Elektronika Digital dan Sistem Logika). Isi bab bergerak melalui pengertian tabel kebenaran dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar tabel kebenaran; Mekanisme tabel kebenaran langkah demi langkah; Bukti, data, dan contoh pendukung tabel kebenaran. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan batas keabsahan uraian tentang tabel kebenaran sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian tabel kebenaran dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan tabel kebenaran secara tepat dalam rangkaian batas keabsahan uraian tentang tabel kebenaran. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok tabel kebenaran tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian tabel kebenaran dalam batas keabsahan uraian tentang tabel kebenaran</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: hukum De Morgan menukar AND-OR lewat inversi; dimensi hitung terkait: flip-flop menyimpan satu bit; register dan counter dibangun darinya</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah tabel kebenaran, dibaca persis dalam pakem kelompok Elektronika Digital dan Sistem Logika: tabel kebenaran mendahului penyederhanaan rangkaian. Istilah penyusunnya — tabel kebenaran — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam batas keabsahan uraian tentang tabel kebenaran. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: multiplexer memilih satu dari banyak masukan. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks tabel kebenaran.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada tabel kebenaran, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang batas keabsahan uraian tentang tabel kebenaran yang memuat tabel kebenaran: diketahui dan ditanyakan ditulis lebih dulu, pakem encoder dan decoder saling berkebalikan fungsi diterapkan pada tabel kebenaran baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada tabel kebenaran diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada tabel kebenaran, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini batas keabsahan uraian tentang tabel kebenaran dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar tabel kebenaran") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, tabel kebenaran meletakkan bekal bagi seluruh rangkaian batas keabsahan uraian tentang tabel kebenaran. Ke depan, hasilnya diteruskan ke "Besaran penentu dan hubungan dasar tabel kebenaran", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Elektronika, Semikonduktor, dan Mikroelektronika, pokok ini bertumpu pada pakem peta Karnaugh menyederhanakan ekspresi Boolean dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar tabel kebenaran</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan tabel kebenaran secara tepat dalam rangkaian batas keabsahan uraian tentang tabel kebenaran. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil tabel kebenaran dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam batas keabsahan uraian tentang tabel kebenaran</li>
    <li>Pokok hubungan dasar tabel kebenaran pada subbab ini</li>
    <li>Kerangka: multiplexer memilih satu dari banyak masukan; kerangka kerja terkait: peta Karnaugh menyederhanakan ekspresi Boolean</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: tabel kebenaran dipahami mengikuti pakem kelompok Elektronika Digital dan Sistem Logika — tabel kebenaran mendahului penyederhanaan rangkaian. Unsur istilah yang menyusunnya (tabel kebenaran) diurai lebih dulu, sebab kekeliruan pada batas keabsahan uraian tentang tabel kebenaran umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada tabel kebenaran bertumpu pada pakem kelompok ini: encoder dan decoder saling berkebalikan fungsi. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal tabel kebenaran dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi batas keabsahan uraian tentang tabel kebenaran diambil kasus yang memuat tabel kebenaran, lalu tabel kebenaran dikerjakan mengikuti pakem flip-flop menyimpan satu bit; register dan counter dibangun darinya sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data tabel kebenaran dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga tabel kebenaran harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini batas keabsahan uraian tentang tabel kebenaran dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pengertian tabel kebenaran dan kedudukannya dalam bab ini") dan subbab berikutnya ("Mekanisme tabel kebenaran langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian tabel kebenaran dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, tabel kebenaran kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Mekanisme tabel kebenaran langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Elektronika, Semikonduktor, dan Mikroelektronika, subbab ini menempati simpul yang menghubungkan batas keabsahan uraian tentang tabel kebenaran dengan pakem NAND dan NOR adalah gerbang universal; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada tabel kebenaran, kekeliruan khas pembaca adalah tertukar antara tabel kebenaran dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>C. Mekanisme tabel kebenaran langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan tabel kebenaran secara tepat dalam rangkaian batas keabsahan uraian tentang tabel kebenaran. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil tabel kebenaran dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme tabel kebenaran langkah demi langkah dalam batas keabsahan uraian tentang tabel kebenaran</li>
    <li>Kerangka: NAND dan NOR adalah gerbang universal; dimensi hitung terkait: hukum De Morgan menukar AND-OR lewat inversi</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah tabel kebenaran, dibaca persis dalam pakem kelompok Elektronika Digital dan Sistem Logika: tabel kebenaran mendahului penyederhanaan rangkaian. Pembaca dikenalkan pada kosakata pokoknya — tabel kebenaran — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di batas keabsahan uraian tentang tabel kebenaran, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: encoder dan decoder saling berkebalikan fungsi. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks tabel kebenaran.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada tabel kebenaran, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang batas keabsahan uraian tentang tabel kebenaran yang memuat tabel kebenaran: diketahui dan ditanyakan ditulis lebih dulu, pakem multiplexer memilih satu dari banyak masukan diterapkan pada tabel kebenaran baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada tabel kebenaran diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada tabel kebenaran, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam batas keabsahan uraian tentang tabel kebenaran. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar tabel kebenaran") dan subbab berikutnya ("Bukti, data, dan contoh pendukung tabel kebenaran") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar tabel kebenaran" sebagai bekal masuk; tanpa bekal itu, tabel kebenaran kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung tabel kebenaran", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Elektronika, Semikonduktor, dan Mikroelektronika, pokok ini bertumpu pada pakem flip-flop menyimpan satu bit; register dan counter dibangun darinya dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada tabel kebenaran ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (encoder dan decoder saling berkebalikan fungsi); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>D. Bukti, data, dan contoh pendukung tabel kebenaran</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan tabel kebenaran secara tepat dalam rangkaian batas keabsahan uraian tentang tabel kebenaran. Pada akhir subbab, pembaca sanggup membedakan tabel kebenaran dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam batas keabsahan uraian tentang tabel kebenaran.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam batas keabsahan uraian tentang tabel kebenaran</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung tabel kebenaran pada subbab ini</li>
    <li>Kerangka: tabel kebenaran mendahului penyederhanaan rangkaian; kerangka kerja terkait: encoder dan decoder saling berkebalikan fungsi</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: tabel kebenaran dipahami mengikuti pakem kelompok Elektronika Digital dan Sistem Logika — tabel kebenaran mendahului penyederhanaan rangkaian. Unsur istilah yang menyusunnya (tabel kebenaran) diurai lebih dulu, sebab kekeliruan pada batas keabsahan uraian tentang tabel kebenaran umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada tabel kebenaran bertumpu pada pakem kelompok ini: multiplexer memilih satu dari banyak masukan. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal tabel kebenaran dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi batas keabsahan uraian tentang tabel kebenaran diambil kasus yang memuat tabel kebenaran, lalu tabel kebenaran dikerjakan mengikuti pakem flip-flop menyimpan satu bit; register dan counter dibangun darinya sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data tabel kebenaran dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga tabel kebenaran harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam batas keabsahan uraian tentang tabel kebenaran. Ruang subbab sebelumnya ("Mekanisme tabel kebenaran langkah demi langkah") dan subbab berikutnya ("Salah tafsir yang lazim mengenai tabel kebenaran") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme tabel kebenaran langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, tabel kebenaran kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai tabel kebenaran", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Elektronika, Semikonduktor, dan Mikroelektronika, subbab ini menempati simpul yang menghubungkan batas keabsahan uraian tentang tabel kebenaran dengan pakem NAND dan NOR adalah gerbang universal; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>E. Salah tafsir yang lazim mengenai tabel kebenaran</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan tabel kebenaran secara tepat dalam rangkaian batas keabsahan uraian tentang tabel kebenaran. Pada akhir subbab, pembaca sanggup membedakan tabel kebenaran dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam batas keabsahan uraian tentang tabel kebenaran.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai tabel kebenaran dalam batas keabsahan uraian tentang tabel kebenaran</li>
    <li>Kerangka: NAND dan NOR adalah gerbang universal; kerangka kerja terkait: hukum De Morgan menukar AND-OR lewat inversi</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah tabel kebenaran, dibaca persis dalam pakem kelompok Elektronika Digital dan Sistem Logika: tabel kebenaran mendahului penyederhanaan rangkaian. Pembaca dikenalkan pada kosakata pokoknya — tabel kebenaran — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di batas keabsahan uraian tentang tabel kebenaran, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: peta Karnaugh menyederhanakan ekspresi Boolean. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks tabel kebenaran.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada tabel kebenaran, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang batas keabsahan uraian tentang tabel kebenaran yang memuat tabel kebenaran: diketahui dan ditanyakan ditulis lebih dulu, pakem multiplexer memilih satu dari banyak masukan diterapkan pada tabel kebenaran baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada tabel kebenaran diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada tabel kebenaran, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam batas keabsahan uraian tentang tabel kebenaran. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung tabel kebenaran") dan subbab berikutnya ("Pertanyaan terbuka terkait tabel kebenaran") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung tabel kebenaran" sebagai bekal masuk; tanpa bekal itu, tabel kebenaran kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait tabel kebenaran", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Elektronika, Semikonduktor, dan Mikroelektronika, pokok ini bertumpu pada pakem flip-flop menyimpan satu bit; register dan counter dibangun darinya dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada tabel kebenaran ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (peta Karnaugh menyederhanakan ekspresi Boolean); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>F. Pertanyaan terbuka terkait tabel kebenaran</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan tabel kebenaran secara tepat dalam rangkaian batas keabsahan uraian tentang tabel kebenaran. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai tabel kebenaran — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait tabel kebenaran dalam batas keabsahan uraian tentang tabel kebenaran</li>
    <li>Kerangka: tabel kebenaran mendahului penyederhanaan rangkaian; kerangka kerja terkait: flip-flop menyimpan satu bit; register dan counter dibangun darinya</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti tabel kebenaran sebagaimana dirumuskan pakem kelompok Elektronika Digital dan Sistem Logika: tabel kebenaran mendahului penyederhanaan rangkaian. Unsur istilah yang menyusunnya (tabel kebenaran) diurai lebih dulu, sebab kekeliruan pada batas keabsahan uraian tentang tabel kebenaran umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur tabel kebenaran diringkas oleh pakem kelompok berikut: encoder dan decoder saling berkebalikan fungsi. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi tabel kebenaran pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus tabel kebenaran dari awal sampai akhir: rumusan soal, penerapan pakem flip-flop menyimpan satu bit; register dan counter dibangun darinya pada tabel kebenaran, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data tabel kebenaran yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang tabel kebenaran dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini batas keabsahan uraian tentang tabel kebenaran dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai tabel kebenaran") dan subbab berikutnya ("Sintesis sementara mengenai tabel kebenaran") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai tabel kebenaran" sebagai bekal masuk; tanpa bekal itu, tabel kebenaran kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai tabel kebenaran", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Elektronika, Semikonduktor, dan Mikroelektronika ditopang oleh pakem NAND dan NOR adalah gerbang universal; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil tabel kebenaran sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>G. Sintesis sementara mengenai tabel kebenaran</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan tabel kebenaran secara tepat dalam rangkaian batas keabsahan uraian tentang tabel kebenaran. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil tabel kebenaran dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai tabel kebenaran dalam batas keabsahan uraian tentang tabel kebenaran</li>
    <li>Kerangka: peta Karnaugh menyederhanakan ekspresi Boolean; dimensi hitung terkait: multiplexer memilih satu dari banyak masukan</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: tabel kebenaran dipahami mengikuti pakem kelompok Elektronika Digital dan Sistem Logika — tabel kebenaran mendahului penyederhanaan rangkaian. Unsur istilah yang menyusunnya (tabel kebenaran) diurai lebih dulu, sebab kekeliruan pada batas keabsahan uraian tentang tabel kebenaran umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada tabel kebenaran bertumpu pada pakem kelompok ini: encoder dan decoder saling berkebalikan fungsi. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal tabel kebenaran dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi batas keabsahan uraian tentang tabel kebenaran diambil kasus yang memuat tabel kebenaran, lalu tabel kebenaran dikerjakan mengikuti pakem flip-flop menyimpan satu bit; register dan counter dibangun darinya sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data tabel kebenaran dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga tabel kebenaran harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam batas keabsahan uraian tentang tabel kebenaran. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait tabel kebenaran") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait tabel kebenaran" sebagai bekal masuk; tanpa bekal itu, tabel kebenaran kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal batas keabsahan uraian tentang tabel kebenaran untuk dipakai pada bab berikutnya, "Keterkaitan implementasi CMOS dan TTL dengan bahasan lain di buku ini". Dalam susunan cabang Elektronika, Semikonduktor, dan Mikroelektronika, subbab ini menempati simpul yang menghubungkan batas keabsahan uraian tentang tabel kebenaran dengan pakem hukum De Morgan menukar AND-OR lewat inversi; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 7: Keterkaitan implementasi CMOS dan TTL dengan bahasan lain di buku ini</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Gerbang Logika Dasar: NAND sebagai Gerbang Universal" (Bidang Kelistrikan, cabang Elektronika, Semikonduktor, dan Mikroelektronika, kelompok Elektronika Digital dan Sistem Logika). Isi bab bergerak melalui pengertian implementasi CMOS dan TTL dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar implementasi CMOS dan TTL; Mekanisme implementasi CMOS dan TTL langkah demi langkah; Bukti, data, dan contoh pendukung implementasi CMOS dan TTL. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan keterkaitan implementasi CMOS dan TTL dengan bahasan lain di buku ini sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian implementasi CMOS dan TTL dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan implementasi CMOS dan TTL secara tepat dalam rangkaian keterkaitan implementasi CMOS dan TTL dengan bahasan lain di buku ini. Pada akhir subbab, pembaca sanggup membedakan implementasi CMOS dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam keterkaitan implementasi CMOS dan TTL dengan bahasan lain di buku ini.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian implementasi CMOS dalam keterkaitan implementasi CMOS dan TTL dengan bahasan lain di buku ini</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: multiplexer memilih satu dari banyak masukan; dimensi hitung terkait: NAND dan NOR adalah gerbang universal</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah implementasi CMOS dan TTL, dibaca persis dalam pakem kelompok Elektronika Digital dan Sistem Logika: peta Karnaugh menyederhanakan ekspresi Boolean. Pembaca dikenalkan pada kosakata pokoknya — implementasi CMOS — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di keterkaitan implementasi CMOS dan TTL dengan bahasan lain di buku ini, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: flip-flop menyimpan satu bit; register dan counter dibangun darinya. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks implementasi CMOS dan TTL.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada implementasi CMOS dan TTL, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang keterkaitan implementasi CMOS dan TTL dengan bahasan lain di buku ini yang memuat implementasi CMOS: diketahui dan ditanyakan ditulis lebih dulu, pakem NAND dan NOR adalah gerbang universal diterapkan pada implementasi CMOS dan TTL baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada implementasi CMOS diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada implementasi CMOS dan TTL, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini keterkaitan implementasi CMOS dan TTL dengan bahasan lain di buku ini dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar implementasi CMOS dan TTL") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, implementasi CMOS dan TTL meletakkan bekal bagi seluruh rangkaian keterkaitan implementasi CMOS dan TTL dengan bahasan lain di buku ini. Ke depan, hasilnya diteruskan ke "Besaran penentu dan hubungan dasar implementasi CMOS dan TTL", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Elektronika, Semikonduktor, dan Mikroelektronika, pokok ini bertumpu pada pakem encoder dan decoder saling berkebalikan fungsi dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar implementasi CMOS dan TTL</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan implementasi CMOS dan TTL secara tepat dalam rangkaian keterkaitan implementasi CMOS dan TTL dengan bahasan lain di buku ini. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil implementasi CMOS dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam keterkaitan implementasi CMOS dan TTL dengan bahasan lain di buku ini</li>
    <li>Pokok hubungan dasar implementasi CMOS pada subbab ini</li>
    <li>Kerangka: NAND dan NOR adalah gerbang universal; dimensi hitung terkait: flip-flop menyimpan satu bit; register dan counter dibangun darinya</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: implementasi CMOS dan TTL dipahami mengikuti pakem kelompok Elektronika Digital dan Sistem Logika — NAND dan NOR adalah gerbang universal. Unsur istilah yang menyusunnya (implementasi CMOS) diurai lebih dulu, sebab kekeliruan pada keterkaitan implementasi CMOS dan TTL dengan bahasan lain di buku ini umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada implementasi CMOS dan TTL bertumpu pada pakem kelompok ini: flip-flop menyimpan satu bit; register dan counter dibangun darinya. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal implementasi CMOS dan TTL dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi keterkaitan implementasi CMOS dan TTL dengan bahasan lain di buku ini diambil kasus yang memuat implementasi CMOS, lalu implementasi CMOS dan TTL dikerjakan mengikuti pakem peta Karnaugh menyederhanakan ekspresi Boolean sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data implementasi CMOS dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga implementasi CMOS dan TTL harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam keterkaitan implementasi CMOS dan TTL dengan bahasan lain di buku ini. Ruang subbab sebelumnya ("Pengertian implementasi CMOS dan TTL dan kedudukannya dalam bab ini") dan subbab berikutnya ("Mekanisme implementasi CMOS dan TTL langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian implementasi CMOS dan TTL dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, implementasi CMOS dan TTL kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Mekanisme implementasi CMOS dan TTL langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Elektronika, Semikonduktor, dan Mikroelektronika, subbab ini menempati simpul yang menghubungkan keterkaitan implementasi CMOS dan TTL dengan bahasan lain di buku ini dengan pakem hukum De Morgan menukar AND-OR lewat inversi; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada implementasi CMOS dan TTL, kekeliruan khas pembaca adalah tertukar antara implementasi CMOS dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>C. Mekanisme implementasi CMOS dan TTL langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan implementasi CMOS dan TTL secara tepat dalam rangkaian keterkaitan implementasi CMOS dan TTL dengan bahasan lain di buku ini. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai implementasi CMOS — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme implementasi CMOS dalam keterkaitan implementasi CMOS dan TTL dengan bahasan lain di buku ini</li>
    <li>Pokok TTL langkah demi langkah pada subbab ini</li>
    <li>Kerangka: multiplexer memilih satu dari banyak masukan; dimensi hitung terkait: encoder dan decoder saling berkebalikan fungsi</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti implementasi CMOS dan TTL sebagaimana dirumuskan pakem kelompok Elektronika Digital dan Sistem Logika: flip-flop menyimpan satu bit; register dan counter dibangun darinya. Pembaca dikenalkan pada kosakata pokoknya — implementasi CMOS — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di keterkaitan implementasi CMOS dan TTL dengan bahasan lain di buku ini, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur implementasi CMOS dan TTL diringkas oleh pakem kelompok berikut: encoder dan decoder saling berkebalikan fungsi. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi implementasi CMOS dan TTL pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus implementasi CMOS dari awal sampai akhir: rumusan soal, penerapan pakem multiplexer memilih satu dari banyak masukan pada implementasi CMOS dan TTL, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data implementasi CMOS yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang implementasi CMOS dan TTL dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam keterkaitan implementasi CMOS dan TTL dengan bahasan lain di buku ini. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar implementasi CMOS dan TTL") dan subbab berikutnya ("Bukti, data, dan contoh pendukung implementasi CMOS dan TTL") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar implementasi CMOS dan TTL" sebagai bekal masuk; tanpa bekal itu, implementasi CMOS dan TTL kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung implementasi CMOS dan TTL", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Elektronika, Semikonduktor, dan Mikroelektronika ditopang oleh pakem tabel kebenaran mendahului penyederhanaan rangkaian; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil implementasi CMOS dan TTL sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada implementasi CMOS dan TTL rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam keterkaitan implementasi CMOS dan TTL dengan bahasan lain di buku ini. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem encoder dan decoder saling berkebalikan fungsi, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>D. Bukti, data, dan contoh pendukung implementasi CMOS dan TTL</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan implementasi CMOS dan TTL secara tepat dalam rangkaian keterkaitan implementasi CMOS dan TTL dengan bahasan lain di buku ini. Pada akhir subbab, pembaca sanggup membedakan implementasi CMOS dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam keterkaitan implementasi CMOS dan TTL dengan bahasan lain di buku ini.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam keterkaitan implementasi CMOS dan TTL dengan bahasan lain di buku ini</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung implementasi CMOS pada subbab ini</li>
    <li>Kerangka: encoder dan decoder saling berkebalikan fungsi; dimensi hitung terkait: peta Karnaugh menyederhanakan ekspresi Boolean</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah implementasi CMOS dan TTL, dibaca persis dalam pakem kelompok Elektronika Digital dan Sistem Logika: hukum De Morgan menukar AND-OR lewat inversi. Unsur istilah yang menyusunnya (implementasi CMOS) diurai lebih dulu, sebab kekeliruan pada keterkaitan implementasi CMOS dan TTL dengan bahasan lain di buku ini umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: NAND dan NOR adalah gerbang universal. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks implementasi CMOS dan TTL.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada implementasi CMOS dan TTL, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang keterkaitan implementasi CMOS dan TTL dengan bahasan lain di buku ini yang memuat implementasi CMOS: diketahui dan ditanyakan ditulis lebih dulu, pakem encoder dan decoder saling berkebalikan fungsi diterapkan pada implementasi CMOS dan TTL baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada implementasi CMOS diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada implementasi CMOS dan TTL, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini keterkaitan implementasi CMOS dan TTL dengan bahasan lain di buku ini dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Mekanisme implementasi CMOS dan TTL langkah demi langkah") dan subbab berikutnya ("Penerapan implementasi CMOS dan TTL pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme implementasi CMOS dan TTL langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, implementasi CMOS dan TTL kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan implementasi CMOS dan TTL pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Elektronika, Semikonduktor, dan Mikroelektronika, pokok ini bertumpu pada pakem peta Karnaugh menyederhanakan ekspresi Boolean dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>E. Penerapan implementasi CMOS dan TTL pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan implementasi CMOS dan TTL secara tepat dalam rangkaian keterkaitan implementasi CMOS dan TTL dengan bahasan lain di buku ini. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai implementasi CMOS — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan implementasi CMOS dalam keterkaitan implementasi CMOS dan TTL dengan bahasan lain di buku ini</li>
    <li>Pokok TTL pada kasus nyata pada subbab ini</li>
    <li>Kerangka: flip-flop menyimpan satu bit; register dan counter dibangun darinya; kerangka kerja terkait: NAND dan NOR adalah gerbang universal</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti implementasi CMOS dan TTL sebagaimana dirumuskan pakem kelompok Elektronika Digital dan Sistem Logika: peta Karnaugh menyederhanakan ekspresi Boolean. Unsur istilah yang menyusunnya (implementasi CMOS) diurai lebih dulu, sebab kekeliruan pada keterkaitan implementasi CMOS dan TTL dengan bahasan lain di buku ini umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur implementasi CMOS dan TTL diringkas oleh pakem kelompok berikut: tabel kebenaran mendahului penyederhanaan rangkaian. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi implementasi CMOS dan TTL pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus implementasi CMOS dari awal sampai akhir: rumusan soal, penerapan pakem NAND dan NOR adalah gerbang universal pada implementasi CMOS dan TTL, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data implementasi CMOS yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang implementasi CMOS dan TTL dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini keterkaitan implementasi CMOS dan TTL dengan bahasan lain di buku ini dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung implementasi CMOS dan TTL") dan subbab berikutnya ("Salah tafsir yang lazim mengenai implementasi CMOS dan TTL") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung implementasi CMOS dan TTL" sebagai bekal masuk; tanpa bekal itu, implementasi CMOS dan TTL kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai implementasi CMOS dan TTL", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Elektronika, Semikonduktor, dan Mikroelektronika ditopang oleh pakem multiplexer memilih satu dari banyak masukan; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil implementasi CMOS dan TTL sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada implementasi CMOS dan TTL rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam keterkaitan implementasi CMOS dan TTL dengan bahasan lain di buku ini. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem tabel kebenaran mendahului penyederhanaan rangkaian, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>F. Salah tafsir yang lazim mengenai implementasi CMOS dan TTL</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan implementasi CMOS dan TTL secara tepat dalam rangkaian keterkaitan implementasi CMOS dan TTL dengan bahasan lain di buku ini. Pada akhir subbab, pembaca sanggup membedakan implementasi CMOS dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam keterkaitan implementasi CMOS dan TTL dengan bahasan lain di buku ini.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai implementasi CMOS dalam keterkaitan implementasi CMOS dan TTL dengan bahasan lain di buku ini</li>
    <li>Kerangka: multiplexer memilih satu dari banyak masukan; kerangka kerja terkait: flip-flop menyimpan satu bit; register dan counter dibangun darinya</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: implementasi CMOS dan TTL dipahami mengikuti pakem kelompok Elektronika Digital dan Sistem Logika — multiplexer memilih satu dari banyak masukan. Unsur istilah yang menyusunnya (implementasi CMOS) diurai lebih dulu, sebab kekeliruan pada keterkaitan implementasi CMOS dan TTL dengan bahasan lain di buku ini umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada implementasi CMOS dan TTL bertumpu pada pakem kelompok ini: hukum De Morgan menukar AND-OR lewat inversi. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal implementasi CMOS dan TTL dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi keterkaitan implementasi CMOS dan TTL dengan bahasan lain di buku ini diambil kasus yang memuat implementasi CMOS, lalu implementasi CMOS dan TTL dikerjakan mengikuti pakem peta Karnaugh menyederhanakan ekspresi Boolean sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data implementasi CMOS dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga implementasi CMOS dan TTL harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam keterkaitan implementasi CMOS dan TTL dengan bahasan lain di buku ini. Ruang subbab sebelumnya ("Penerapan implementasi CMOS dan TTL pada kasus nyata") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan implementasi CMOS dan TTL") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan implementasi CMOS dan TTL pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, implementasi CMOS dan TTL kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan implementasi CMOS dan TTL", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Elektronika, Semikonduktor, dan Mikroelektronika, subbab ini menempati simpul yang menghubungkan keterkaitan implementasi CMOS dan TTL dengan bahasan lain di buku ini dengan pakem flip-flop menyimpan satu bit; register dan counter dibangun darinya; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada implementasi CMOS dan TTL, kekeliruan khas pembaca adalah tertukar antara implementasi CMOS dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>G. Teknik pengukuran yang terkait dengan implementasi CMOS dan TTL</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan implementasi CMOS dan TTL secara tepat dalam rangkaian keterkaitan implementasi CMOS dan TTL dengan bahasan lain di buku ini. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil implementasi CMOS dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan implementasi CMOS dalam keterkaitan implementasi CMOS dan TTL dengan bahasan lain di buku ini</li>
    <li>Kerangka: multiplexer memilih satu dari banyak masukan; dimensi hitung terkait: encoder dan decoder saling berkebalikan fungsi</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti implementasi CMOS dan TTL sebagaimana dirumuskan pakem kelompok Elektronika Digital dan Sistem Logika: NAND dan NOR adalah gerbang universal. Pembaca dikenalkan pada kosakata pokoknya — implementasi CMOS — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di keterkaitan implementasi CMOS dan TTL dengan bahasan lain di buku ini, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur implementasi CMOS dan TTL diringkas oleh pakem kelompok berikut: encoder dan decoder saling berkebalikan fungsi. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi implementasi CMOS dan TTL pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus implementasi CMOS dari awal sampai akhir: rumusan soal, penerapan pakem tabel kebenaran mendahului penyederhanaan rangkaian pada implementasi CMOS dan TTL, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data implementasi CMOS yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang implementasi CMOS dan TTL dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam keterkaitan implementasi CMOS dan TTL dengan bahasan lain di buku ini. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai implementasi CMOS dan TTL") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai implementasi CMOS dan TTL" sebagai bekal masuk; tanpa bekal itu, implementasi CMOS dan TTL kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal keterkaitan implementasi CMOS dan TTL dengan bahasan lain di buku ini untuk dipakai pada bab berikutnya, "Studi kasus: XOR untuk parity pada sistem nyata". Kedudukan subbab ini pada cabang Elektronika, Semikonduktor, dan Mikroelektronika ditopang oleh pakem flip-flop menyimpan satu bit; register dan counter dibangun darinya; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil implementasi CMOS dan TTL sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada implementasi CMOS dan TTL rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam keterkaitan implementasi CMOS dan TTL dengan bahasan lain di buku ini. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem encoder dan decoder saling berkebalikan fungsi, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

</details>

<details>
<summary><h2>Bab 8: Studi kasus: XOR untuk parity pada sistem nyata</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Gerbang Logika Dasar: NAND sebagai Gerbang Universal" (Bidang Kelistrikan, cabang Elektronika, Semikonduktor, dan Mikroelektronika, kelompok Elektronika Digital dan Sistem Logika). Isi bab bergerak melalui pengertian XOR untuk parity dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar XOR untuk parity; Salah tafsir yang lazim mengenai XOR untuk parity; Sejarah singkat pemahaman tentang XOR untuk parity. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan studi kasus: XOR untuk parity pada sistem nyata sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian XOR untuk parity dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan XOR untuk parity secara tepat dalam rangkaian studi kasus: XOR untuk parity pada sistem nyata. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok XOR untuk parity tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian XOR untuk parity dalam studi kasus: XOR untuk parity pada sistem nyata</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: multiplexer memilih satu dari banyak masukan; dimensi hitung terkait: flip-flop menyimpan satu bit; register dan counter dibangun darinya</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: XOR untuk parity dipahami mengikuti pakem kelompok Elektronika Digital dan Sistem Logika — encoder dan decoder saling berkebalikan fungsi. Unsur istilah yang menyusunnya (XOR untuk parity) diurai lebih dulu, sebab kekeliruan pada studi kasus: XOR untuk parity pada sistem nyata umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada XOR untuk parity bertumpu pada pakem kelompok ini: flip-flop menyimpan satu bit; register dan counter dibangun darinya. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal XOR untuk parity dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi studi kasus: XOR untuk parity pada sistem nyata diambil kasus yang memuat XOR untuk parity, lalu XOR untuk parity dikerjakan mengikuti pakem peta Karnaugh menyederhanakan ekspresi Boolean sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data XOR untuk parity dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga XOR untuk parity harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini studi kasus: XOR untuk parity pada sistem nyata dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar XOR untuk parity") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, XOR untuk parity meletakkan bekal bagi seluruh rangkaian studi kasus: XOR untuk parity pada sistem nyata. Ke depan, hasilnya diteruskan ke "Besaran penentu dan hubungan dasar XOR untuk parity", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Elektronika, Semikonduktor, dan Mikroelektronika, subbab ini menempati simpul yang menghubungkan studi kasus: XOR untuk parity pada sistem nyata dengan pakem hukum De Morgan menukar AND-OR lewat inversi; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar XOR untuk parity</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan XOR untuk parity secara tepat dalam rangkaian studi kasus: XOR untuk parity pada sistem nyata. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok XOR untuk parity tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam studi kasus: XOR untuk parity pada sistem nyata</li>
    <li>Pokok hubungan dasar XOR untuk parity pada subbab ini</li>
    <li>Kerangka: NAND dan NOR adalah gerbang universal; dimensi hitung terkait: hukum De Morgan menukar AND-OR lewat inversi</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti XOR untuk parity sebagaimana dirumuskan pakem kelompok Elektronika Digital dan Sistem Logika: encoder dan decoder saling berkebalikan fungsi. Pembaca dikenalkan pada kosakata pokoknya — XOR untuk parity — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di studi kasus: XOR untuk parity pada sistem nyata, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur XOR untuk parity diringkas oleh pakem kelompok berikut: tabel kebenaran mendahului penyederhanaan rangkaian. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi XOR untuk parity pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus XOR untuk parity dari awal sampai akhir: rumusan soal, penerapan pakem multiplexer memilih satu dari banyak masukan pada XOR untuk parity, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data XOR untuk parity yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang XOR untuk parity dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam studi kasus: XOR untuk parity pada sistem nyata. Ruang subbab sebelumnya ("Pengertian XOR untuk parity dan kedudukannya dalam bab ini") dan subbab berikutnya ("Salah tafsir yang lazim mengenai XOR untuk parity") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian XOR untuk parity dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, XOR untuk parity kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai XOR untuk parity", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Elektronika, Semikonduktor, dan Mikroelektronika ditopang oleh pakem NAND dan NOR adalah gerbang universal; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil XOR untuk parity sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada XOR untuk parity rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam studi kasus: XOR untuk parity pada sistem nyata. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem tabel kebenaran mendahului penyederhanaan rangkaian, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>C. Salah tafsir yang lazim mengenai XOR untuk parity</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan XOR untuk parity secara tepat dalam rangkaian studi kasus: XOR untuk parity pada sistem nyata. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai XOR untuk parity — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai XOR untuk parity dalam studi kasus: XOR untuk parity pada sistem nyata</li>
    <li>Kerangka: tabel kebenaran mendahului penyederhanaan rangkaian; dimensi hitung terkait: NAND dan NOR adalah gerbang universal</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah XOR untuk parity, dibaca persis dalam pakem kelompok Elektronika Digital dan Sistem Logika: encoder dan decoder saling berkebalikan fungsi. Pembaca dikenalkan pada kosakata pokoknya — XOR untuk parity — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di studi kasus: XOR untuk parity pada sistem nyata, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: flip-flop menyimpan satu bit; register dan counter dibangun darinya. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks XOR untuk parity.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada XOR untuk parity, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang studi kasus: XOR untuk parity pada sistem nyata yang memuat XOR untuk parity: diketahui dan ditanyakan ditulis lebih dulu, pakem hukum De Morgan menukar AND-OR lewat inversi diterapkan pada XOR untuk parity baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada XOR untuk parity diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada XOR untuk parity, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini studi kasus: XOR untuk parity pada sistem nyata dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar XOR untuk parity") dan subbab berikutnya ("Sejarah singkat pemahaman tentang XOR untuk parity") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar XOR untuk parity" sebagai bekal masuk; tanpa bekal itu, XOR untuk parity kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang XOR untuk parity", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Elektronika, Semikonduktor, dan Mikroelektronika, pokok ini bertumpu pada pakem peta Karnaugh menyederhanakan ekspresi Boolean dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada XOR untuk parity ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (flip-flop menyimpan satu bit; register dan counter dibangun darinya); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>D. Sejarah singkat pemahaman tentang XOR untuk parity</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan XOR untuk parity secara tepat dalam rangkaian studi kasus: XOR untuk parity pada sistem nyata. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil XOR untuk parity dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang XOR untuk parity dalam studi kasus: XOR untuk parity pada sistem nyata</li>
    <li>Kerangka: multiplexer memilih satu dari banyak masukan; kerangka kerja terkait: NAND dan NOR adalah gerbang universal</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: XOR untuk parity dipahami mengikuti pakem kelompok Elektronika Digital dan Sistem Logika — tabel kebenaran mendahului penyederhanaan rangkaian. Istilah penyusunnya — XOR untuk parity — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam studi kasus: XOR untuk parity pada sistem nyata. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada XOR untuk parity bertumpu pada pakem kelompok ini: NAND dan NOR adalah gerbang universal. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal XOR untuk parity dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi studi kasus: XOR untuk parity pada sistem nyata diambil kasus yang memuat XOR untuk parity, lalu XOR untuk parity dikerjakan mengikuti pakem peta Karnaugh menyederhanakan ekspresi Boolean sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data XOR untuk parity dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga XOR untuk parity harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam studi kasus: XOR untuk parity pada sistem nyata. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai XOR untuk parity") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan XOR untuk parity") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai XOR untuk parity" sebagai bekal masuk; tanpa bekal itu, XOR untuk parity kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan XOR untuk parity", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Elektronika, Semikonduktor, dan Mikroelektronika, subbab ini menempati simpul yang menghubungkan studi kasus: XOR untuk parity pada sistem nyata dengan pakem encoder dan decoder saling berkebalikan fungsi; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>E. Teknik pengukuran yang terkait dengan XOR untuk parity</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan XOR untuk parity secara tepat dalam rangkaian studi kasus: XOR untuk parity pada sistem nyata. Pada akhir subbab, pembaca sanggup membedakan XOR untuk parity dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam studi kasus: XOR untuk parity pada sistem nyata.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan XOR untuk parity dalam studi kasus: XOR untuk parity pada sistem nyata</li>
    <li>Kerangka: peta Karnaugh menyederhanakan ekspresi Boolean; dimensi hitung terkait: multiplexer memilih satu dari banyak masukan</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti XOR untuk parity sebagaimana dirumuskan pakem kelompok Elektronika Digital dan Sistem Logika: peta Karnaugh menyederhanakan ekspresi Boolean. Unsur istilah yang menyusunnya (XOR untuk parity) diurai lebih dulu, sebab kekeliruan pada studi kasus: XOR untuk parity pada sistem nyata umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur XOR untuk parity diringkas oleh pakem kelompok berikut: flip-flop menyimpan satu bit; register dan counter dibangun darinya. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi XOR untuk parity pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus XOR untuk parity dari awal sampai akhir: rumusan soal, penerapan pakem hukum De Morgan menukar AND-OR lewat inversi pada XOR untuk parity, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data XOR untuk parity yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang XOR untuk parity dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam studi kasus: XOR untuk parity pada sistem nyata. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang XOR untuk parity") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam XOR untuk parity") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang XOR untuk parity" sebagai bekal masuk; tanpa bekal itu, XOR untuk parity kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam XOR untuk parity", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Elektronika, Semikonduktor, dan Mikroelektronika ditopang oleh pakem multiplexer memilih satu dari banyak masukan; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil XOR untuk parity sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada XOR untuk parity rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam studi kasus: XOR untuk parity pada sistem nyata. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem flip-flop menyimpan satu bit; register dan counter dibangun darinya, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>F. Perbandingan dengan pendekatan lain dalam XOR untuk parity</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan XOR untuk parity secara tepat dalam rangkaian studi kasus: XOR untuk parity pada sistem nyata. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai XOR untuk parity — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam XOR untuk parity dalam studi kasus: XOR untuk parity pada sistem nyata</li>
    <li>Kerangka: flip-flop menyimpan satu bit; register dan counter dibangun darinya; dimensi hitung terkait: hukum De Morgan menukar AND-OR lewat inversi</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti XOR untuk parity sebagaimana dirumuskan pakem kelompok Elektronika Digital dan Sistem Logika: flip-flop menyimpan satu bit; register dan counter dibangun darinya. Istilah penyusunnya — XOR untuk parity — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam studi kasus: XOR untuk parity pada sistem nyata. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur XOR untuk parity diringkas oleh pakem kelompok berikut: hukum De Morgan menukar AND-OR lewat inversi. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi XOR untuk parity pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus XOR untuk parity dari awal sampai akhir: rumusan soal, penerapan pakem encoder dan decoder saling berkebalikan fungsi pada XOR untuk parity, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data XOR untuk parity yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang XOR untuk parity dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam studi kasus: XOR untuk parity pada sistem nyata. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan XOR untuk parity") dan subbab berikutnya ("Sintesis sementara mengenai XOR untuk parity") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan XOR untuk parity" sebagai bekal masuk; tanpa bekal itu, XOR untuk parity kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai XOR untuk parity", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Elektronika, Semikonduktor, dan Mikroelektronika ditopang oleh pakem multiplexer memilih satu dari banyak masukan; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil XOR untuk parity sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>G. Sintesis sementara mengenai XOR untuk parity</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan XOR untuk parity secara tepat dalam rangkaian studi kasus: XOR untuk parity pada sistem nyata. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai XOR untuk parity — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai XOR untuk parity dalam studi kasus: XOR untuk parity pada sistem nyata</li>
    <li>Kerangka: peta Karnaugh menyederhanakan ekspresi Boolean; dimensi hitung terkait: hukum De Morgan menukar AND-OR lewat inversi</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah XOR untuk parity, dibaca persis dalam pakem kelompok Elektronika Digital dan Sistem Logika: NAND dan NOR adalah gerbang universal. Unsur istilah yang menyusunnya (XOR untuk parity) diurai lebih dulu, sebab kekeliruan pada studi kasus: XOR untuk parity pada sistem nyata umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: multiplexer memilih satu dari banyak masukan. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks XOR untuk parity.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada XOR untuk parity, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang studi kasus: XOR untuk parity pada sistem nyata yang memuat XOR untuk parity: diketahui dan ditanyakan ditulis lebih dulu, pakem tabel kebenaran mendahului penyederhanaan rangkaian diterapkan pada XOR untuk parity baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada XOR untuk parity diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada XOR untuk parity, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam studi kasus: XOR untuk parity pada sistem nyata. Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam XOR untuk parity") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Perbandingan dengan pendekatan lain dalam XOR untuk parity" sebagai bekal masuk; tanpa bekal itu, XOR untuk parity kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal studi kasus: XOR untuk parity pada sistem nyata untuk dipakai pada bab berikutnya, "Studi kasus: implementasi CMOS dan TTL pada sistem nyata". Pada peta cabang Elektronika, Semikonduktor, dan Mikroelektronika, pokok ini bertumpu pada pakem peta Karnaugh menyederhanakan ekspresi Boolean dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 9: Studi kasus: implementasi CMOS dan TTL pada sistem nyata</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Gerbang Logika Dasar: NAND sebagai Gerbang Universal" (Bidang Kelistrikan, cabang Elektronika, Semikonduktor, dan Mikroelektronika, kelompok Elektronika Digital dan Sistem Logika). Isi bab bergerak melalui pengertian implementasi CMOS dan TTL dan kedudukannya dalam bab ini; Mekanisme implementasi CMOS dan TTL langkah demi langkah; Penerapan implementasi CMOS dan TTL pada kasus nyata; Pertanyaan terbuka terkait implementasi CMOS dan TTL. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan studi kasus: implementasi CMOS dan TTL pada sistem nyata sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian implementasi CMOS dan TTL dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan implementasi CMOS dan TTL secara tepat dalam rangkaian studi kasus: implementasi CMOS dan TTL pada sistem nyata. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok implementasi CMOS tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian implementasi CMOS dalam studi kasus: implementasi CMOS dan TTL pada sistem nyata</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: encoder dan decoder saling berkebalikan fungsi; kerangka kerja terkait: tabel kebenaran mendahului penyederhanaan rangkaian</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti implementasi CMOS dan TTL sebagaimana dirumuskan pakem kelompok Elektronika Digital dan Sistem Logika: tabel kebenaran mendahului penyederhanaan rangkaian. Unsur istilah yang menyusunnya (implementasi CMOS) diurai lebih dulu, sebab kekeliruan pada studi kasus: implementasi CMOS dan TTL pada sistem nyata umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur implementasi CMOS dan TTL diringkas oleh pakem kelompok berikut: multiplexer memilih satu dari banyak masukan. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi implementasi CMOS dan TTL pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus implementasi CMOS dari awal sampai akhir: rumusan soal, penerapan pakem flip-flop menyimpan satu bit; register dan counter dibangun darinya pada implementasi CMOS dan TTL, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data implementasi CMOS yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang implementasi CMOS dan TTL dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam studi kasus: implementasi CMOS dan TTL pada sistem nyata. Ruang subbab berikutnya ("Mekanisme implementasi CMOS dan TTL langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, implementasi CMOS dan TTL meletakkan bekal bagi seluruh rangkaian studi kasus: implementasi CMOS dan TTL pada sistem nyata. Ke depan, hasilnya diteruskan ke "Mekanisme implementasi CMOS dan TTL langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Elektronika, Semikonduktor, dan Mikroelektronika ditopang oleh pakem NAND dan NOR adalah gerbang universal; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil implementasi CMOS dan TTL sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>B. Mekanisme implementasi CMOS dan TTL langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan implementasi CMOS dan TTL secara tepat dalam rangkaian studi kasus: implementasi CMOS dan TTL pada sistem nyata. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil implementasi CMOS dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme implementasi CMOS dalam studi kasus: implementasi CMOS dan TTL pada sistem nyata</li>
    <li>Pokok TTL langkah demi langkah pada subbab ini</li>
    <li>Kerangka: encoder dan decoder saling berkebalikan fungsi; dimensi hitung terkait: flip-flop menyimpan satu bit; register dan counter dibangun darinya</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti implementasi CMOS dan TTL sebagaimana dirumuskan pakem kelompok Elektronika Digital dan Sistem Logika: NAND dan NOR adalah gerbang universal. Unsur istilah yang menyusunnya (implementasi CMOS) diurai lebih dulu, sebab kekeliruan pada studi kasus: implementasi CMOS dan TTL pada sistem nyata umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur implementasi CMOS dan TTL diringkas oleh pakem kelompok berikut: tabel kebenaran mendahului penyederhanaan rangkaian. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi implementasi CMOS dan TTL pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus implementasi CMOS dari awal sampai akhir: rumusan soal, penerapan pakem encoder dan decoder saling berkebalikan fungsi pada implementasi CMOS dan TTL, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data implementasi CMOS yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang implementasi CMOS dan TTL dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam studi kasus: implementasi CMOS dan TTL pada sistem nyata. Ruang subbab sebelumnya ("Pengertian implementasi CMOS dan TTL dan kedudukannya dalam bab ini") dan subbab berikutnya ("Penerapan implementasi CMOS dan TTL pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian implementasi CMOS dan TTL dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, implementasi CMOS dan TTL kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan implementasi CMOS dan TTL pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Elektronika, Semikonduktor, dan Mikroelektronika ditopang oleh pakem hukum De Morgan menukar AND-OR lewat inversi; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil implementasi CMOS dan TTL sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada implementasi CMOS dan TTL rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam studi kasus: implementasi CMOS dan TTL pada sistem nyata. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem tabel kebenaran mendahului penyederhanaan rangkaian, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>C. Penerapan implementasi CMOS dan TTL pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan implementasi CMOS dan TTL secara tepat dalam rangkaian studi kasus: implementasi CMOS dan TTL pada sistem nyata. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai implementasi CMOS — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan implementasi CMOS dalam studi kasus: implementasi CMOS dan TTL pada sistem nyata</li>
    <li>Pokok TTL pada kasus nyata pada subbab ini</li>
    <li>Kerangka: encoder dan decoder saling berkebalikan fungsi; dimensi hitung terkait: multiplexer memilih satu dari banyak masukan</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: implementasi CMOS dan TTL dipahami mengikuti pakem kelompok Elektronika Digital dan Sistem Logika — NAND dan NOR adalah gerbang universal. Istilah penyusunnya — implementasi CMOS — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam studi kasus: implementasi CMOS dan TTL pada sistem nyata. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada implementasi CMOS dan TTL bertumpu pada pakem kelompok ini: hukum De Morgan menukar AND-OR lewat inversi. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal implementasi CMOS dan TTL dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi studi kasus: implementasi CMOS dan TTL pada sistem nyata diambil kasus yang memuat implementasi CMOS, lalu implementasi CMOS dan TTL dikerjakan mengikuti pakem encoder dan decoder saling berkebalikan fungsi sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data implementasi CMOS dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga implementasi CMOS dan TTL harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam studi kasus: implementasi CMOS dan TTL pada sistem nyata. Ruang subbab sebelumnya ("Mekanisme implementasi CMOS dan TTL langkah demi langkah") dan subbab berikutnya ("Pertanyaan terbuka terkait implementasi CMOS dan TTL") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme implementasi CMOS dan TTL langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, implementasi CMOS dan TTL kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait implementasi CMOS dan TTL", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Elektronika, Semikonduktor, dan Mikroelektronika, subbab ini menempati simpul yang menghubungkan studi kasus: implementasi CMOS dan TTL pada sistem nyata dengan pakem tabel kebenaran mendahului penyederhanaan rangkaian; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada implementasi CMOS dan TTL, kekeliruan khas pembaca adalah tertukar antara implementasi CMOS dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>D. Pertanyaan terbuka terkait implementasi CMOS dan TTL</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan implementasi CMOS dan TTL secara tepat dalam rangkaian studi kasus: implementasi CMOS dan TTL pada sistem nyata. Pada akhir subbab, pembaca sanggup membedakan implementasi CMOS dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam studi kasus: implementasi CMOS dan TTL pada sistem nyata.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait implementasi CMOS dalam studi kasus: implementasi CMOS dan TTL pada sistem nyata</li>
    <li>Kerangka: encoder dan decoder saling berkebalikan fungsi; kerangka kerja terkait: flip-flop menyimpan satu bit; register dan counter dibangun darinya</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah implementasi CMOS dan TTL, dibaca persis dalam pakem kelompok Elektronika Digital dan Sistem Logika: multiplexer memilih satu dari banyak masukan. Pembaca dikenalkan pada kosakata pokoknya — implementasi CMOS — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di studi kasus: implementasi CMOS dan TTL pada sistem nyata, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: hukum De Morgan menukar AND-OR lewat inversi. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks implementasi CMOS dan TTL.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada implementasi CMOS dan TTL, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang studi kasus: implementasi CMOS dan TTL pada sistem nyata yang memuat implementasi CMOS: diketahui dan ditanyakan ditulis lebih dulu, pakem peta Karnaugh menyederhanakan ekspresi Boolean diterapkan pada implementasi CMOS dan TTL baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada implementasi CMOS diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada implementasi CMOS dan TTL, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam studi kasus: implementasi CMOS dan TTL pada sistem nyata. Ruang subbab sebelumnya ("Penerapan implementasi CMOS dan TTL pada kasus nyata") dan subbab berikutnya ("Sejarah singkat pemahaman tentang implementasi CMOS dan TTL") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan implementasi CMOS dan TTL pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, implementasi CMOS dan TTL kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang implementasi CMOS dan TTL", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Elektronika, Semikonduktor, dan Mikroelektronika, pokok ini bertumpu pada pakem encoder dan decoder saling berkebalikan fungsi dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>E. Sejarah singkat pemahaman tentang implementasi CMOS dan TTL</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan implementasi CMOS dan TTL secara tepat dalam rangkaian studi kasus: implementasi CMOS dan TTL pada sistem nyata. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok implementasi CMOS tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang implementasi CMOS dalam studi kasus: implementasi CMOS dan TTL pada sistem nyata</li>
    <li>Kerangka: NAND dan NOR adalah gerbang universal; dimensi hitung terkait: encoder dan decoder saling berkebalikan fungsi</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah implementasi CMOS dan TTL, dibaca persis dalam pakem kelompok Elektronika Digital dan Sistem Logika: NAND dan NOR adalah gerbang universal. Pembaca dikenalkan pada kosakata pokoknya — implementasi CMOS — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di studi kasus: implementasi CMOS dan TTL pada sistem nyata, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: peta Karnaugh menyederhanakan ekspresi Boolean. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks implementasi CMOS dan TTL.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada implementasi CMOS dan TTL, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang studi kasus: implementasi CMOS dan TTL pada sistem nyata yang memuat implementasi CMOS: diketahui dan ditanyakan ditulis lebih dulu, pakem encoder dan decoder saling berkebalikan fungsi diterapkan pada implementasi CMOS dan TTL baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada implementasi CMOS diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada implementasi CMOS dan TTL, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam studi kasus: implementasi CMOS dan TTL pada sistem nyata. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait implementasi CMOS dan TTL") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan implementasi CMOS dan TTL") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait implementasi CMOS dan TTL" sebagai bekal masuk; tanpa bekal itu, implementasi CMOS dan TTL kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan implementasi CMOS dan TTL", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Elektronika, Semikonduktor, dan Mikroelektronika, pokok ini bertumpu pada pakem hukum De Morgan menukar AND-OR lewat inversi dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>F. Teknik pengukuran yang terkait dengan implementasi CMOS dan TTL</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan implementasi CMOS dan TTL secara tepat dalam rangkaian studi kasus: implementasi CMOS dan TTL pada sistem nyata. Pada akhir subbab, pembaca sanggup membedakan implementasi CMOS dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam studi kasus: implementasi CMOS dan TTL pada sistem nyata.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan implementasi CMOS dalam studi kasus: implementasi CMOS dan TTL pada sistem nyata</li>
    <li>Kerangka: flip-flop menyimpan satu bit; register dan counter dibangun darinya; kerangka kerja terkait: hukum De Morgan menukar AND-OR lewat inversi</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: implementasi CMOS dan TTL dipahami mengikuti pakem kelompok Elektronika Digital dan Sistem Logika — multiplexer memilih satu dari banyak masukan. Unsur istilah yang menyusunnya (implementasi CMOS) diurai lebih dulu, sebab kekeliruan pada studi kasus: implementasi CMOS dan TTL pada sistem nyata umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada implementasi CMOS dan TTL bertumpu pada pakem kelompok ini: encoder dan decoder saling berkebalikan fungsi. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal implementasi CMOS dan TTL dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi studi kasus: implementasi CMOS dan TTL pada sistem nyata diambil kasus yang memuat implementasi CMOS, lalu implementasi CMOS dan TTL dikerjakan mengikuti pakem tabel kebenaran mendahului penyederhanaan rangkaian sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data implementasi CMOS dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga implementasi CMOS dan TTL harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini studi kasus: implementasi CMOS dan TTL pada sistem nyata dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang implementasi CMOS dan TTL") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang implementasi CMOS dan TTL" sebagai bekal masuk; tanpa bekal itu, implementasi CMOS dan TTL kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal studi kasus: implementasi CMOS dan TTL pada sistem nyata untuk dipakai pada bab berikutnya, "XOR untuk parity". Dalam susunan cabang Elektronika, Semikonduktor, dan Mikroelektronika, subbab ini menempati simpul yang menghubungkan studi kasus: implementasi CMOS dan TTL pada sistem nyata dengan pakem peta Karnaugh menyederhanakan ekspresi Boolean; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada implementasi CMOS dan TTL, kekeliruan khas pembaca adalah tertukar antara implementasi CMOS dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 10: XOR untuk parity</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Gerbang Logika Dasar: NAND sebagai Gerbang Universal" (Bidang Kelistrikan, cabang Elektronika, Semikonduktor, dan Mikroelektronika, kelompok Elektronika Digital dan Sistem Logika). Isi bab bergerak melalui pengertian XOR untuk parity dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar XOR untuk parity; Mekanisme XOR untuk parity langkah demi langkah; Bukti, data, dan contoh pendukung XOR untuk parity. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan XOR untuk parity sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian XOR untuk parity dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan XOR untuk parity secara tepat dalam rangkaian XOR untuk parity. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil XOR untuk parity dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian XOR untuk parity dalam XOR untuk parity</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: hukum De Morgan menukar AND-OR lewat inversi; dimensi hitung terkait: encoder dan decoder saling berkebalikan fungsi</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: XOR untuk parity dipahami mengikuti pakem kelompok Elektronika Digital dan Sistem Logika — flip-flop menyimpan satu bit; register dan counter dibangun darinya. Unsur istilah yang menyusunnya (XOR untuk parity) diurai lebih dulu, sebab kekeliruan pada XOR untuk parity umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada XOR untuk parity bertumpu pada pakem kelompok ini: multiplexer memilih satu dari banyak masukan. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal XOR untuk parity dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi XOR untuk parity diambil kasus yang memuat XOR untuk parity, lalu XOR untuk parity dikerjakan mengikuti pakem encoder dan decoder saling berkebalikan fungsi sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data XOR untuk parity dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga XOR untuk parity harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam XOR untuk parity. Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar XOR untuk parity") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, XOR untuk parity meletakkan bekal bagi seluruh rangkaian XOR untuk parity. Ke depan, hasilnya diteruskan ke "Besaran penentu dan hubungan dasar XOR untuk parity", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Elektronika, Semikonduktor, dan Mikroelektronika, subbab ini menempati simpul yang menghubungkan XOR untuk parity dengan pakem hukum De Morgan menukar AND-OR lewat inversi; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar XOR untuk parity</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan XOR untuk parity secara tepat dalam rangkaian XOR untuk parity. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai XOR untuk parity — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam XOR untuk parity</li>
    <li>Pokok hubungan dasar XOR untuk parity pada subbab ini</li>
    <li>Kerangka: flip-flop menyimpan satu bit; register dan counter dibangun darinya; kerangka kerja terkait: tabel kebenaran mendahului penyederhanaan rangkaian</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: XOR untuk parity dipahami mengikuti pakem kelompok Elektronika Digital dan Sistem Logika — flip-flop menyimpan satu bit; register dan counter dibangun darinya. Pembaca dikenalkan pada kosakata pokoknya — XOR untuk parity — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di XOR untuk parity, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada XOR untuk parity bertumpu pada pakem kelompok ini: NAND dan NOR adalah gerbang universal. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal XOR untuk parity dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi XOR untuk parity diambil kasus yang memuat XOR untuk parity, lalu XOR untuk parity dikerjakan mengikuti pakem encoder dan decoder saling berkebalikan fungsi sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data XOR untuk parity dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga XOR untuk parity harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam XOR untuk parity. Ruang subbab sebelumnya ("Pengertian XOR untuk parity dan kedudukannya dalam bab ini") dan subbab berikutnya ("Mekanisme XOR untuk parity langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian XOR untuk parity dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, XOR untuk parity kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Mekanisme XOR untuk parity langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Elektronika, Semikonduktor, dan Mikroelektronika, subbab ini menempati simpul yang menghubungkan XOR untuk parity dengan pakem tabel kebenaran mendahului penyederhanaan rangkaian; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada XOR untuk parity, kekeliruan khas pembaca adalah tertukar antara XOR untuk parity dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>C. Mekanisme XOR untuk parity langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan XOR untuk parity secara tepat dalam rangkaian XOR untuk parity. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil XOR untuk parity dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme XOR untuk parity langkah demi langkah dalam XOR untuk parity</li>
    <li>Kerangka: flip-flop menyimpan satu bit; register dan counter dibangun darinya; kerangka kerja terkait: NAND dan NOR adalah gerbang universal</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: XOR untuk parity dipahami mengikuti pakem kelompok Elektronika Digital dan Sistem Logika — encoder dan decoder saling berkebalikan fungsi. Istilah penyusunnya — XOR untuk parity — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam XOR untuk parity. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada XOR untuk parity bertumpu pada pakem kelompok ini: tabel kebenaran mendahului penyederhanaan rangkaian. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal XOR untuk parity dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi XOR untuk parity diambil kasus yang memuat XOR untuk parity, lalu XOR untuk parity dikerjakan mengikuti pakem peta Karnaugh menyederhanakan ekspresi Boolean sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data XOR untuk parity dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga XOR untuk parity harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam XOR untuk parity. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar XOR untuk parity") dan subbab berikutnya ("Bukti, data, dan contoh pendukung XOR untuk parity") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar XOR untuk parity" sebagai bekal masuk; tanpa bekal itu, XOR untuk parity kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung XOR untuk parity", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Elektronika, Semikonduktor, dan Mikroelektronika, subbab ini menempati simpul yang menghubungkan XOR untuk parity dengan pakem multiplexer memilih satu dari banyak masukan; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada XOR untuk parity, kekeliruan khas pembaca adalah tertukar antara XOR untuk parity dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>D. Bukti, data, dan contoh pendukung XOR untuk parity</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan XOR untuk parity secara tepat dalam rangkaian XOR untuk parity. Pada akhir subbab, pembaca sanggup membedakan XOR untuk parity dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam XOR untuk parity.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam XOR untuk parity</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung XOR untuk parity pada subbab ini</li>
    <li>Kerangka: encoder dan decoder saling berkebalikan fungsi; dimensi hitung terkait: multiplexer memilih satu dari banyak masukan</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: XOR untuk parity dipahami mengikuti pakem kelompok Elektronika Digital dan Sistem Logika — hukum De Morgan menukar AND-OR lewat inversi. Istilah penyusunnya — XOR untuk parity — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam XOR untuk parity. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada XOR untuk parity bertumpu pada pakem kelompok ini: NAND dan NOR adalah gerbang universal. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal XOR untuk parity dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi XOR untuk parity diambil kasus yang memuat XOR untuk parity, lalu XOR untuk parity dikerjakan mengikuti pakem tabel kebenaran mendahului penyederhanaan rangkaian sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data XOR untuk parity dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga XOR untuk parity harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini XOR untuk parity dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Mekanisme XOR untuk parity langkah demi langkah") dan subbab berikutnya ("Batas keabsahan dan kegagalan model XOR untuk parity") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme XOR untuk parity langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, XOR untuk parity kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model XOR untuk parity", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Elektronika, Semikonduktor, dan Mikroelektronika, subbab ini menempati simpul yang menghubungkan XOR untuk parity dengan pakem multiplexer memilih satu dari banyak masukan; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>E. Batas keabsahan dan kegagalan model XOR untuk parity</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan XOR untuk parity secara tepat dalam rangkaian XOR untuk parity. Pada akhir subbab, pembaca sanggup membedakan XOR untuk parity dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam XOR untuk parity.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam XOR untuk parity</li>
    <li>Pokok kegagalan model XOR untuk parity pada subbab ini</li>
    <li>Kerangka: multiplexer memilih satu dari banyak masukan; dimensi hitung terkait: hukum De Morgan menukar AND-OR lewat inversi</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah XOR untuk parity, dibaca persis dalam pakem kelompok Elektronika Digital dan Sistem Logika: hukum De Morgan menukar AND-OR lewat inversi. Istilah penyusunnya — XOR untuk parity — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam XOR untuk parity. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: NAND dan NOR adalah gerbang universal. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks XOR untuk parity.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada XOR untuk parity, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang XOR untuk parity yang memuat XOR untuk parity: diketahui dan ditanyakan ditulis lebih dulu, pakem tabel kebenaran mendahului penyederhanaan rangkaian diterapkan pada XOR untuk parity baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada XOR untuk parity diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada XOR untuk parity, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam XOR untuk parity. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung XOR untuk parity") dan subbab berikutnya ("Pertanyaan terbuka terkait XOR untuk parity") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung XOR untuk parity" sebagai bekal masuk; tanpa bekal itu, XOR untuk parity kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait XOR untuk parity", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Elektronika, Semikonduktor, dan Mikroelektronika, pokok ini bertumpu pada pakem peta Karnaugh menyederhanakan ekspresi Boolean dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>F. Pertanyaan terbuka terkait XOR untuk parity</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan XOR untuk parity secara tepat dalam rangkaian XOR untuk parity. Pada akhir subbab, pembaca sanggup membedakan XOR untuk parity dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam XOR untuk parity.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait XOR untuk parity dalam XOR untuk parity</li>
    <li>Kerangka: encoder dan decoder saling berkebalikan fungsi; dimensi hitung terkait: multiplexer memilih satu dari banyak masukan</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: XOR untuk parity dipahami mengikuti pakem kelompok Elektronika Digital dan Sistem Logika — tabel kebenaran mendahului penyederhanaan rangkaian. Unsur istilah yang menyusunnya (XOR untuk parity) diurai lebih dulu, sebab kekeliruan pada XOR untuk parity umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada XOR untuk parity bertumpu pada pakem kelompok ini: encoder dan decoder saling berkebalikan fungsi. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal XOR untuk parity dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi XOR untuk parity diambil kasus yang memuat XOR untuk parity, lalu XOR untuk parity dikerjakan mengikuti pakem multiplexer memilih satu dari banyak masukan sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data XOR untuk parity dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga XOR untuk parity harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam XOR untuk parity. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model XOR untuk parity") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam XOR untuk parity") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model XOR untuk parity" sebagai bekal masuk; tanpa bekal itu, XOR untuk parity kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam XOR untuk parity", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Elektronika, Semikonduktor, dan Mikroelektronika, subbab ini menempati simpul yang menghubungkan XOR untuk parity dengan pakem flip-flop menyimpan satu bit; register dan counter dibangun darinya; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>G. Perbandingan dengan pendekatan lain dalam XOR untuk parity</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan XOR untuk parity secara tepat dalam rangkaian XOR untuk parity. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok XOR untuk parity tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam XOR untuk parity dalam XOR untuk parity</li>
    <li>Kerangka: multiplexer memilih satu dari banyak masukan; dimensi hitung terkait: NAND dan NOR adalah gerbang universal</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti XOR untuk parity sebagaimana dirumuskan pakem kelompok Elektronika Digital dan Sistem Logika: hukum De Morgan menukar AND-OR lewat inversi. Unsur istilah yang menyusunnya (XOR untuk parity) diurai lebih dulu, sebab kekeliruan pada XOR untuk parity umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur XOR untuk parity diringkas oleh pakem kelompok berikut: multiplexer memilih satu dari banyak masukan. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi XOR untuk parity pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus XOR untuk parity dari awal sampai akhir: rumusan soal, penerapan pakem peta Karnaugh menyederhanakan ekspresi Boolean pada XOR untuk parity, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data XOR untuk parity yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang XOR untuk parity dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini XOR untuk parity dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait XOR untuk parity") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait XOR untuk parity" sebagai bekal masuk; tanpa bekal itu, XOR untuk parity kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal XOR untuk parity untuk dipakai pada bab berikutnya, "Besaran dan hubungan kunci pada universal gate (NAND/NOR)". Kedudukan subbab ini pada cabang Elektronika, Semikonduktor, dan Mikroelektronika ditopang oleh pakem tabel kebenaran mendahului penyederhanaan rangkaian; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil XOR untuk parity sebagai bahan mentahnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 11: Besaran dan hubungan kunci pada universal gate (NAND/NOR)</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Gerbang Logika Dasar: NAND sebagai Gerbang Universal" (Bidang Kelistrikan, cabang Elektronika, Semikonduktor, dan Mikroelektronika, kelompok Elektronika Digital dan Sistem Logika). Isi bab bergerak melalui pengertian universal gate (NAND/NOR) dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar universal gate (NAND/NOR); Bukti, data, dan contoh pendukung universal gate (NAND/NOR); Salah tafsir yang lazim mengenai universal gate (NAND/NOR). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan besaran dan hubungan kunci pada universal gate (NAND/NOR) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian universal gate (NAND/NOR) dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan universal gate (NAND/NOR) secara tepat dalam rangkaian besaran dan hubungan kunci pada universal gate (NAND/NOR). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil universal gate (NAND/NOR) dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian universal gate (NAND/NOR) dalam besaran dan hubungan kunci pada universal gate (NAND/NOR)</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: hukum De Morgan menukar AND-OR lewat inversi; kerangka kerja terkait: multiplexer memilih satu dari banyak masukan</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: universal gate (NAND/NOR) dipahami mengikuti pakem kelompok Elektronika Digital dan Sistem Logika — NAND dan NOR adalah gerbang universal. Istilah penyusunnya — universal gate (NAND/NOR) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam besaran dan hubungan kunci pada universal gate (NAND/NOR). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada universal gate (NAND/NOR) bertumpu pada pakem kelompok ini: multiplexer memilih satu dari banyak masukan. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal universal gate (NAND/NOR) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi besaran dan hubungan kunci pada universal gate (NAND/NOR) diambil kasus yang memuat universal gate (NAND/NOR), lalu universal gate (NAND/NOR) dikerjakan mengikuti pakem peta Karnaugh menyederhanakan ekspresi Boolean sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data universal gate (NAND/NOR) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga universal gate (NAND/NOR) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini besaran dan hubungan kunci pada universal gate (NAND/NOR) dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar universal gate (NAND/NOR)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, universal gate (NAND/NOR) meletakkan bekal bagi seluruh rangkaian besaran dan hubungan kunci pada universal gate (NAND/NOR). Ke depan, hasilnya diteruskan ke "Besaran penentu dan hubungan dasar universal gate (NAND/NOR)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Elektronika, Semikonduktor, dan Mikroelektronika, subbab ini menempati simpul yang menghubungkan besaran dan hubungan kunci pada universal gate (NAND/NOR) dengan pakem flip-flop menyimpan satu bit; register dan counter dibangun darinya; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar universal gate (NAND/NOR)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan universal gate (NAND/NOR) secara tepat dalam rangkaian besaran dan hubungan kunci pada universal gate (NAND/NOR). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil universal gate (NAND/NOR) dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam besaran dan hubungan kunci pada universal gate (NAND/NOR)</li>
    <li>Pokok hubungan dasar universal gate (NAND/NOR) pada subbab ini</li>
    <li>Kerangka: tabel kebenaran mendahului penyederhanaan rangkaian; kerangka kerja terkait: NAND dan NOR adalah gerbang universal</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: universal gate (NAND/NOR) dipahami mengikuti pakem kelompok Elektronika Digital dan Sistem Logika — NAND dan NOR adalah gerbang universal. Unsur istilah yang menyusunnya (universal gate (NAND/NOR)) diurai lebih dulu, sebab kekeliruan pada besaran dan hubungan kunci pada universal gate (NAND/NOR) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada universal gate (NAND/NOR) bertumpu pada pakem kelompok ini: hukum De Morgan menukar AND-OR lewat inversi. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal universal gate (NAND/NOR) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi besaran dan hubungan kunci pada universal gate (NAND/NOR) diambil kasus yang memuat universal gate (NAND/NOR), lalu universal gate (NAND/NOR) dikerjakan mengikuti pakem tabel kebenaran mendahului penyederhanaan rangkaian sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data universal gate (NAND/NOR) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga universal gate (NAND/NOR) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam besaran dan hubungan kunci pada universal gate (NAND/NOR). Ruang subbab sebelumnya ("Pengertian universal gate (NAND/NOR) dan kedudukannya dalam bab ini") dan subbab berikutnya ("Bukti, data, dan contoh pendukung universal gate (NAND/NOR)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian universal gate (NAND/NOR) dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, universal gate (NAND/NOR) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung universal gate (NAND/NOR)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Elektronika, Semikonduktor, dan Mikroelektronika, subbab ini menempati simpul yang menghubungkan besaran dan hubungan kunci pada universal gate (NAND/NOR) dengan pakem encoder dan decoder saling berkebalikan fungsi; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada universal gate (NAND/NOR), kekeliruan khas pembaca adalah tertukar antara universal gate (NAND/NOR) dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>C. Bukti, data, dan contoh pendukung universal gate (NAND/NOR)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan universal gate (NAND/NOR) secara tepat dalam rangkaian besaran dan hubungan kunci pada universal gate (NAND/NOR). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok universal gate (NAND/NOR) tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam besaran dan hubungan kunci pada universal gate (NAND/NOR)</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung universal gate (NAND/NOR) pada subbab ini</li>
    <li>Kerangka: multiplexer memilih satu dari banyak masukan; dimensi hitung terkait: tabel kebenaran mendahului penyederhanaan rangkaian</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti universal gate (NAND/NOR) sebagaimana dirumuskan pakem kelompok Elektronika Digital dan Sistem Logika: NAND dan NOR adalah gerbang universal. Istilah penyusunnya — universal gate (NAND/NOR) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam besaran dan hubungan kunci pada universal gate (NAND/NOR). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur universal gate (NAND/NOR) diringkas oleh pakem kelompok berikut: tabel kebenaran mendahului penyederhanaan rangkaian. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi universal gate (NAND/NOR) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus universal gate (NAND/NOR) dari awal sampai akhir: rumusan soal, penerapan pakem encoder dan decoder saling berkebalikan fungsi pada universal gate (NAND/NOR), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data universal gate (NAND/NOR) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang universal gate (NAND/NOR) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini besaran dan hubungan kunci pada universal gate (NAND/NOR) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar universal gate (NAND/NOR)") dan subbab berikutnya ("Salah tafsir yang lazim mengenai universal gate (NAND/NOR)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar universal gate (NAND/NOR)" sebagai bekal masuk; tanpa bekal itu, universal gate (NAND/NOR) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai universal gate (NAND/NOR)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Elektronika, Semikonduktor, dan Mikroelektronika ditopang oleh pakem multiplexer memilih satu dari banyak masukan; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil universal gate (NAND/NOR) sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>D. Salah tafsir yang lazim mengenai universal gate (NAND/NOR)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan universal gate (NAND/NOR) secara tepat dalam rangkaian besaran dan hubungan kunci pada universal gate (NAND/NOR). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai universal gate (NAND/NOR) — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai universal gate (NAND/NOR) dalam besaran dan hubungan kunci pada universal gate (NAND/NOR)</li>
    <li>Kerangka: encoder dan decoder saling berkebalikan fungsi; dimensi hitung terkait: multiplexer memilih satu dari banyak masukan</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah universal gate (NAND/NOR), dibaca persis dalam pakem kelompok Elektronika Digital dan Sistem Logika: NAND dan NOR adalah gerbang universal. Unsur istilah yang menyusunnya (universal gate (NAND/NOR)) diurai lebih dulu, sebab kekeliruan pada besaran dan hubungan kunci pada universal gate (NAND/NOR) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: flip-flop menyimpan satu bit; register dan counter dibangun darinya. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks universal gate (NAND/NOR).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada universal gate (NAND/NOR), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang besaran dan hubungan kunci pada universal gate (NAND/NOR) yang memuat universal gate (NAND/NOR): diketahui dan ditanyakan ditulis lebih dulu, pakem hukum De Morgan menukar AND-OR lewat inversi diterapkan pada universal gate (NAND/NOR) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada universal gate (NAND/NOR) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada universal gate (NAND/NOR), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam besaran dan hubungan kunci pada universal gate (NAND/NOR). Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung universal gate (NAND/NOR)") dan subbab berikutnya ("Pertanyaan terbuka terkait universal gate (NAND/NOR)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung universal gate (NAND/NOR)" sebagai bekal masuk; tanpa bekal itu, universal gate (NAND/NOR) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait universal gate (NAND/NOR)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Elektronika, Semikonduktor, dan Mikroelektronika, pokok ini bertumpu pada pakem peta Karnaugh menyederhanakan ekspresi Boolean dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada universal gate (NAND/NOR) ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (flip-flop menyimpan satu bit; register dan counter dibangun darinya); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>E. Pertanyaan terbuka terkait universal gate (NAND/NOR)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan universal gate (NAND/NOR) secara tepat dalam rangkaian besaran dan hubungan kunci pada universal gate (NAND/NOR). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil universal gate (NAND/NOR) dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait universal gate (NAND/NOR) dalam besaran dan hubungan kunci pada universal gate (NAND/NOR)</li>
    <li>Kerangka: multiplexer memilih satu dari banyak masukan; dimensi hitung terkait: NAND dan NOR adalah gerbang universal</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti universal gate (NAND/NOR) sebagaimana dirumuskan pakem kelompok Elektronika Digital dan Sistem Logika: NAND dan NOR adalah gerbang universal. Istilah penyusunnya — universal gate (NAND/NOR) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam besaran dan hubungan kunci pada universal gate (NAND/NOR). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur universal gate (NAND/NOR) diringkas oleh pakem kelompok berikut: hukum De Morgan menukar AND-OR lewat inversi. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi universal gate (NAND/NOR) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus universal gate (NAND/NOR) dari awal sampai akhir: rumusan soal, penerapan pakem flip-flop menyimpan satu bit; register dan counter dibangun darinya pada universal gate (NAND/NOR), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data universal gate (NAND/NOR) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang universal gate (NAND/NOR) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam besaran dan hubungan kunci pada universal gate (NAND/NOR). Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai universal gate (NAND/NOR)") dan subbab berikutnya ("Sejarah singkat pemahaman tentang universal gate (NAND/NOR)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai universal gate (NAND/NOR)" sebagai bekal masuk; tanpa bekal itu, universal gate (NAND/NOR) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang universal gate (NAND/NOR)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Elektronika, Semikonduktor, dan Mikroelektronika ditopang oleh pakem peta Karnaugh menyederhanakan ekspresi Boolean; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil universal gate (NAND/NOR) sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>F. Sejarah singkat pemahaman tentang universal gate (NAND/NOR)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan universal gate (NAND/NOR) secara tepat dalam rangkaian besaran dan hubungan kunci pada universal gate (NAND/NOR). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil universal gate (NAND/NOR) dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang universal gate (NAND/NOR) dalam besaran dan hubungan kunci pada universal gate (NAND/NOR)</li>
    <li>Kerangka: tabel kebenaran mendahului penyederhanaan rangkaian; dimensi hitung terkait: NAND dan NOR adalah gerbang universal</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah universal gate (NAND/NOR), dibaca persis dalam pakem kelompok Elektronika Digital dan Sistem Logika: NAND dan NOR adalah gerbang universal. Unsur istilah yang menyusunnya (universal gate (NAND/NOR)) diurai lebih dulu, sebab kekeliruan pada besaran dan hubungan kunci pada universal gate (NAND/NOR) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: tabel kebenaran mendahului penyederhanaan rangkaian. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks universal gate (NAND/NOR).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada universal gate (NAND/NOR), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang besaran dan hubungan kunci pada universal gate (NAND/NOR) yang memuat universal gate (NAND/NOR): diketahui dan ditanyakan ditulis lebih dulu, pakem flip-flop menyimpan satu bit; register dan counter dibangun darinya diterapkan pada universal gate (NAND/NOR) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada universal gate (NAND/NOR) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada universal gate (NAND/NOR), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam besaran dan hubungan kunci pada universal gate (NAND/NOR). Ruang subbab sebelumnya ("Pertanyaan terbuka terkait universal gate (NAND/NOR)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait universal gate (NAND/NOR)" sebagai bekal masuk; tanpa bekal itu, universal gate (NAND/NOR) kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal besaran dan hubungan kunci pada universal gate (NAND/NOR) untuk dipakai pada bab berikutnya, "Studi kasus: tabel kebenaran pada sistem nyata". Pada peta cabang Elektronika, Semikonduktor, dan Mikroelektronika, pokok ini bertumpu pada pakem encoder dan decoder saling berkebalikan fungsi dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 12: Studi kasus: tabel kebenaran pada sistem nyata</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Gerbang Logika Dasar: NAND sebagai Gerbang Universal" (Bidang Kelistrikan, cabang Elektronika, Semikonduktor, dan Mikroelektronika, kelompok Elektronika Digital dan Sistem Logika). Isi bab bergerak melalui mekanisme tabel kebenaran langkah demi langkah; Bukti, data, dan contoh pendukung tabel kebenaran; Penerapan tabel kebenaran pada kasus nyata; Batas keabsahan dan kegagalan model tabel kebenaran. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan studi kasus: tabel kebenaran pada sistem nyata sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Mekanisme tabel kebenaran langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan tabel kebenaran secara tepat dalam rangkaian studi kasus: tabel kebenaran pada sistem nyata. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai tabel kebenaran — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme tabel kebenaran langkah demi langkah dalam studi kasus: tabel kebenaran pada sistem nyata</li>
    <li>Kerangka: tabel kebenaran mendahului penyederhanaan rangkaian; kerangka kerja terkait: NAND dan NOR adalah gerbang universal</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: tabel kebenaran dipahami mengikuti pakem kelompok Elektronika Digital dan Sistem Logika — tabel kebenaran mendahului penyederhanaan rangkaian. Unsur istilah yang menyusunnya (tabel kebenaran) diurai lebih dulu, sebab kekeliruan pada studi kasus: tabel kebenaran pada sistem nyata umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada tabel kebenaran bertumpu pada pakem kelompok ini: peta Karnaugh menyederhanakan ekspresi Boolean. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal tabel kebenaran dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi studi kasus: tabel kebenaran pada sistem nyata diambil kasus yang memuat tabel kebenaran, lalu tabel kebenaran dikerjakan mengikuti pakem flip-flop menyimpan satu bit; register dan counter dibangun darinya sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data tabel kebenaran dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga tabel kebenaran harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam studi kasus: tabel kebenaran pada sistem nyata. Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung tabel kebenaran") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, tabel kebenaran meletakkan bekal bagi seluruh rangkaian studi kasus: tabel kebenaran pada sistem nyata. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung tabel kebenaran", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Elektronika, Semikonduktor, dan Mikroelektronika, subbab ini menempati simpul yang menghubungkan studi kasus: tabel kebenaran pada sistem nyata dengan pakem hukum De Morgan menukar AND-OR lewat inversi; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada tabel kebenaran, kekeliruan khas pembaca adalah tertukar antara tabel kebenaran dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung tabel kebenaran</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan tabel kebenaran secara tepat dalam rangkaian studi kasus: tabel kebenaran pada sistem nyata. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai tabel kebenaran — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam studi kasus: tabel kebenaran pada sistem nyata</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung tabel kebenaran pada subbab ini</li>
    <li>Kerangka: tabel kebenaran mendahului penyederhanaan rangkaian; kerangka kerja terkait: NAND dan NOR adalah gerbang universal</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah tabel kebenaran, dibaca persis dalam pakem kelompok Elektronika Digital dan Sistem Logika: tabel kebenaran mendahului penyederhanaan rangkaian. Unsur istilah yang menyusunnya (tabel kebenaran) diurai lebih dulu, sebab kekeliruan pada studi kasus: tabel kebenaran pada sistem nyata umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: NAND dan NOR adalah gerbang universal. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks tabel kebenaran.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada tabel kebenaran, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang studi kasus: tabel kebenaran pada sistem nyata yang memuat tabel kebenaran: diketahui dan ditanyakan ditulis lebih dulu, pakem flip-flop menyimpan satu bit; register dan counter dibangun darinya diterapkan pada tabel kebenaran baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada tabel kebenaran diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada tabel kebenaran, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam studi kasus: tabel kebenaran pada sistem nyata. Ruang subbab sebelumnya ("Mekanisme tabel kebenaran langkah demi langkah") dan subbab berikutnya ("Penerapan tabel kebenaran pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme tabel kebenaran langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, tabel kebenaran kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan tabel kebenaran pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Elektronika, Semikonduktor, dan Mikroelektronika, pokok ini bertumpu pada pakem multiplexer memilih satu dari banyak masukan dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>C. Penerapan tabel kebenaran pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan tabel kebenaran secara tepat dalam rangkaian studi kasus: tabel kebenaran pada sistem nyata. Pada akhir subbab, pembaca sanggup membedakan tabel kebenaran dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam studi kasus: tabel kebenaran pada sistem nyata.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan tabel kebenaran pada kasus nyata dalam studi kasus: tabel kebenaran pada sistem nyata</li>
    <li>Kerangka: encoder dan decoder saling berkebalikan fungsi; dimensi hitung terkait: tabel kebenaran mendahului penyederhanaan rangkaian</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: tabel kebenaran dipahami mengikuti pakem kelompok Elektronika Digital dan Sistem Logika — tabel kebenaran mendahului penyederhanaan rangkaian. Pembaca dikenalkan pada kosakata pokoknya — tabel kebenaran — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di studi kasus: tabel kebenaran pada sistem nyata, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada tabel kebenaran bertumpu pada pakem kelompok ini: peta Karnaugh menyederhanakan ekspresi Boolean. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal tabel kebenaran dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi studi kasus: tabel kebenaran pada sistem nyata diambil kasus yang memuat tabel kebenaran, lalu tabel kebenaran dikerjakan mengikuti pakem NAND dan NOR adalah gerbang universal sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data tabel kebenaran dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga tabel kebenaran harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam studi kasus: tabel kebenaran pada sistem nyata. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung tabel kebenaran") dan subbab berikutnya ("Batas keabsahan dan kegagalan model tabel kebenaran") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung tabel kebenaran" sebagai bekal masuk; tanpa bekal itu, tabel kebenaran kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model tabel kebenaran", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Elektronika, Semikonduktor, dan Mikroelektronika, subbab ini menempati simpul yang menghubungkan studi kasus: tabel kebenaran pada sistem nyata dengan pakem encoder dan decoder saling berkebalikan fungsi; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada tabel kebenaran, kekeliruan khas pembaca adalah tertukar antara tabel kebenaran dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>D. Batas keabsahan dan kegagalan model tabel kebenaran</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan tabel kebenaran secara tepat dalam rangkaian studi kasus: tabel kebenaran pada sistem nyata. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok tabel kebenaran tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam studi kasus: tabel kebenaran pada sistem nyata</li>
    <li>Pokok kegagalan model tabel kebenaran pada subbab ini</li>
    <li>Kerangka: tabel kebenaran mendahului penyederhanaan rangkaian; kerangka kerja terkait: NAND dan NOR adalah gerbang universal</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah tabel kebenaran, dibaca persis dalam pakem kelompok Elektronika Digital dan Sistem Logika: tabel kebenaran mendahului penyederhanaan rangkaian. Pembaca dikenalkan pada kosakata pokoknya — tabel kebenaran — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di studi kasus: tabel kebenaran pada sistem nyata, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: peta Karnaugh menyederhanakan ekspresi Boolean. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks tabel kebenaran.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada tabel kebenaran, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang studi kasus: tabel kebenaran pada sistem nyata yang memuat tabel kebenaran: diketahui dan ditanyakan ditulis lebih dulu, pakem multiplexer memilih satu dari banyak masukan diterapkan pada tabel kebenaran baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada tabel kebenaran diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada tabel kebenaran, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini studi kasus: tabel kebenaran pada sistem nyata dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Penerapan tabel kebenaran pada kasus nyata") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam tabel kebenaran") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan tabel kebenaran pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, tabel kebenaran kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam tabel kebenaran", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Elektronika, Semikonduktor, dan Mikroelektronika, pokok ini bertumpu pada pakem encoder dan decoder saling berkebalikan fungsi dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>E. Perbandingan dengan pendekatan lain dalam tabel kebenaran</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan tabel kebenaran secara tepat dalam rangkaian studi kasus: tabel kebenaran pada sistem nyata. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok tabel kebenaran tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam tabel kebenaran dalam studi kasus: tabel kebenaran pada sistem nyata</li>
    <li>Kerangka: flip-flop menyimpan satu bit; register dan counter dibangun darinya; dimensi hitung terkait: hukum De Morgan menukar AND-OR lewat inversi</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah tabel kebenaran, dibaca persis dalam pakem kelompok Elektronika Digital dan Sistem Logika: tabel kebenaran mendahului penyederhanaan rangkaian. Unsur istilah yang menyusunnya (tabel kebenaran) diurai lebih dulu, sebab kekeliruan pada studi kasus: tabel kebenaran pada sistem nyata umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: encoder dan decoder saling berkebalikan fungsi. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks tabel kebenaran.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada tabel kebenaran, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang studi kasus: tabel kebenaran pada sistem nyata yang memuat tabel kebenaran: diketahui dan ditanyakan ditulis lebih dulu, pakem hukum De Morgan menukar AND-OR lewat inversi diterapkan pada tabel kebenaran baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada tabel kebenaran diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada tabel kebenaran, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini studi kasus: tabel kebenaran pada sistem nyata dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model tabel kebenaran") dan subbab berikutnya ("Sintesis sementara mengenai tabel kebenaran") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model tabel kebenaran" sebagai bekal masuk; tanpa bekal itu, tabel kebenaran kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai tabel kebenaran", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Elektronika, Semikonduktor, dan Mikroelektronika, pokok ini bertumpu pada pakem flip-flop menyimpan satu bit; register dan counter dibangun darinya dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>F. Sintesis sementara mengenai tabel kebenaran</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan tabel kebenaran secara tepat dalam rangkaian studi kasus: tabel kebenaran pada sistem nyata. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai tabel kebenaran — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai tabel kebenaran dalam studi kasus: tabel kebenaran pada sistem nyata</li>
    <li>Kerangka: tabel kebenaran mendahului penyederhanaan rangkaian; kerangka kerja terkait: flip-flop menyimpan satu bit; register dan counter dibangun darinya</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: tabel kebenaran dipahami mengikuti pakem kelompok Elektronika Digital dan Sistem Logika — tabel kebenaran mendahului penyederhanaan rangkaian. Pembaca dikenalkan pada kosakata pokoknya — tabel kebenaran — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di studi kasus: tabel kebenaran pada sistem nyata, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada tabel kebenaran bertumpu pada pakem kelompok ini: NAND dan NOR adalah gerbang universal. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal tabel kebenaran dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi studi kasus: tabel kebenaran pada sistem nyata diambil kasus yang memuat tabel kebenaran, lalu tabel kebenaran dikerjakan mengikuti pakem multiplexer memilih satu dari banyak masukan sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data tabel kebenaran dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga tabel kebenaran harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini studi kasus: tabel kebenaran pada sistem nyata dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam tabel kebenaran") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Perbandingan dengan pendekatan lain dalam tabel kebenaran" sebagai bekal masuk; tanpa bekal itu, tabel kebenaran kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal studi kasus: tabel kebenaran pada sistem nyata untuk dipakai pada bab berikutnya, "Contoh penerapan gagasan tabel kebenaran". Dalam susunan cabang Elektronika, Semikonduktor, dan Mikroelektronika, subbab ini menempati simpul yang menghubungkan studi kasus: tabel kebenaran pada sistem nyata dengan pakem encoder dan decoder saling berkebalikan fungsi; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 13: Contoh penerapan gagasan tabel kebenaran</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Gerbang Logika Dasar: NAND sebagai Gerbang Universal" (Bidang Kelistrikan, cabang Elektronika, Semikonduktor, dan Mikroelektronika, kelompok Elektronika Digital dan Sistem Logika). Isi bab bergerak melalui pengertian tabel kebenaran dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar tabel kebenaran; Mekanisme tabel kebenaran langkah demi langkah; Bukti, data, dan contoh pendukung tabel kebenaran. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan contoh penerapan gagasan tabel kebenaran sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian tabel kebenaran dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan tabel kebenaran secara tepat dalam rangkaian contoh penerapan gagasan tabel kebenaran. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil tabel kebenaran dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian tabel kebenaran dalam contoh penerapan gagasan tabel kebenaran</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: tabel kebenaran mendahului penyederhanaan rangkaian; dimensi hitung terkait: flip-flop menyimpan satu bit; register dan counter dibangun darinya</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: tabel kebenaran dipahami mengikuti pakem kelompok Elektronika Digital dan Sistem Logika — tabel kebenaran mendahului penyederhanaan rangkaian. Pembaca dikenalkan pada kosakata pokoknya — tabel kebenaran — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di contoh penerapan gagasan tabel kebenaran, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada tabel kebenaran bertumpu pada pakem kelompok ini: multiplexer memilih satu dari banyak masukan. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal tabel kebenaran dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi contoh penerapan gagasan tabel kebenaran diambil kasus yang memuat tabel kebenaran, lalu tabel kebenaran dikerjakan mengikuti pakem encoder dan decoder saling berkebalikan fungsi sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data tabel kebenaran dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga tabel kebenaran harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam contoh penerapan gagasan tabel kebenaran. Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar tabel kebenaran") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, tabel kebenaran meletakkan bekal bagi seluruh rangkaian contoh penerapan gagasan tabel kebenaran. Ke depan, hasilnya diteruskan ke "Besaran penentu dan hubungan dasar tabel kebenaran", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Elektronika, Semikonduktor, dan Mikroelektronika, subbab ini menempati simpul yang menghubungkan contoh penerapan gagasan tabel kebenaran dengan pakem peta Karnaugh menyederhanakan ekspresi Boolean; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar tabel kebenaran</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan tabel kebenaran secara tepat dalam rangkaian contoh penerapan gagasan tabel kebenaran. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai tabel kebenaran — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam contoh penerapan gagasan tabel kebenaran</li>
    <li>Pokok hubungan dasar tabel kebenaran pada subbab ini</li>
    <li>Kerangka: tabel kebenaran mendahului penyederhanaan rangkaian; dimensi hitung terkait: peta Karnaugh menyederhanakan ekspresi Boolean</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: tabel kebenaran dipahami mengikuti pakem kelompok Elektronika Digital dan Sistem Logika — tabel kebenaran mendahului penyederhanaan rangkaian. Unsur istilah yang menyusunnya (tabel kebenaran) diurai lebih dulu, sebab kekeliruan pada contoh penerapan gagasan tabel kebenaran umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada tabel kebenaran bertumpu pada pakem kelompok ini: multiplexer memilih satu dari banyak masukan. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal tabel kebenaran dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi contoh penerapan gagasan tabel kebenaran diambil kasus yang memuat tabel kebenaran, lalu tabel kebenaran dikerjakan mengikuti pakem hukum De Morgan menukar AND-OR lewat inversi sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data tabel kebenaran dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga tabel kebenaran harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam contoh penerapan gagasan tabel kebenaran. Ruang subbab sebelumnya ("Pengertian tabel kebenaran dan kedudukannya dalam bab ini") dan subbab berikutnya ("Mekanisme tabel kebenaran langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian tabel kebenaran dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, tabel kebenaran kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Mekanisme tabel kebenaran langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Elektronika, Semikonduktor, dan Mikroelektronika, subbab ini menempati simpul yang menghubungkan contoh penerapan gagasan tabel kebenaran dengan pakem peta Karnaugh menyederhanakan ekspresi Boolean; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada tabel kebenaran, kekeliruan khas pembaca adalah tertukar antara tabel kebenaran dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>C. Mekanisme tabel kebenaran langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan tabel kebenaran secara tepat dalam rangkaian contoh penerapan gagasan tabel kebenaran. Pada akhir subbab, pembaca sanggup membedakan tabel kebenaran dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam contoh penerapan gagasan tabel kebenaran.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme tabel kebenaran langkah demi langkah dalam contoh penerapan gagasan tabel kebenaran</li>
    <li>Kerangka: encoder dan decoder saling berkebalikan fungsi; kerangka kerja terkait: multiplexer memilih satu dari banyak masukan</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: tabel kebenaran dipahami mengikuti pakem kelompok Elektronika Digital dan Sistem Logika — tabel kebenaran mendahului penyederhanaan rangkaian. Istilah penyusunnya — tabel kebenaran — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam contoh penerapan gagasan tabel kebenaran. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada tabel kebenaran bertumpu pada pakem kelompok ini: hukum De Morgan menukar AND-OR lewat inversi. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal tabel kebenaran dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi contoh penerapan gagasan tabel kebenaran diambil kasus yang memuat tabel kebenaran, lalu tabel kebenaran dikerjakan mengikuti pakem encoder dan decoder saling berkebalikan fungsi sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data tabel kebenaran dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga tabel kebenaran harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam contoh penerapan gagasan tabel kebenaran. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar tabel kebenaran") dan subbab berikutnya ("Bukti, data, dan contoh pendukung tabel kebenaran") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar tabel kebenaran" sebagai bekal masuk; tanpa bekal itu, tabel kebenaran kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung tabel kebenaran", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Elektronika, Semikonduktor, dan Mikroelektronika, subbab ini menempati simpul yang menghubungkan contoh penerapan gagasan tabel kebenaran dengan pakem multiplexer memilih satu dari banyak masukan; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada tabel kebenaran, kekeliruan khas pembaca adalah tertukar antara tabel kebenaran dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>D. Bukti, data, dan contoh pendukung tabel kebenaran</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan tabel kebenaran secara tepat dalam rangkaian contoh penerapan gagasan tabel kebenaran. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok tabel kebenaran tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam contoh penerapan gagasan tabel kebenaran</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung tabel kebenaran pada subbab ini</li>
    <li>Kerangka: NAND dan NOR adalah gerbang universal; kerangka kerja terkait: encoder dan decoder saling berkebalikan fungsi</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti tabel kebenaran sebagaimana dirumuskan pakem kelompok Elektronika Digital dan Sistem Logika: tabel kebenaran mendahului penyederhanaan rangkaian. Unsur istilah yang menyusunnya (tabel kebenaran) diurai lebih dulu, sebab kekeliruan pada contoh penerapan gagasan tabel kebenaran umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur tabel kebenaran diringkas oleh pakem kelompok berikut: flip-flop menyimpan satu bit; register dan counter dibangun darinya. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi tabel kebenaran pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus tabel kebenaran dari awal sampai akhir: rumusan soal, penerapan pakem hukum De Morgan menukar AND-OR lewat inversi pada tabel kebenaran, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data tabel kebenaran yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang tabel kebenaran dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam contoh penerapan gagasan tabel kebenaran. Ruang subbab sebelumnya ("Mekanisme tabel kebenaran langkah demi langkah") dan subbab berikutnya ("Penerapan tabel kebenaran pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme tabel kebenaran langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, tabel kebenaran kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan tabel kebenaran pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Elektronika, Semikonduktor, dan Mikroelektronika ditopang oleh pakem peta Karnaugh menyederhanakan ekspresi Boolean; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil tabel kebenaran sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>E. Penerapan tabel kebenaran pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan tabel kebenaran secara tepat dalam rangkaian contoh penerapan gagasan tabel kebenaran. Pada akhir subbab, pembaca sanggup membedakan tabel kebenaran dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam contoh penerapan gagasan tabel kebenaran.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan tabel kebenaran pada kasus nyata dalam contoh penerapan gagasan tabel kebenaran</li>
    <li>Kerangka: peta Karnaugh menyederhanakan ekspresi Boolean; kerangka kerja terkait: multiplexer memilih satu dari banyak masukan</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah tabel kebenaran, dibaca persis dalam pakem kelompok Elektronika Digital dan Sistem Logika: tabel kebenaran mendahului penyederhanaan rangkaian. Pembaca dikenalkan pada kosakata pokoknya — tabel kebenaran — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di contoh penerapan gagasan tabel kebenaran, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: multiplexer memilih satu dari banyak masukan. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks tabel kebenaran.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada tabel kebenaran, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang contoh penerapan gagasan tabel kebenaran yang memuat tabel kebenaran: diketahui dan ditanyakan ditulis lebih dulu, pakem peta Karnaugh menyederhanakan ekspresi Boolean diterapkan pada tabel kebenaran baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada tabel kebenaran diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada tabel kebenaran, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam contoh penerapan gagasan tabel kebenaran. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung tabel kebenaran") dan subbab berikutnya ("Salah tafsir yang lazim mengenai tabel kebenaran") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung tabel kebenaran" sebagai bekal masuk; tanpa bekal itu, tabel kebenaran kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai tabel kebenaran", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Elektronika, Semikonduktor, dan Mikroelektronika, pokok ini bertumpu pada pakem encoder dan decoder saling berkebalikan fungsi dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada tabel kebenaran ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (multiplexer memilih satu dari banyak masukan); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>F. Salah tafsir yang lazim mengenai tabel kebenaran</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan tabel kebenaran secara tepat dalam rangkaian contoh penerapan gagasan tabel kebenaran. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai tabel kebenaran — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai tabel kebenaran dalam contoh penerapan gagasan tabel kebenaran</li>
    <li>Kerangka: multiplexer memilih satu dari banyak masukan; kerangka kerja terkait: peta Karnaugh menyederhanakan ekspresi Boolean</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti tabel kebenaran sebagaimana dirumuskan pakem kelompok Elektronika Digital dan Sistem Logika: tabel kebenaran mendahului penyederhanaan rangkaian. Pembaca dikenalkan pada kosakata pokoknya — tabel kebenaran — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di contoh penerapan gagasan tabel kebenaran, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur tabel kebenaran diringkas oleh pakem kelompok berikut: peta Karnaugh menyederhanakan ekspresi Boolean. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi tabel kebenaran pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus tabel kebenaran dari awal sampai akhir: rumusan soal, penerapan pakem NAND dan NOR adalah gerbang universal pada tabel kebenaran, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data tabel kebenaran yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang tabel kebenaran dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini contoh penerapan gagasan tabel kebenaran dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Penerapan tabel kebenaran pada kasus nyata") dan subbab berikutnya ("Sintesis sementara mengenai tabel kebenaran") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan tabel kebenaran pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, tabel kebenaran kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai tabel kebenaran", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Elektronika, Semikonduktor, dan Mikroelektronika ditopang oleh pakem hukum De Morgan menukar AND-OR lewat inversi; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil tabel kebenaran sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada tabel kebenaran rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam contoh penerapan gagasan tabel kebenaran. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem peta Karnaugh menyederhanakan ekspresi Boolean, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>G. Sintesis sementara mengenai tabel kebenaran</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan tabel kebenaran secara tepat dalam rangkaian contoh penerapan gagasan tabel kebenaran. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai tabel kebenaran — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai tabel kebenaran dalam contoh penerapan gagasan tabel kebenaran</li>
    <li>Kerangka: encoder dan decoder saling berkebalikan fungsi; dimensi hitung terkait: multiplexer memilih satu dari banyak masukan</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti tabel kebenaran sebagaimana dirumuskan pakem kelompok Elektronika Digital dan Sistem Logika: tabel kebenaran mendahului penyederhanaan rangkaian. Pembaca dikenalkan pada kosakata pokoknya — tabel kebenaran — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di contoh penerapan gagasan tabel kebenaran, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur tabel kebenaran diringkas oleh pakem kelompok berikut: peta Karnaugh menyederhanakan ekspresi Boolean. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi tabel kebenaran pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus tabel kebenaran dari awal sampai akhir: rumusan soal, penerapan pakem flip-flop menyimpan satu bit; register dan counter dibangun darinya pada tabel kebenaran, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data tabel kebenaran yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang tabel kebenaran dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini contoh penerapan gagasan tabel kebenaran dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai tabel kebenaran") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai tabel kebenaran" sebagai bekal masuk; tanpa bekal itu, tabel kebenaran kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal contoh penerapan gagasan tabel kebenaran untuk dipakai pada bab berikutnya, "Keterkaitan symbol logic dengan bahasan lain di buku ini". Kedudukan subbab ini pada cabang Elektronika, Semikonduktor, dan Mikroelektronika ditopang oleh pakem NAND dan NOR adalah gerbang universal; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil tabel kebenaran sebagai bahan mentahnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 14: Keterkaitan symbol logic dengan bahasan lain di buku ini</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Gerbang Logika Dasar: NAND sebagai Gerbang Universal" (Bidang Kelistrikan, cabang Elektronika, Semikonduktor, dan Mikroelektronika, kelompok Elektronika Digital dan Sistem Logika). Isi bab bergerak melalui mekanisme symbol logic langkah demi langkah; Penerapan symbol logic pada kasus nyata; Pertanyaan terbuka terkait symbol logic; Sejarah singkat pemahaman tentang symbol logic. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan keterkaitan symbol logic dengan bahasan lain di buku ini sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Mekanisme symbol logic langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan symbol logic secara tepat dalam rangkaian keterkaitan symbol logic dengan bahasan lain di buku ini. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil symbol logic dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme symbol logic langkah demi langkah dalam keterkaitan symbol logic dengan bahasan lain di buku ini</li>
    <li>Kerangka: hukum De Morgan menukar AND-OR lewat inversi; kerangka kerja terkait: encoder dan decoder saling berkebalikan fungsi</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah symbol logic, dibaca persis dalam pakem kelompok Elektronika Digital dan Sistem Logika: hukum De Morgan menukar AND-OR lewat inversi. Pembaca dikenalkan pada kosakata pokoknya — symbol logic — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di keterkaitan symbol logic dengan bahasan lain di buku ini, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: flip-flop menyimpan satu bit; register dan counter dibangun darinya. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks symbol logic.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada symbol logic, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang keterkaitan symbol logic dengan bahasan lain di buku ini yang memuat symbol logic: diketahui dan ditanyakan ditulis lebih dulu, pakem peta Karnaugh menyederhanakan ekspresi Boolean diterapkan pada symbol logic baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada symbol logic diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada symbol logic, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam keterkaitan symbol logic dengan bahasan lain di buku ini. Ruang subbab berikutnya ("Penerapan symbol logic pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, symbol logic meletakkan bekal bagi seluruh rangkaian keterkaitan symbol logic dengan bahasan lain di buku ini. Ke depan, hasilnya diteruskan ke "Penerapan symbol logic pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Elektronika, Semikonduktor, dan Mikroelektronika, pokok ini bertumpu pada pakem multiplexer memilih satu dari banyak masukan dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada symbol logic ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (flip-flop menyimpan satu bit; register dan counter dibangun darinya); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>B. Penerapan symbol logic pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan symbol logic secara tepat dalam rangkaian keterkaitan symbol logic dengan bahasan lain di buku ini. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok symbol logic tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan symbol logic pada kasus nyata dalam keterkaitan symbol logic dengan bahasan lain di buku ini</li>
    <li>Kerangka: multiplexer memilih satu dari banyak masukan; kerangka kerja terkait: NAND dan NOR adalah gerbang universal</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah symbol logic, dibaca persis dalam pakem kelompok Elektronika Digital dan Sistem Logika: encoder dan decoder saling berkebalikan fungsi. Pembaca dikenalkan pada kosakata pokoknya — symbol logic — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di keterkaitan symbol logic dengan bahasan lain di buku ini, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: multiplexer memilih satu dari banyak masukan. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks symbol logic.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada symbol logic, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang keterkaitan symbol logic dengan bahasan lain di buku ini yang memuat symbol logic: diketahui dan ditanyakan ditulis lebih dulu, pakem tabel kebenaran mendahului penyederhanaan rangkaian diterapkan pada symbol logic baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada symbol logic diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada symbol logic, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam keterkaitan symbol logic dengan bahasan lain di buku ini. Ruang subbab sebelumnya ("Mekanisme symbol logic langkah demi langkah") dan subbab berikutnya ("Pertanyaan terbuka terkait symbol logic") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme symbol logic langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, symbol logic kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait symbol logic", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Elektronika, Semikonduktor, dan Mikroelektronika, pokok ini bertumpu pada pakem flip-flop menyimpan satu bit; register dan counter dibangun darinya dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada symbol logic ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (multiplexer memilih satu dari banyak masukan); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>C. Pertanyaan terbuka terkait symbol logic</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan symbol logic secara tepat dalam rangkaian keterkaitan symbol logic dengan bahasan lain di buku ini. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok symbol logic tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait symbol logic dalam keterkaitan symbol logic dengan bahasan lain di buku ini</li>
    <li>Kerangka: flip-flop menyimpan satu bit; register dan counter dibangun darinya; kerangka kerja terkait: NAND dan NOR adalah gerbang universal</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah symbol logic, dibaca persis dalam pakem kelompok Elektronika Digital dan Sistem Logika: multiplexer memilih satu dari banyak masukan. Pembaca dikenalkan pada kosakata pokoknya — symbol logic — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di keterkaitan symbol logic dengan bahasan lain di buku ini, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: flip-flop menyimpan satu bit; register dan counter dibangun darinya. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks symbol logic.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada symbol logic, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang keterkaitan symbol logic dengan bahasan lain di buku ini yang memuat symbol logic: diketahui dan ditanyakan ditulis lebih dulu, pakem peta Karnaugh menyederhanakan ekspresi Boolean diterapkan pada symbol logic baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada symbol logic diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada symbol logic, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini keterkaitan symbol logic dengan bahasan lain di buku ini dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Penerapan symbol logic pada kasus nyata") dan subbab berikutnya ("Sejarah singkat pemahaman tentang symbol logic") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan symbol logic pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, symbol logic kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang symbol logic", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Elektronika, Semikonduktor, dan Mikroelektronika, pokok ini bertumpu pada pakem hukum De Morgan menukar AND-OR lewat inversi dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>D. Sejarah singkat pemahaman tentang symbol logic</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan symbol logic secara tepat dalam rangkaian keterkaitan symbol logic dengan bahasan lain di buku ini. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok symbol logic tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang symbol logic dalam keterkaitan symbol logic dengan bahasan lain di buku ini</li>
    <li>Kerangka: multiplexer memilih satu dari banyak masukan; dimensi hitung terkait: NAND dan NOR adalah gerbang universal</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti symbol logic sebagaimana dirumuskan pakem kelompok Elektronika Digital dan Sistem Logika: encoder dan decoder saling berkebalikan fungsi. Pembaca dikenalkan pada kosakata pokoknya — symbol logic — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di keterkaitan symbol logic dengan bahasan lain di buku ini, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur symbol logic diringkas oleh pakem kelompok berikut: hukum De Morgan menukar AND-OR lewat inversi. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi symbol logic pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus symbol logic dari awal sampai akhir: rumusan soal, penerapan pakem flip-flop menyimpan satu bit; register dan counter dibangun darinya pada symbol logic, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data symbol logic yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang symbol logic dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam keterkaitan symbol logic dengan bahasan lain di buku ini. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait symbol logic") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan symbol logic") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait symbol logic" sebagai bekal masuk; tanpa bekal itu, symbol logic kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan symbol logic", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Elektronika, Semikonduktor, dan Mikroelektronika ditopang oleh pakem peta Karnaugh menyederhanakan ekspresi Boolean; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil symbol logic sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>E. Teknik pengukuran yang terkait dengan symbol logic</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan symbol logic secara tepat dalam rangkaian keterkaitan symbol logic dengan bahasan lain di buku ini. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil symbol logic dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan symbol logic dalam keterkaitan symbol logic dengan bahasan lain di buku ini</li>
    <li>Kerangka: flip-flop menyimpan satu bit; register dan counter dibangun darinya; dimensi hitung terkait: hukum De Morgan menukar AND-OR lewat inversi</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: symbol logic dipahami mengikuti pakem kelompok Elektronika Digital dan Sistem Logika — peta Karnaugh menyederhanakan ekspresi Boolean. Pembaca dikenalkan pada kosakata pokoknya — symbol logic — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di keterkaitan symbol logic dengan bahasan lain di buku ini, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada symbol logic bertumpu pada pakem kelompok ini: encoder dan decoder saling berkebalikan fungsi. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal symbol logic dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi keterkaitan symbol logic dengan bahasan lain di buku ini diambil kasus yang memuat symbol logic, lalu symbol logic dikerjakan mengikuti pakem tabel kebenaran mendahului penyederhanaan rangkaian sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data symbol logic dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga symbol logic harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam keterkaitan symbol logic dengan bahasan lain di buku ini. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang symbol logic") dan subbab berikutnya ("Sintesis sementara mengenai symbol logic") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang symbol logic" sebagai bekal masuk; tanpa bekal itu, symbol logic kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai symbol logic", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Elektronika, Semikonduktor, dan Mikroelektronika, subbab ini menempati simpul yang menghubungkan keterkaitan symbol logic dengan bahasan lain di buku ini dengan pakem NAND dan NOR adalah gerbang universal; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada symbol logic, kekeliruan khas pembaca adalah tertukar antara symbol logic dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>F. Sintesis sementara mengenai symbol logic</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan symbol logic secara tepat dalam rangkaian keterkaitan symbol logic dengan bahasan lain di buku ini. Pada akhir subbab, pembaca sanggup membedakan symbol logic dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam keterkaitan symbol logic dengan bahasan lain di buku ini.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai symbol logic dalam keterkaitan symbol logic dengan bahasan lain di buku ini</li>
    <li>Kerangka: tabel kebenaran mendahului penyederhanaan rangkaian; kerangka kerja terkait: peta Karnaugh menyederhanakan ekspresi Boolean</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah symbol logic, dibaca persis dalam pakem kelompok Elektronika Digital dan Sistem Logika: encoder dan decoder saling berkebalikan fungsi. Pembaca dikenalkan pada kosakata pokoknya — symbol logic — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di keterkaitan symbol logic dengan bahasan lain di buku ini, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: multiplexer memilih satu dari banyak masukan. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks symbol logic.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada symbol logic, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang keterkaitan symbol logic dengan bahasan lain di buku ini yang memuat symbol logic: diketahui dan ditanyakan ditulis lebih dulu, pakem NAND dan NOR adalah gerbang universal diterapkan pada symbol logic baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada symbol logic diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada symbol logic, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini keterkaitan symbol logic dengan bahasan lain di buku ini dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan symbol logic") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan symbol logic" sebagai bekal masuk; tanpa bekal itu, symbol logic kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal keterkaitan symbol logic dengan bahasan lain di buku ini untuk dipakai pada bab berikutnya, "Sejarah perkembangan pemahaman tentang implementasi CMOS dan TTL". Pada peta cabang Elektronika, Semikonduktor, dan Mikroelektronika, pokok ini bertumpu pada pakem hukum De Morgan menukar AND-OR lewat inversi dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 15: Sejarah perkembangan pemahaman tentang implementasi CMOS dan TTL</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Gerbang Logika Dasar: NAND sebagai Gerbang Universal" (Bidang Kelistrikan, cabang Elektronika, Semikonduktor, dan Mikroelektronika, kelompok Elektronika Digital dan Sistem Logika). Isi bab bergerak melalui penerapan implementasi CMOS dan TTL pada kasus nyata; Batas keabsahan dan kegagalan model implementasi CMOS dan TTL; Pertanyaan terbuka terkait implementasi CMOS dan TTL; Teknik pengukuran yang terkait dengan implementasi CMOS dan TTL. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan sejarah perkembangan pemahaman tentang implementasi CMOS dan TTL sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Penerapan implementasi CMOS dan TTL pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan implementasi CMOS dan TTL secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang implementasi CMOS dan TTL. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai implementasi CMOS — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan implementasi CMOS dalam sejarah perkembangan pemahaman tentang implementasi CMOS dan TTL</li>
    <li>Pokok TTL pada kasus nyata pada subbab ini</li>
    <li>Kerangka: encoder dan decoder saling berkebalikan fungsi; dimensi hitung terkait: tabel kebenaran mendahului penyederhanaan rangkaian</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah implementasi CMOS dan TTL, dibaca persis dalam pakem kelompok Elektronika Digital dan Sistem Logika: tabel kebenaran mendahului penyederhanaan rangkaian. Unsur istilah yang menyusunnya (implementasi CMOS) diurai lebih dulu, sebab kekeliruan pada sejarah perkembangan pemahaman tentang implementasi CMOS dan TTL umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: hukum De Morgan menukar AND-OR lewat inversi. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks implementasi CMOS dan TTL.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada implementasi CMOS dan TTL, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang sejarah perkembangan pemahaman tentang implementasi CMOS dan TTL yang memuat implementasi CMOS: diketahui dan ditanyakan ditulis lebih dulu, pakem peta Karnaugh menyederhanakan ekspresi Boolean diterapkan pada implementasi CMOS dan TTL baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada implementasi CMOS diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada implementasi CMOS dan TTL, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam sejarah perkembangan pemahaman tentang implementasi CMOS dan TTL. Ruang subbab berikutnya ("Batas keabsahan dan kegagalan model implementasi CMOS dan TTL") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, implementasi CMOS dan TTL meletakkan bekal bagi seluruh rangkaian sejarah perkembangan pemahaman tentang implementasi CMOS dan TTL. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model implementasi CMOS dan TTL", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Elektronika, Semikonduktor, dan Mikroelektronika, pokok ini bertumpu pada pakem multiplexer memilih satu dari banyak masukan dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada implementasi CMOS dan TTL ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (hukum De Morgan menukar AND-OR lewat inversi); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>B. Batas keabsahan dan kegagalan model implementasi CMOS dan TTL</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan implementasi CMOS dan TTL secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang implementasi CMOS dan TTL. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil implementasi CMOS dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam sejarah perkembangan pemahaman tentang implementasi CMOS dan TTL</li>
    <li>Pokok kegagalan model implementasi CMOS pada subbab ini</li>
    <li>Kerangka: peta Karnaugh menyederhanakan ekspresi Boolean; dimensi hitung terkait: encoder dan decoder saling berkebalikan fungsi</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: implementasi CMOS dan TTL dipahami mengikuti pakem kelompok Elektronika Digital dan Sistem Logika — tabel kebenaran mendahului penyederhanaan rangkaian. Unsur istilah yang menyusunnya (implementasi CMOS) diurai lebih dulu, sebab kekeliruan pada sejarah perkembangan pemahaman tentang implementasi CMOS dan TTL umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada implementasi CMOS dan TTL bertumpu pada pakem kelompok ini: flip-flop menyimpan satu bit; register dan counter dibangun darinya. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal implementasi CMOS dan TTL dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi sejarah perkembangan pemahaman tentang implementasi CMOS dan TTL diambil kasus yang memuat implementasi CMOS, lalu implementasi CMOS dan TTL dikerjakan mengikuti pakem peta Karnaugh menyederhanakan ekspresi Boolean sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data implementasi CMOS dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga implementasi CMOS dan TTL harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam sejarah perkembangan pemahaman tentang implementasi CMOS dan TTL. Ruang subbab sebelumnya ("Penerapan implementasi CMOS dan TTL pada kasus nyata") dan subbab berikutnya ("Pertanyaan terbuka terkait implementasi CMOS dan TTL") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan implementasi CMOS dan TTL pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, implementasi CMOS dan TTL kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait implementasi CMOS dan TTL", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Elektronika, Semikonduktor, dan Mikroelektronika, subbab ini menempati simpul yang menghubungkan sejarah perkembangan pemahaman tentang implementasi CMOS dan TTL dengan pakem encoder dan decoder saling berkebalikan fungsi; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>C. Pertanyaan terbuka terkait implementasi CMOS dan TTL</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan implementasi CMOS dan TTL secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang implementasi CMOS dan TTL. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai implementasi CMOS — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait implementasi CMOS dalam sejarah perkembangan pemahaman tentang implementasi CMOS dan TTL</li>
    <li>Kerangka: encoder dan decoder saling berkebalikan fungsi; kerangka kerja terkait: multiplexer memilih satu dari banyak masukan</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti implementasi CMOS dan TTL sebagaimana dirumuskan pakem kelompok Elektronika Digital dan Sistem Logika: hukum De Morgan menukar AND-OR lewat inversi. Pembaca dikenalkan pada kosakata pokoknya — implementasi CMOS — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di sejarah perkembangan pemahaman tentang implementasi CMOS dan TTL, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur implementasi CMOS dan TTL diringkas oleh pakem kelompok berikut: flip-flop menyimpan satu bit; register dan counter dibangun darinya. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi implementasi CMOS dan TTL pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus implementasi CMOS dari awal sampai akhir: rumusan soal, penerapan pakem peta Karnaugh menyederhanakan ekspresi Boolean pada implementasi CMOS dan TTL, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data implementasi CMOS yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang implementasi CMOS dan TTL dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam sejarah perkembangan pemahaman tentang implementasi CMOS dan TTL. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model implementasi CMOS dan TTL") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan implementasi CMOS dan TTL") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model implementasi CMOS dan TTL" sebagai bekal masuk; tanpa bekal itu, implementasi CMOS dan TTL kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan implementasi CMOS dan TTL", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Elektronika, Semikonduktor, dan Mikroelektronika ditopang oleh pakem NAND dan NOR adalah gerbang universal; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil implementasi CMOS dan TTL sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>D. Teknik pengukuran yang terkait dengan implementasi CMOS dan TTL</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan implementasi CMOS dan TTL secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang implementasi CMOS dan TTL. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok implementasi CMOS tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan implementasi CMOS dalam sejarah perkembangan pemahaman tentang implementasi CMOS dan TTL</li>
    <li>Kerangka: peta Karnaugh menyederhanakan ekspresi Boolean; dimensi hitung terkait: encoder dan decoder saling berkebalikan fungsi</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti implementasi CMOS dan TTL sebagaimana dirumuskan pakem kelompok Elektronika Digital dan Sistem Logika: NAND dan NOR adalah gerbang universal. Istilah penyusunnya — implementasi CMOS — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam sejarah perkembangan pemahaman tentang implementasi CMOS dan TTL. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur implementasi CMOS dan TTL diringkas oleh pakem kelompok berikut: hukum De Morgan menukar AND-OR lewat inversi. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi implementasi CMOS dan TTL pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus implementasi CMOS dari awal sampai akhir: rumusan soal, penerapan pakem encoder dan decoder saling berkebalikan fungsi pada implementasi CMOS dan TTL, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data implementasi CMOS yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang implementasi CMOS dan TTL dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini sejarah perkembangan pemahaman tentang implementasi CMOS dan TTL dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait implementasi CMOS dan TTL") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam implementasi CMOS dan TTL") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait implementasi CMOS dan TTL" sebagai bekal masuk; tanpa bekal itu, implementasi CMOS dan TTL kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam implementasi CMOS dan TTL", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Elektronika, Semikonduktor, dan Mikroelektronika ditopang oleh pakem flip-flop menyimpan satu bit; register dan counter dibangun darinya; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil implementasi CMOS dan TTL sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada implementasi CMOS dan TTL rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam sejarah perkembangan pemahaman tentang implementasi CMOS dan TTL. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem hukum De Morgan menukar AND-OR lewat inversi, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>E. Perbandingan dengan pendekatan lain dalam implementasi CMOS dan TTL</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan implementasi CMOS dan TTL secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang implementasi CMOS dan TTL. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok implementasi CMOS tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam implementasi CMOS dalam sejarah perkembangan pemahaman tentang implementasi CMOS dan TTL</li>
    <li>Kerangka: encoder dan decoder saling berkebalikan fungsi; kerangka kerja terkait: tabel kebenaran mendahului penyederhanaan rangkaian</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti implementasi CMOS dan TTL sebagaimana dirumuskan pakem kelompok Elektronika Digital dan Sistem Logika: multiplexer memilih satu dari banyak masukan. Istilah penyusunnya — implementasi CMOS — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam sejarah perkembangan pemahaman tentang implementasi CMOS dan TTL. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur implementasi CMOS dan TTL diringkas oleh pakem kelompok berikut: NAND dan NOR adalah gerbang universal. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi implementasi CMOS dan TTL pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus implementasi CMOS dari awal sampai akhir: rumusan soal, penerapan pakem peta Karnaugh menyederhanakan ekspresi Boolean pada implementasi CMOS dan TTL, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data implementasi CMOS yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang implementasi CMOS dan TTL dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam sejarah perkembangan pemahaman tentang implementasi CMOS dan TTL. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan implementasi CMOS dan TTL") dan subbab berikutnya ("Sintesis sementara mengenai implementasi CMOS dan TTL") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan implementasi CMOS dan TTL" sebagai bekal masuk; tanpa bekal itu, implementasi CMOS dan TTL kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai implementasi CMOS dan TTL", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Elektronika, Semikonduktor, dan Mikroelektronika ditopang oleh pakem flip-flop menyimpan satu bit; register dan counter dibangun darinya; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil implementasi CMOS dan TTL sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>F. Sintesis sementara mengenai implementasi CMOS dan TTL</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan implementasi CMOS dan TTL secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang implementasi CMOS dan TTL. Pada akhir subbab, pembaca sanggup membedakan implementasi CMOS dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam sejarah perkembangan pemahaman tentang implementasi CMOS dan TTL.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai implementasi CMOS dalam sejarah perkembangan pemahaman tentang implementasi CMOS dan TTL</li>
    <li>Kerangka: multiplexer memilih satu dari banyak masukan; dimensi hitung terkait: hukum De Morgan menukar AND-OR lewat inversi</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah implementasi CMOS dan TTL, dibaca persis dalam pakem kelompok Elektronika Digital dan Sistem Logika: NAND dan NOR adalah gerbang universal. Istilah penyusunnya — implementasi CMOS — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam sejarah perkembangan pemahaman tentang implementasi CMOS dan TTL. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: flip-flop menyimpan satu bit; register dan counter dibangun darinya. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks implementasi CMOS dan TTL.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada implementasi CMOS dan TTL, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang sejarah perkembangan pemahaman tentang implementasi CMOS dan TTL yang memuat implementasi CMOS: diketahui dan ditanyakan ditulis lebih dulu, pakem tabel kebenaran mendahului penyederhanaan rangkaian diterapkan pada implementasi CMOS dan TTL baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada implementasi CMOS diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada implementasi CMOS dan TTL, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam sejarah perkembangan pemahaman tentang implementasi CMOS dan TTL. Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam implementasi CMOS dan TTL") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Perbandingan dengan pendekatan lain dalam implementasi CMOS dan TTL" sebagai bekal masuk; tanpa bekal itu, implementasi CMOS dan TTL kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal sejarah perkembangan pemahaman tentang implementasi CMOS dan TTL untuk dipakai pada bab berikutnya, "Pertanyaan terbuka seputar tabel kebenaran". Pada peta cabang Elektronika, Semikonduktor, dan Mikroelektronika, pokok ini bertumpu pada pakem peta Karnaugh menyederhanakan ekspresi Boolean dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 16: Pertanyaan terbuka seputar tabel kebenaran</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Gerbang Logika Dasar: NAND sebagai Gerbang Universal" (Bidang Kelistrikan, cabang Elektronika, Semikonduktor, dan Mikroelektronika, kelompok Elektronika Digital dan Sistem Logika). Isi bab bergerak melalui besaran penentu dan hubungan dasar tabel kebenaran; Mekanisme tabel kebenaran langkah demi langkah; Bukti, data, dan contoh pendukung tabel kebenaran; Batas keabsahan dan kegagalan model tabel kebenaran. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan pertanyaan terbuka seputar tabel kebenaran sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar tabel kebenaran</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan tabel kebenaran secara tepat dalam rangkaian pertanyaan terbuka seputar tabel kebenaran. Pada akhir subbab, pembaca sanggup membedakan tabel kebenaran dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam pertanyaan terbuka seputar tabel kebenaran.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam pertanyaan terbuka seputar tabel kebenaran</li>
    <li>Pokok hubungan dasar tabel kebenaran pada subbab ini</li>
    <li>Kerangka: flip-flop menyimpan satu bit; register dan counter dibangun darinya; kerangka kerja terkait: encoder dan decoder saling berkebalikan fungsi</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: tabel kebenaran dipahami mengikuti pakem kelompok Elektronika Digital dan Sistem Logika — tabel kebenaran mendahului penyederhanaan rangkaian. Pembaca dikenalkan pada kosakata pokoknya — tabel kebenaran — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di pertanyaan terbuka seputar tabel kebenaran, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada tabel kebenaran bertumpu pada pakem kelompok ini: NAND dan NOR adalah gerbang universal. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal tabel kebenaran dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi pertanyaan terbuka seputar tabel kebenaran diambil kasus yang memuat tabel kebenaran, lalu tabel kebenaran dikerjakan mengikuti pakem peta Karnaugh menyederhanakan ekspresi Boolean sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data tabel kebenaran dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga tabel kebenaran harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini pertanyaan terbuka seputar tabel kebenaran dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Mekanisme tabel kebenaran langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, tabel kebenaran meletakkan bekal bagi seluruh rangkaian pertanyaan terbuka seputar tabel kebenaran. Ke depan, hasilnya diteruskan ke "Mekanisme tabel kebenaran langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Elektronika, Semikonduktor, dan Mikroelektronika, subbab ini menempati simpul yang menghubungkan pertanyaan terbuka seputar tabel kebenaran dengan pakem multiplexer memilih satu dari banyak masukan; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada tabel kebenaran, kekeliruan khas pembaca adalah tertukar antara tabel kebenaran dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>B. Mekanisme tabel kebenaran langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan tabel kebenaran secara tepat dalam rangkaian pertanyaan terbuka seputar tabel kebenaran. Pada akhir subbab, pembaca sanggup membedakan tabel kebenaran dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam pertanyaan terbuka seputar tabel kebenaran.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme tabel kebenaran langkah demi langkah dalam pertanyaan terbuka seputar tabel kebenaran</li>
    <li>Kerangka: tabel kebenaran mendahului penyederhanaan rangkaian; dimensi hitung terkait: flip-flop menyimpan satu bit; register dan counter dibangun darinya</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti tabel kebenaran sebagaimana dirumuskan pakem kelompok Elektronika Digital dan Sistem Logika: tabel kebenaran mendahului penyederhanaan rangkaian. Pembaca dikenalkan pada kosakata pokoknya — tabel kebenaran — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di pertanyaan terbuka seputar tabel kebenaran, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur tabel kebenaran diringkas oleh pakem kelompok berikut: hukum De Morgan menukar AND-OR lewat inversi. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi tabel kebenaran pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus tabel kebenaran dari awal sampai akhir: rumusan soal, penerapan pakem peta Karnaugh menyederhanakan ekspresi Boolean pada tabel kebenaran, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data tabel kebenaran yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang tabel kebenaran dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pertanyaan terbuka seputar tabel kebenaran. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar tabel kebenaran") dan subbab berikutnya ("Bukti, data, dan contoh pendukung tabel kebenaran") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar tabel kebenaran" sebagai bekal masuk; tanpa bekal itu, tabel kebenaran kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung tabel kebenaran", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Elektronika, Semikonduktor, dan Mikroelektronika ditopang oleh pakem multiplexer memilih satu dari banyak masukan; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil tabel kebenaran sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada tabel kebenaran rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam pertanyaan terbuka seputar tabel kebenaran. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem hukum De Morgan menukar AND-OR lewat inversi, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>C. Bukti, data, dan contoh pendukung tabel kebenaran</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan tabel kebenaran secara tepat dalam rangkaian pertanyaan terbuka seputar tabel kebenaran. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil tabel kebenaran dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam pertanyaan terbuka seputar tabel kebenaran</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung tabel kebenaran pada subbab ini</li>
    <li>Kerangka: NAND dan NOR adalah gerbang universal; dimensi hitung terkait: tabel kebenaran mendahului penyederhanaan rangkaian</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah tabel kebenaran, dibaca persis dalam pakem kelompok Elektronika Digital dan Sistem Logika: tabel kebenaran mendahului penyederhanaan rangkaian. Unsur istilah yang menyusunnya (tabel kebenaran) diurai lebih dulu, sebab kekeliruan pada pertanyaan terbuka seputar tabel kebenaran umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: NAND dan NOR adalah gerbang universal. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks tabel kebenaran.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada tabel kebenaran, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang pertanyaan terbuka seputar tabel kebenaran yang memuat tabel kebenaran: diketahui dan ditanyakan ditulis lebih dulu, pakem hukum De Morgan menukar AND-OR lewat inversi diterapkan pada tabel kebenaran baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada tabel kebenaran diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada tabel kebenaran, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pertanyaan terbuka seputar tabel kebenaran. Ruang subbab sebelumnya ("Mekanisme tabel kebenaran langkah demi langkah") dan subbab berikutnya ("Batas keabsahan dan kegagalan model tabel kebenaran") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme tabel kebenaran langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, tabel kebenaran kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model tabel kebenaran", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Elektronika, Semikonduktor, dan Mikroelektronika, pokok ini bertumpu pada pakem flip-flop menyimpan satu bit; register dan counter dibangun darinya dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>D. Batas keabsahan dan kegagalan model tabel kebenaran</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan tabel kebenaran secara tepat dalam rangkaian pertanyaan terbuka seputar tabel kebenaran. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok tabel kebenaran tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam pertanyaan terbuka seputar tabel kebenaran</li>
    <li>Pokok kegagalan model tabel kebenaran pada subbab ini</li>
    <li>Kerangka: flip-flop menyimpan satu bit; register dan counter dibangun darinya; dimensi hitung terkait: multiplexer memilih satu dari banyak masukan</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah tabel kebenaran, dibaca persis dalam pakem kelompok Elektronika Digital dan Sistem Logika: tabel kebenaran mendahului penyederhanaan rangkaian. Unsur istilah yang menyusunnya (tabel kebenaran) diurai lebih dulu, sebab kekeliruan pada pertanyaan terbuka seputar tabel kebenaran umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: hukum De Morgan menukar AND-OR lewat inversi. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks tabel kebenaran.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada tabel kebenaran, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang pertanyaan terbuka seputar tabel kebenaran yang memuat tabel kebenaran: diketahui dan ditanyakan ditulis lebih dulu, pakem peta Karnaugh menyederhanakan ekspresi Boolean diterapkan pada tabel kebenaran baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada tabel kebenaran diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada tabel kebenaran, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pertanyaan terbuka seputar tabel kebenaran. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung tabel kebenaran") dan subbab berikutnya ("Sejarah singkat pemahaman tentang tabel kebenaran") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung tabel kebenaran" sebagai bekal masuk; tanpa bekal itu, tabel kebenaran kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang tabel kebenaran", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Elektronika, Semikonduktor, dan Mikroelektronika, pokok ini bertumpu pada pakem encoder dan decoder saling berkebalikan fungsi dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>E. Sejarah singkat pemahaman tentang tabel kebenaran</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan tabel kebenaran secara tepat dalam rangkaian pertanyaan terbuka seputar tabel kebenaran. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok tabel kebenaran tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang tabel kebenaran dalam pertanyaan terbuka seputar tabel kebenaran</li>
    <li>Kerangka: encoder dan decoder saling berkebalikan fungsi; kerangka kerja terkait: multiplexer memilih satu dari banyak masukan</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: tabel kebenaran dipahami mengikuti pakem kelompok Elektronika Digital dan Sistem Logika — tabel kebenaran mendahului penyederhanaan rangkaian. Unsur istilah yang menyusunnya (tabel kebenaran) diurai lebih dulu, sebab kekeliruan pada pertanyaan terbuka seputar tabel kebenaran umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada tabel kebenaran bertumpu pada pakem kelompok ini: peta Karnaugh menyederhanakan ekspresi Boolean. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal tabel kebenaran dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi pertanyaan terbuka seputar tabel kebenaran diambil kasus yang memuat tabel kebenaran, lalu tabel kebenaran dikerjakan mengikuti pakem multiplexer memilih satu dari banyak masukan sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data tabel kebenaran dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga tabel kebenaran harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini pertanyaan terbuka seputar tabel kebenaran dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model tabel kebenaran") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam tabel kebenaran") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model tabel kebenaran" sebagai bekal masuk; tanpa bekal itu, tabel kebenaran kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam tabel kebenaran", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Elektronika, Semikonduktor, dan Mikroelektronika, subbab ini menempati simpul yang menghubungkan pertanyaan terbuka seputar tabel kebenaran dengan pakem encoder dan decoder saling berkebalikan fungsi; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>F. Perbandingan dengan pendekatan lain dalam tabel kebenaran</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan tabel kebenaran secara tepat dalam rangkaian pertanyaan terbuka seputar tabel kebenaran. Pada akhir subbab, pembaca sanggup membedakan tabel kebenaran dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam pertanyaan terbuka seputar tabel kebenaran.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam tabel kebenaran dalam pertanyaan terbuka seputar tabel kebenaran</li>
    <li>Kerangka: flip-flop menyimpan satu bit; register dan counter dibangun darinya; kerangka kerja terkait: multiplexer memilih satu dari banyak masukan</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: tabel kebenaran dipahami mengikuti pakem kelompok Elektronika Digital dan Sistem Logika — tabel kebenaran mendahului penyederhanaan rangkaian. Unsur istilah yang menyusunnya (tabel kebenaran) diurai lebih dulu, sebab kekeliruan pada pertanyaan terbuka seputar tabel kebenaran umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada tabel kebenaran bertumpu pada pakem kelompok ini: hukum De Morgan menukar AND-OR lewat inversi. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal tabel kebenaran dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi pertanyaan terbuka seputar tabel kebenaran diambil kasus yang memuat tabel kebenaran, lalu tabel kebenaran dikerjakan mengikuti pakem encoder dan decoder saling berkebalikan fungsi sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data tabel kebenaran dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga tabel kebenaran harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini pertanyaan terbuka seputar tabel kebenaran dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang tabel kebenaran") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang tabel kebenaran" sebagai bekal masuk; tanpa bekal itu, tabel kebenaran kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal pertanyaan terbuka seputar tabel kebenaran untuk dipakai pada bab berikutnya, "Universal gate (NAND/NOR)". Dalam susunan cabang Elektronika, Semikonduktor, dan Mikroelektronika, subbab ini menempati simpul yang menghubungkan pertanyaan terbuka seputar tabel kebenaran dengan pakem multiplexer memilih satu dari banyak masukan; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 17: Universal gate (NAND/NOR)</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Gerbang Logika Dasar: NAND sebagai Gerbang Universal" (Bidang Kelistrikan, cabang Elektronika, Semikonduktor, dan Mikroelektronika, kelompok Elektronika Digital dan Sistem Logika). Isi bab bergerak melalui pengertian universal gate (NAND/NOR) dan kedudukannya dalam bab ini; Mekanisme universal gate (NAND/NOR) langkah demi langkah; Penerapan universal gate (NAND/NOR) pada kasus nyata; Salah tafsir yang lazim mengenai universal gate (NAND/NOR). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan universal gate (NAND/NOR) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian universal gate (NAND/NOR) dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan universal gate (NAND/NOR) secara tepat dalam rangkaian universal gate (NAND/NOR). Pada akhir subbab, pembaca sanggup membedakan universal gate (NAND/NOR) dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam universal gate (NAND/NOR).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian universal gate (NAND/NOR) dalam universal gate (NAND/NOR)</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: flip-flop menyimpan satu bit; register dan counter dibangun darinya; kerangka kerja terkait: multiplexer memilih satu dari banyak masukan</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: universal gate (NAND/NOR) dipahami mengikuti pakem kelompok Elektronika Digital dan Sistem Logika — NAND dan NOR adalah gerbang universal. Pembaca dikenalkan pada kosakata pokoknya — universal gate (NAND/NOR) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di universal gate (NAND/NOR), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada universal gate (NAND/NOR) bertumpu pada pakem kelompok ini: encoder dan decoder saling berkebalikan fungsi. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal universal gate (NAND/NOR) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi universal gate (NAND/NOR) diambil kasus yang memuat universal gate (NAND/NOR), lalu universal gate (NAND/NOR) dikerjakan mengikuti pakem flip-flop menyimpan satu bit; register dan counter dibangun darinya sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data universal gate (NAND/NOR) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga universal gate (NAND/NOR) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam universal gate (NAND/NOR). Ruang subbab berikutnya ("Mekanisme universal gate (NAND/NOR) langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, universal gate (NAND/NOR) meletakkan bekal bagi seluruh rangkaian universal gate (NAND/NOR). Ke depan, hasilnya diteruskan ke "Mekanisme universal gate (NAND/NOR) langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Elektronika, Semikonduktor, dan Mikroelektronika, subbab ini menempati simpul yang menghubungkan universal gate (NAND/NOR) dengan pakem hukum De Morgan menukar AND-OR lewat inversi; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>B. Mekanisme universal gate (NAND/NOR) langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan universal gate (NAND/NOR) secara tepat dalam rangkaian universal gate (NAND/NOR). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok universal gate (NAND/NOR) tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme universal gate (NAND/NOR) langkah demi langkah dalam universal gate (NAND/NOR)</li>
    <li>Kerangka: flip-flop menyimpan satu bit; register dan counter dibangun darinya; kerangka kerja terkait: peta Karnaugh menyederhanakan ekspresi Boolean</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti universal gate (NAND/NOR) sebagaimana dirumuskan pakem kelompok Elektronika Digital dan Sistem Logika: NAND dan NOR adalah gerbang universal. Istilah penyusunnya — universal gate (NAND/NOR) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam universal gate (NAND/NOR). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur universal gate (NAND/NOR) diringkas oleh pakem kelompok berikut: flip-flop menyimpan satu bit; register dan counter dibangun darinya. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi universal gate (NAND/NOR) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus universal gate (NAND/NOR) dari awal sampai akhir: rumusan soal, penerapan pakem peta Karnaugh menyederhanakan ekspresi Boolean pada universal gate (NAND/NOR), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data universal gate (NAND/NOR) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang universal gate (NAND/NOR) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini universal gate (NAND/NOR) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pengertian universal gate (NAND/NOR) dan kedudukannya dalam bab ini") dan subbab berikutnya ("Penerapan universal gate (NAND/NOR) pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian universal gate (NAND/NOR) dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, universal gate (NAND/NOR) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan universal gate (NAND/NOR) pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Elektronika, Semikonduktor, dan Mikroelektronika ditopang oleh pakem encoder dan decoder saling berkebalikan fungsi; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil universal gate (NAND/NOR) sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada universal gate (NAND/NOR) rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam universal gate (NAND/NOR). Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem flip-flop menyimpan satu bit; register dan counter dibangun darinya, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>C. Penerapan universal gate (NAND/NOR) pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan universal gate (NAND/NOR) secara tepat dalam rangkaian universal gate (NAND/NOR). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai universal gate (NAND/NOR) — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan universal gate (NAND/NOR) pada kasus nyata dalam universal gate (NAND/NOR)</li>
    <li>Kerangka: NAND dan NOR adalah gerbang universal; dimensi hitung terkait: flip-flop menyimpan satu bit; register dan counter dibangun darinya</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah universal gate (NAND/NOR), dibaca persis dalam pakem kelompok Elektronika Digital dan Sistem Logika: NAND dan NOR adalah gerbang universal. Unsur istilah yang menyusunnya (universal gate (NAND/NOR)) diurai lebih dulu, sebab kekeliruan pada universal gate (NAND/NOR) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: tabel kebenaran mendahului penyederhanaan rangkaian. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks universal gate (NAND/NOR).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada universal gate (NAND/NOR), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang universal gate (NAND/NOR) yang memuat universal gate (NAND/NOR): diketahui dan ditanyakan ditulis lebih dulu, pakem hukum De Morgan menukar AND-OR lewat inversi diterapkan pada universal gate (NAND/NOR) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada universal gate (NAND/NOR) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada universal gate (NAND/NOR), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini universal gate (NAND/NOR) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Mekanisme universal gate (NAND/NOR) langkah demi langkah") dan subbab berikutnya ("Salah tafsir yang lazim mengenai universal gate (NAND/NOR)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme universal gate (NAND/NOR) langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, universal gate (NAND/NOR) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai universal gate (NAND/NOR)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Elektronika, Semikonduktor, dan Mikroelektronika, pokok ini bertumpu pada pakem encoder dan decoder saling berkebalikan fungsi dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada universal gate (NAND/NOR) ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (tabel kebenaran mendahului penyederhanaan rangkaian); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>D. Salah tafsir yang lazim mengenai universal gate (NAND/NOR)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan universal gate (NAND/NOR) secara tepat dalam rangkaian universal gate (NAND/NOR). Pada akhir subbab, pembaca sanggup membedakan universal gate (NAND/NOR) dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam universal gate (NAND/NOR).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai universal gate (NAND/NOR) dalam universal gate (NAND/NOR)</li>
    <li>Kerangka: hukum De Morgan menukar AND-OR lewat inversi; dimensi hitung terkait: encoder dan decoder saling berkebalikan fungsi</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti universal gate (NAND/NOR) sebagaimana dirumuskan pakem kelompok Elektronika Digital dan Sistem Logika: NAND dan NOR adalah gerbang universal. Istilah penyusunnya — universal gate (NAND/NOR) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam universal gate (NAND/NOR). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur universal gate (NAND/NOR) diringkas oleh pakem kelompok berikut: flip-flop menyimpan satu bit; register dan counter dibangun darinya. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi universal gate (NAND/NOR) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus universal gate (NAND/NOR) dari awal sampai akhir: rumusan soal, penerapan pakem multiplexer memilih satu dari banyak masukan pada universal gate (NAND/NOR), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data universal gate (NAND/NOR) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang universal gate (NAND/NOR) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam universal gate (NAND/NOR). Ruang subbab sebelumnya ("Penerapan universal gate (NAND/NOR) pada kasus nyata") dan subbab berikutnya ("Pertanyaan terbuka terkait universal gate (NAND/NOR)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan universal gate (NAND/NOR) pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, universal gate (NAND/NOR) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait universal gate (NAND/NOR)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Elektronika, Semikonduktor, dan Mikroelektronika ditopang oleh pakem tabel kebenaran mendahului penyederhanaan rangkaian; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil universal gate (NAND/NOR) sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada universal gate (NAND/NOR) rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam universal gate (NAND/NOR). Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem flip-flop menyimpan satu bit; register dan counter dibangun darinya, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>E. Pertanyaan terbuka terkait universal gate (NAND/NOR)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan universal gate (NAND/NOR) secara tepat dalam rangkaian universal gate (NAND/NOR). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil universal gate (NAND/NOR) dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait universal gate (NAND/NOR) dalam universal gate (NAND/NOR)</li>
    <li>Kerangka: multiplexer memilih satu dari banyak masukan; dimensi hitung terkait: tabel kebenaran mendahului penyederhanaan rangkaian</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti universal gate (NAND/NOR) sebagaimana dirumuskan pakem kelompok Elektronika Digital dan Sistem Logika: NAND dan NOR adalah gerbang universal. Unsur istilah yang menyusunnya (universal gate (NAND/NOR)) diurai lebih dulu, sebab kekeliruan pada universal gate (NAND/NOR) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur universal gate (NAND/NOR) diringkas oleh pakem kelompok berikut: tabel kebenaran mendahului penyederhanaan rangkaian. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi universal gate (NAND/NOR) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus universal gate (NAND/NOR) dari awal sampai akhir: rumusan soal, penerapan pakem hukum De Morgan menukar AND-OR lewat inversi pada universal gate (NAND/NOR), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data universal gate (NAND/NOR) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang universal gate (NAND/NOR) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam universal gate (NAND/NOR). Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai universal gate (NAND/NOR)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai universal gate (NAND/NOR)" sebagai bekal masuk; tanpa bekal itu, universal gate (NAND/NOR) kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal universal gate (NAND/NOR) untuk dipakai pada bab berikutnya, "Contoh penerapan gagasan symbol logic". Kedudukan subbab ini pada cabang Elektronika, Semikonduktor, dan Mikroelektronika ditopang oleh pakem peta Karnaugh menyederhanakan ekspresi Boolean; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil universal gate (NAND/NOR) sebagai bahan mentahnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 18: Contoh penerapan gagasan symbol logic</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Gerbang Logika Dasar: NAND sebagai Gerbang Universal" (Bidang Kelistrikan, cabang Elektronika, Semikonduktor, dan Mikroelektronika, kelompok Elektronika Digital dan Sistem Logika). Isi bab bergerak melalui mekanisme symbol logic langkah demi langkah; Bukti, data, dan contoh pendukung symbol logic; Penerapan symbol logic pada kasus nyata; Batas keabsahan dan kegagalan model symbol logic. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan contoh penerapan gagasan symbol logic sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Mekanisme symbol logic langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan symbol logic secara tepat dalam rangkaian contoh penerapan gagasan symbol logic. Pada akhir subbab, pembaca sanggup membedakan symbol logic dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam contoh penerapan gagasan symbol logic.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme symbol logic langkah demi langkah dalam contoh penerapan gagasan symbol logic</li>
    <li>Kerangka: NAND dan NOR adalah gerbang universal; dimensi hitung terkait: tabel kebenaran mendahului penyederhanaan rangkaian</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti symbol logic sebagaimana dirumuskan pakem kelompok Elektronika Digital dan Sistem Logika: tabel kebenaran mendahului penyederhanaan rangkaian. Pembaca dikenalkan pada kosakata pokoknya — symbol logic — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di contoh penerapan gagasan symbol logic, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur symbol logic diringkas oleh pakem kelompok berikut: encoder dan decoder saling berkebalikan fungsi. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi symbol logic pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus symbol logic dari awal sampai akhir: rumusan soal, penerapan pakem hukum De Morgan menukar AND-OR lewat inversi pada symbol logic, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data symbol logic yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang symbol logic dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam contoh penerapan gagasan symbol logic. Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung symbol logic") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, symbol logic meletakkan bekal bagi seluruh rangkaian contoh penerapan gagasan symbol logic. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung symbol logic", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Elektronika, Semikonduktor, dan Mikroelektronika ditopang oleh pakem NAND dan NOR adalah gerbang universal; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil symbol logic sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada symbol logic rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam contoh penerapan gagasan symbol logic. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem encoder dan decoder saling berkebalikan fungsi, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung symbol logic</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan symbol logic secara tepat dalam rangkaian contoh penerapan gagasan symbol logic. Pada akhir subbab, pembaca sanggup membedakan symbol logic dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam contoh penerapan gagasan symbol logic.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam contoh penerapan gagasan symbol logic</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung symbol logic pada subbab ini</li>
    <li>Kerangka: multiplexer memilih satu dari banyak masukan; dimensi hitung terkait: flip-flop menyimpan satu bit; register dan counter dibangun darinya</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti symbol logic sebagaimana dirumuskan pakem kelompok Elektronika Digital dan Sistem Logika: multiplexer memilih satu dari banyak masukan. Pembaca dikenalkan pada kosakata pokoknya — symbol logic — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di contoh penerapan gagasan symbol logic, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur symbol logic diringkas oleh pakem kelompok berikut: flip-flop menyimpan satu bit; register dan counter dibangun darinya. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi symbol logic pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus symbol logic dari awal sampai akhir: rumusan soal, penerapan pakem NAND dan NOR adalah gerbang universal pada symbol logic, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data symbol logic yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang symbol logic dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam contoh penerapan gagasan symbol logic. Ruang subbab sebelumnya ("Mekanisme symbol logic langkah demi langkah") dan subbab berikutnya ("Penerapan symbol logic pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme symbol logic langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, symbol logic kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan symbol logic pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Elektronika, Semikonduktor, dan Mikroelektronika ditopang oleh pakem peta Karnaugh menyederhanakan ekspresi Boolean; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil symbol logic sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>C. Penerapan symbol logic pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan symbol logic secara tepat dalam rangkaian contoh penerapan gagasan symbol logic. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil symbol logic dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan symbol logic pada kasus nyata dalam contoh penerapan gagasan symbol logic</li>
    <li>Kerangka: multiplexer memilih satu dari banyak masukan; dimensi hitung terkait: NAND dan NOR adalah gerbang universal</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: symbol logic dipahami mengikuti pakem kelompok Elektronika Digital dan Sistem Logika — flip-flop menyimpan satu bit; register dan counter dibangun darinya. Pembaca dikenalkan pada kosakata pokoknya — symbol logic — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di contoh penerapan gagasan symbol logic, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada symbol logic bertumpu pada pakem kelompok ini: tabel kebenaran mendahului penyederhanaan rangkaian. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal symbol logic dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi contoh penerapan gagasan symbol logic diambil kasus yang memuat symbol logic, lalu symbol logic dikerjakan mengikuti pakem encoder dan decoder saling berkebalikan fungsi sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data symbol logic dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga symbol logic harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam contoh penerapan gagasan symbol logic. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung symbol logic") dan subbab berikutnya ("Batas keabsahan dan kegagalan model symbol logic") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung symbol logic" sebagai bekal masuk; tanpa bekal itu, symbol logic kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model symbol logic", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Elektronika, Semikonduktor, dan Mikroelektronika, subbab ini menempati simpul yang menghubungkan contoh penerapan gagasan symbol logic dengan pakem peta Karnaugh menyederhanakan ekspresi Boolean; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada symbol logic, kekeliruan khas pembaca adalah tertukar antara symbol logic dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>D. Batas keabsahan dan kegagalan model symbol logic</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan symbol logic secara tepat dalam rangkaian contoh penerapan gagasan symbol logic. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok symbol logic tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam contoh penerapan gagasan symbol logic</li>
    <li>Pokok kegagalan model symbol logic pada subbab ini</li>
    <li>Kerangka: peta Karnaugh menyederhanakan ekspresi Boolean; kerangka kerja terkait: NAND dan NOR adalah gerbang universal</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah symbol logic, dibaca persis dalam pakem kelompok Elektronika Digital dan Sistem Logika: peta Karnaugh menyederhanakan ekspresi Boolean. Unsur istilah yang menyusunnya (symbol logic) diurai lebih dulu, sebab kekeliruan pada contoh penerapan gagasan symbol logic umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: tabel kebenaran mendahului penyederhanaan rangkaian. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks symbol logic.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada symbol logic, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang contoh penerapan gagasan symbol logic yang memuat symbol logic: diketahui dan ditanyakan ditulis lebih dulu, pakem multiplexer memilih satu dari banyak masukan diterapkan pada symbol logic baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada symbol logic diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada symbol logic, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam contoh penerapan gagasan symbol logic. Ruang subbab sebelumnya ("Penerapan symbol logic pada kasus nyata") dan subbab berikutnya ("Sejarah singkat pemahaman tentang symbol logic") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan symbol logic pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, symbol logic kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang symbol logic", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Elektronika, Semikonduktor, dan Mikroelektronika, pokok ini bertumpu pada pakem NAND dan NOR adalah gerbang universal dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>E. Sejarah singkat pemahaman tentang symbol logic</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan symbol logic secara tepat dalam rangkaian contoh penerapan gagasan symbol logic. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil symbol logic dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang symbol logic dalam contoh penerapan gagasan symbol logic</li>
    <li>Kerangka: NAND dan NOR adalah gerbang universal; kerangka kerja terkait: hukum De Morgan menukar AND-OR lewat inversi</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: symbol logic dipahami mengikuti pakem kelompok Elektronika Digital dan Sistem Logika — multiplexer memilih satu dari banyak masukan. Istilah penyusunnya — symbol logic — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam contoh penerapan gagasan symbol logic. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada symbol logic bertumpu pada pakem kelompok ini: NAND dan NOR adalah gerbang universal. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal symbol logic dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi contoh penerapan gagasan symbol logic diambil kasus yang memuat symbol logic, lalu symbol logic dikerjakan mengikuti pakem tabel kebenaran mendahului penyederhanaan rangkaian sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data symbol logic dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga symbol logic harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam contoh penerapan gagasan symbol logic. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model symbol logic") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan symbol logic") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model symbol logic" sebagai bekal masuk; tanpa bekal itu, symbol logic kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan symbol logic", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Elektronika, Semikonduktor, dan Mikroelektronika, subbab ini menempati simpul yang menghubungkan contoh penerapan gagasan symbol logic dengan pakem flip-flop menyimpan satu bit; register dan counter dibangun darinya; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>F. Teknik pengukuran yang terkait dengan symbol logic</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan symbol logic secara tepat dalam rangkaian contoh penerapan gagasan symbol logic. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai symbol logic — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan symbol logic dalam contoh penerapan gagasan symbol logic</li>
    <li>Kerangka: peta Karnaugh menyederhanakan ekspresi Boolean; dimensi hitung terkait: multiplexer memilih satu dari banyak masukan</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: symbol logic dipahami mengikuti pakem kelompok Elektronika Digital dan Sistem Logika — hukum De Morgan menukar AND-OR lewat inversi. Pembaca dikenalkan pada kosakata pokoknya — symbol logic — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di contoh penerapan gagasan symbol logic, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada symbol logic bertumpu pada pakem kelompok ini: NAND dan NOR adalah gerbang universal. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal symbol logic dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi contoh penerapan gagasan symbol logic diambil kasus yang memuat symbol logic, lalu symbol logic dikerjakan mengikuti pakem peta Karnaugh menyederhanakan ekspresi Boolean sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data symbol logic dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga symbol logic harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam contoh penerapan gagasan symbol logic. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang symbol logic") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam symbol logic") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang symbol logic" sebagai bekal masuk; tanpa bekal itu, symbol logic kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam symbol logic", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Elektronika, Semikonduktor, dan Mikroelektronika, subbab ini menempati simpul yang menghubungkan contoh penerapan gagasan symbol logic dengan pakem tabel kebenaran mendahului penyederhanaan rangkaian; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada symbol logic, kekeliruan khas pembaca adalah tertukar antara symbol logic dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>G. Perbandingan dengan pendekatan lain dalam symbol logic</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan symbol logic secara tepat dalam rangkaian contoh penerapan gagasan symbol logic. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai symbol logic — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam symbol logic dalam contoh penerapan gagasan symbol logic</li>
    <li>Kerangka: hukum De Morgan menukar AND-OR lewat inversi; dimensi hitung terkait: flip-flop menyimpan satu bit; register dan counter dibangun darinya</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah symbol logic, dibaca persis dalam pakem kelompok Elektronika Digital dan Sistem Logika: multiplexer memilih satu dari banyak masukan. Pembaca dikenalkan pada kosakata pokoknya — symbol logic — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di contoh penerapan gagasan symbol logic, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: encoder dan decoder saling berkebalikan fungsi. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks symbol logic.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada symbol logic, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang contoh penerapan gagasan symbol logic yang memuat symbol logic: diketahui dan ditanyakan ditulis lebih dulu, pakem tabel kebenaran mendahului penyederhanaan rangkaian diterapkan pada symbol logic baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada symbol logic diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada symbol logic, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini contoh penerapan gagasan symbol logic dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan symbol logic") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan symbol logic" sebagai bekal masuk; tanpa bekal itu, symbol logic kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal contoh penerapan gagasan symbol logic untuk dipakai pada bab berikutnya, "Model teoretis untuk symbol logic". Pada peta cabang Elektronika, Semikonduktor, dan Mikroelektronika, pokok ini bertumpu pada pakem flip-flop menyimpan satu bit; register dan counter dibangun darinya dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 19: Model teoretis untuk symbol logic</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Gerbang Logika Dasar: NAND sebagai Gerbang Universal" (Bidang Kelistrikan, cabang Elektronika, Semikonduktor, dan Mikroelektronika, kelompok Elektronika Digital dan Sistem Logika). Isi bab bergerak melalui bukti, data, dan contoh pendukung symbol logic; Penerapan symbol logic pada kasus nyata; Pertanyaan terbuka terkait symbol logic; Teknik pengukuran yang terkait dengan symbol logic. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan model teoretis untuk symbol logic sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Bukti, data, dan contoh pendukung symbol logic</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan symbol logic secara tepat dalam rangkaian model teoretis untuk symbol logic. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok symbol logic tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam model teoretis untuk symbol logic</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung symbol logic pada subbab ini</li>
    <li>Kerangka: multiplexer memilih satu dari banyak masukan; kerangka kerja terkait: peta Karnaugh menyederhanakan ekspresi Boolean</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: symbol logic dipahami mengikuti pakem kelompok Elektronika Digital dan Sistem Logika — flip-flop menyimpan satu bit; register dan counter dibangun darinya. Istilah penyusunnya — symbol logic — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam model teoretis untuk symbol logic. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada symbol logic bertumpu pada pakem kelompok ini: tabel kebenaran mendahului penyederhanaan rangkaian. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal symbol logic dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi model teoretis untuk symbol logic diambil kasus yang memuat symbol logic, lalu symbol logic dikerjakan mengikuti pakem encoder dan decoder saling berkebalikan fungsi sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data symbol logic dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga symbol logic harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam model teoretis untuk symbol logic. Ruang subbab berikutnya ("Penerapan symbol logic pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, symbol logic meletakkan bekal bagi seluruh rangkaian model teoretis untuk symbol logic. Ke depan, hasilnya diteruskan ke "Penerapan symbol logic pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Elektronika, Semikonduktor, dan Mikroelektronika, subbab ini menempati simpul yang menghubungkan model teoretis untuk symbol logic dengan pakem multiplexer memilih satu dari banyak masukan; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>B. Penerapan symbol logic pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan symbol logic secara tepat dalam rangkaian model teoretis untuk symbol logic. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil symbol logic dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan symbol logic pada kasus nyata dalam model teoretis untuk symbol logic</li>
    <li>Kerangka: flip-flop menyimpan satu bit; register dan counter dibangun darinya; dimensi hitung terkait: tabel kebenaran mendahului penyederhanaan rangkaian</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti symbol logic sebagaimana dirumuskan pakem kelompok Elektronika Digital dan Sistem Logika: peta Karnaugh menyederhanakan ekspresi Boolean. Unsur istilah yang menyusunnya (symbol logic) diurai lebih dulu, sebab kekeliruan pada model teoretis untuk symbol logic umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur symbol logic diringkas oleh pakem kelompok berikut: NAND dan NOR adalah gerbang universal. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi symbol logic pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus symbol logic dari awal sampai akhir: rumusan soal, penerapan pakem hukum De Morgan menukar AND-OR lewat inversi pada symbol logic, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data symbol logic yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang symbol logic dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam model teoretis untuk symbol logic. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung symbol logic") dan subbab berikutnya ("Pertanyaan terbuka terkait symbol logic") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung symbol logic" sebagai bekal masuk; tanpa bekal itu, symbol logic kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait symbol logic", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Elektronika, Semikonduktor, dan Mikroelektronika ditopang oleh pakem tabel kebenaran mendahului penyederhanaan rangkaian; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil symbol logic sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada symbol logic rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam model teoretis untuk symbol logic. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem NAND dan NOR adalah gerbang universal, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>C. Pertanyaan terbuka terkait symbol logic</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan symbol logic secara tepat dalam rangkaian model teoretis untuk symbol logic. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok symbol logic tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait symbol logic dalam model teoretis untuk symbol logic</li>
    <li>Kerangka: flip-flop menyimpan satu bit; register dan counter dibangun darinya; dimensi hitung terkait: hukum De Morgan menukar AND-OR lewat inversi</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: symbol logic dipahami mengikuti pakem kelompok Elektronika Digital dan Sistem Logika — hukum De Morgan menukar AND-OR lewat inversi. Unsur istilah yang menyusunnya (symbol logic) diurai lebih dulu, sebab kekeliruan pada model teoretis untuk symbol logic umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada symbol logic bertumpu pada pakem kelompok ini: flip-flop menyimpan satu bit; register dan counter dibangun darinya. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal symbol logic dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi model teoretis untuk symbol logic diambil kasus yang memuat symbol logic, lalu symbol logic dikerjakan mengikuti pakem tabel kebenaran mendahului penyederhanaan rangkaian sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data symbol logic dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga symbol logic harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam model teoretis untuk symbol logic. Ruang subbab sebelumnya ("Penerapan symbol logic pada kasus nyata") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan symbol logic") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan symbol logic pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, symbol logic kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan symbol logic", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Elektronika, Semikonduktor, dan Mikroelektronika, subbab ini menempati simpul yang menghubungkan model teoretis untuk symbol logic dengan pakem NAND dan NOR adalah gerbang universal; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>D. Teknik pengukuran yang terkait dengan symbol logic</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan symbol logic secara tepat dalam rangkaian model teoretis untuk symbol logic. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai symbol logic — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan symbol logic dalam model teoretis untuk symbol logic</li>
    <li>Kerangka: encoder dan decoder saling berkebalikan fungsi; dimensi hitung terkait: multiplexer memilih satu dari banyak masukan</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: symbol logic dipahami mengikuti pakem kelompok Elektronika Digital dan Sistem Logika — NAND dan NOR adalah gerbang universal. Istilah penyusunnya — symbol logic — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam model teoretis untuk symbol logic. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada symbol logic bertumpu pada pakem kelompok ini: encoder dan decoder saling berkebalikan fungsi. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal symbol logic dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi model teoretis untuk symbol logic diambil kasus yang memuat symbol logic, lalu symbol logic dikerjakan mengikuti pakem flip-flop menyimpan satu bit; register dan counter dibangun darinya sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data symbol logic dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga symbol logic harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam model teoretis untuk symbol logic. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait symbol logic") dan subbab berikutnya ("Sintesis sementara mengenai symbol logic") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait symbol logic" sebagai bekal masuk; tanpa bekal itu, symbol logic kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai symbol logic", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Elektronika, Semikonduktor, dan Mikroelektronika, subbab ini menempati simpul yang menghubungkan model teoretis untuk symbol logic dengan pakem multiplexer memilih satu dari banyak masukan; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada symbol logic, kekeliruan khas pembaca adalah tertukar antara symbol logic dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>E. Sintesis sementara mengenai symbol logic</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan symbol logic secara tepat dalam rangkaian model teoretis untuk symbol logic. Pada akhir subbab, pembaca sanggup membedakan symbol logic dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam model teoretis untuk symbol logic.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai symbol logic dalam model teoretis untuk symbol logic</li>
    <li>Kerangka: peta Karnaugh menyederhanakan ekspresi Boolean; kerangka kerja terkait: encoder dan decoder saling berkebalikan fungsi</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: symbol logic dipahami mengikuti pakem kelompok Elektronika Digital dan Sistem Logika — tabel kebenaran mendahului penyederhanaan rangkaian. Istilah penyusunnya — symbol logic — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam model teoretis untuk symbol logic. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada symbol logic bertumpu pada pakem kelompok ini: flip-flop menyimpan satu bit; register dan counter dibangun darinya. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal symbol logic dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi model teoretis untuk symbol logic diambil kasus yang memuat symbol logic, lalu symbol logic dikerjakan mengikuti pakem NAND dan NOR adalah gerbang universal sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data symbol logic dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga symbol logic harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam model teoretis untuk symbol logic. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan symbol logic") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan symbol logic" sebagai bekal masuk; tanpa bekal itu, symbol logic kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal model teoretis untuk symbol logic untuk dipakai pada bab berikutnya, "Bukti dan data mengenai tabel kebenaran". Dalam susunan cabang Elektronika, Semikonduktor, dan Mikroelektronika, subbab ini menempati simpul yang menghubungkan model teoretis untuk symbol logic dengan pakem hukum De Morgan menukar AND-OR lewat inversi; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 20: Bukti dan data mengenai tabel kebenaran</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Gerbang Logika Dasar: NAND sebagai Gerbang Universal" (Bidang Kelistrikan, cabang Elektronika, Semikonduktor, dan Mikroelektronika, kelompok Elektronika Digital dan Sistem Logika). Isi bab bergerak melalui mekanisme tabel kebenaran langkah demi langkah; Bukti, data, dan contoh pendukung tabel kebenaran; Penerapan tabel kebenaran pada kasus nyata; Batas keabsahan dan kegagalan model tabel kebenaran. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan bukti dan data mengenai tabel kebenaran sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Mekanisme tabel kebenaran langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan tabel kebenaran secara tepat dalam rangkaian bukti dan data mengenai tabel kebenaran. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai tabel kebenaran — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme tabel kebenaran langkah demi langkah dalam bukti dan data mengenai tabel kebenaran</li>
    <li>Kerangka: multiplexer memilih satu dari banyak masukan; kerangka kerja terkait: encoder dan decoder saling berkebalikan fungsi</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti tabel kebenaran sebagaimana dirumuskan pakem kelompok Elektronika Digital dan Sistem Logika: tabel kebenaran mendahului penyederhanaan rangkaian. Istilah penyusunnya — tabel kebenaran — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam bukti dan data mengenai tabel kebenaran. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur tabel kebenaran diringkas oleh pakem kelompok berikut: NAND dan NOR adalah gerbang universal. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi tabel kebenaran pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus tabel kebenaran dari awal sampai akhir: rumusan soal, penerapan pakem flip-flop menyimpan satu bit; register dan counter dibangun darinya pada tabel kebenaran, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data tabel kebenaran yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang tabel kebenaran dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam bukti dan data mengenai tabel kebenaran. Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung tabel kebenaran") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, tabel kebenaran meletakkan bekal bagi seluruh rangkaian bukti dan data mengenai tabel kebenaran. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung tabel kebenaran", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Elektronika, Semikonduktor, dan Mikroelektronika ditopang oleh pakem multiplexer memilih satu dari banyak masukan; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil tabel kebenaran sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada tabel kebenaran rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam bukti dan data mengenai tabel kebenaran. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem NAND dan NOR adalah gerbang universal, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung tabel kebenaran</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan tabel kebenaran secara tepat dalam rangkaian bukti dan data mengenai tabel kebenaran. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai tabel kebenaran — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam bukti dan data mengenai tabel kebenaran</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung tabel kebenaran pada subbab ini</li>
    <li>Kerangka: peta Karnaugh menyederhanakan ekspresi Boolean; kerangka kerja terkait: encoder dan decoder saling berkebalikan fungsi</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: tabel kebenaran dipahami mengikuti pakem kelompok Elektronika Digital dan Sistem Logika — tabel kebenaran mendahului penyederhanaan rangkaian. Pembaca dikenalkan pada kosakata pokoknya — tabel kebenaran — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di bukti dan data mengenai tabel kebenaran, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada tabel kebenaran bertumpu pada pakem kelompok ini: flip-flop menyimpan satu bit; register dan counter dibangun darinya. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal tabel kebenaran dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi bukti dan data mengenai tabel kebenaran diambil kasus yang memuat tabel kebenaran, lalu tabel kebenaran dikerjakan mengikuti pakem NAND dan NOR adalah gerbang universal sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data tabel kebenaran dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga tabel kebenaran harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam bukti dan data mengenai tabel kebenaran. Ruang subbab sebelumnya ("Mekanisme tabel kebenaran langkah demi langkah") dan subbab berikutnya ("Penerapan tabel kebenaran pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme tabel kebenaran langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, tabel kebenaran kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan tabel kebenaran pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Elektronika, Semikonduktor, dan Mikroelektronika, subbab ini menempati simpul yang menghubungkan bukti dan data mengenai tabel kebenaran dengan pakem encoder dan decoder saling berkebalikan fungsi; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>C. Penerapan tabel kebenaran pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan tabel kebenaran secara tepat dalam rangkaian bukti dan data mengenai tabel kebenaran. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil tabel kebenaran dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan tabel kebenaran pada kasus nyata dalam bukti dan data mengenai tabel kebenaran</li>
    <li>Kerangka: tabel kebenaran mendahului penyederhanaan rangkaian; dimensi hitung terkait: encoder dan decoder saling berkebalikan fungsi</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: tabel kebenaran dipahami mengikuti pakem kelompok Elektronika Digital dan Sistem Logika — tabel kebenaran mendahului penyederhanaan rangkaian. Pembaca dikenalkan pada kosakata pokoknya — tabel kebenaran — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di bukti dan data mengenai tabel kebenaran, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada tabel kebenaran bertumpu pada pakem kelompok ini: flip-flop menyimpan satu bit; register dan counter dibangun darinya. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal tabel kebenaran dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi bukti dan data mengenai tabel kebenaran diambil kasus yang memuat tabel kebenaran, lalu tabel kebenaran dikerjakan mengikuti pakem encoder dan decoder saling berkebalikan fungsi sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data tabel kebenaran dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga tabel kebenaran harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam bukti dan data mengenai tabel kebenaran. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung tabel kebenaran") dan subbab berikutnya ("Batas keabsahan dan kegagalan model tabel kebenaran") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung tabel kebenaran" sebagai bekal masuk; tanpa bekal itu, tabel kebenaran kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model tabel kebenaran", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Elektronika, Semikonduktor, dan Mikroelektronika, subbab ini menempati simpul yang menghubungkan bukti dan data mengenai tabel kebenaran dengan pakem NAND dan NOR adalah gerbang universal; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada tabel kebenaran, kekeliruan khas pembaca adalah tertukar antara tabel kebenaran dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>D. Batas keabsahan dan kegagalan model tabel kebenaran</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan tabel kebenaran secara tepat dalam rangkaian bukti dan data mengenai tabel kebenaran. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil tabel kebenaran dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam bukti dan data mengenai tabel kebenaran</li>
    <li>Pokok kegagalan model tabel kebenaran pada subbab ini</li>
    <li>Kerangka: encoder dan decoder saling berkebalikan fungsi; kerangka kerja terkait: peta Karnaugh menyederhanakan ekspresi Boolean</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah tabel kebenaran, dibaca persis dalam pakem kelompok Elektronika Digital dan Sistem Logika: tabel kebenaran mendahului penyederhanaan rangkaian. Pembaca dikenalkan pada kosakata pokoknya — tabel kebenaran — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di bukti dan data mengenai tabel kebenaran, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: NAND dan NOR adalah gerbang universal. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks tabel kebenaran.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada tabel kebenaran, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang bukti dan data mengenai tabel kebenaran yang memuat tabel kebenaran: diketahui dan ditanyakan ditulis lebih dulu, pakem encoder dan decoder saling berkebalikan fungsi diterapkan pada tabel kebenaran baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada tabel kebenaran diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada tabel kebenaran, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam bukti dan data mengenai tabel kebenaran. Ruang subbab sebelumnya ("Penerapan tabel kebenaran pada kasus nyata") dan subbab berikutnya ("Salah tafsir yang lazim mengenai tabel kebenaran") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan tabel kebenaran pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, tabel kebenaran kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai tabel kebenaran", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Elektronika, Semikonduktor, dan Mikroelektronika, pokok ini bertumpu pada pakem hukum De Morgan menukar AND-OR lewat inversi dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>E. Salah tafsir yang lazim mengenai tabel kebenaran</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan tabel kebenaran secara tepat dalam rangkaian bukti dan data mengenai tabel kebenaran. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai tabel kebenaran — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai tabel kebenaran dalam bukti dan data mengenai tabel kebenaran</li>
    <li>Kerangka: encoder dan decoder saling berkebalikan fungsi; dimensi hitung terkait: multiplexer memilih satu dari banyak masukan</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti tabel kebenaran sebagaimana dirumuskan pakem kelompok Elektronika Digital dan Sistem Logika: tabel kebenaran mendahului penyederhanaan rangkaian. Pembaca dikenalkan pada kosakata pokoknya — tabel kebenaran — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di bukti dan data mengenai tabel kebenaran, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur tabel kebenaran diringkas oleh pakem kelompok berikut: hukum De Morgan menukar AND-OR lewat inversi. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi tabel kebenaran pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus tabel kebenaran dari awal sampai akhir: rumusan soal, penerapan pakem encoder dan decoder saling berkebalikan fungsi pada tabel kebenaran, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data tabel kebenaran yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang tabel kebenaran dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini bukti dan data mengenai tabel kebenaran dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model tabel kebenaran") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan tabel kebenaran") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model tabel kebenaran" sebagai bekal masuk; tanpa bekal itu, tabel kebenaran kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan tabel kebenaran", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Elektronika, Semikonduktor, dan Mikroelektronika ditopang oleh pakem multiplexer memilih satu dari banyak masukan; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil tabel kebenaran sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada tabel kebenaran rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam bukti dan data mengenai tabel kebenaran. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem hukum De Morgan menukar AND-OR lewat inversi, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>F. Teknik pengukuran yang terkait dengan tabel kebenaran</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan tabel kebenaran secara tepat dalam rangkaian bukti dan data mengenai tabel kebenaran. Pada akhir subbab, pembaca sanggup membedakan tabel kebenaran dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam bukti dan data mengenai tabel kebenaran.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan tabel kebenaran dalam bukti dan data mengenai tabel kebenaran</li>
    <li>Kerangka: tabel kebenaran mendahului penyederhanaan rangkaian; dimensi hitung terkait: flip-flop menyimpan satu bit; register dan counter dibangun darinya</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah tabel kebenaran, dibaca persis dalam pakem kelompok Elektronika Digital dan Sistem Logika: tabel kebenaran mendahului penyederhanaan rangkaian. Unsur istilah yang menyusunnya (tabel kebenaran) diurai lebih dulu, sebab kekeliruan pada bukti dan data mengenai tabel kebenaran umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: NAND dan NOR adalah gerbang universal. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks tabel kebenaran.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada tabel kebenaran, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang bukti dan data mengenai tabel kebenaran yang memuat tabel kebenaran: diketahui dan ditanyakan ditulis lebih dulu, pakem hukum De Morgan menukar AND-OR lewat inversi diterapkan pada tabel kebenaran baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada tabel kebenaran diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada tabel kebenaran, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam bukti dan data mengenai tabel kebenaran. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai tabel kebenaran") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam tabel kebenaran") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai tabel kebenaran" sebagai bekal masuk; tanpa bekal itu, tabel kebenaran kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam tabel kebenaran", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Elektronika, Semikonduktor, dan Mikroelektronika, pokok ini bertumpu pada pakem encoder dan decoder saling berkebalikan fungsi dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada tabel kebenaran ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (NAND dan NOR adalah gerbang universal); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>G. Perbandingan dengan pendekatan lain dalam tabel kebenaran</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan tabel kebenaran secara tepat dalam rangkaian bukti dan data mengenai tabel kebenaran. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai tabel kebenaran — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam tabel kebenaran dalam bukti dan data mengenai tabel kebenaran</li>
    <li>Kerangka: multiplexer memilih satu dari banyak masukan; dimensi hitung terkait: hukum De Morgan menukar AND-OR lewat inversi</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: tabel kebenaran dipahami mengikuti pakem kelompok Elektronika Digital dan Sistem Logika — tabel kebenaran mendahului penyederhanaan rangkaian. Istilah penyusunnya — tabel kebenaran — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam bukti dan data mengenai tabel kebenaran. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada tabel kebenaran bertumpu pada pakem kelompok ini: hukum De Morgan menukar AND-OR lewat inversi. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal tabel kebenaran dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi bukti dan data mengenai tabel kebenaran diambil kasus yang memuat tabel kebenaran, lalu tabel kebenaran dikerjakan mengikuti pakem encoder dan decoder saling berkebalikan fungsi sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data tabel kebenaran dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga tabel kebenaran harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam bukti dan data mengenai tabel kebenaran. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan tabel kebenaran") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan tabel kebenaran" sebagai bekal masuk; tanpa bekal itu, tabel kebenaran kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal bukti dan data mengenai tabel kebenaran untuk dipakai pada bab berikutnya, "Perbandingan pendekatan dalam memahami universal gate (NAND/NOR)". Dalam susunan cabang Elektronika, Semikonduktor, dan Mikroelektronika, subbab ini menempati simpul yang menghubungkan bukti dan data mengenai tabel kebenaran dengan pakem flip-flop menyimpan satu bit; register dan counter dibangun darinya; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 21: Perbandingan pendekatan dalam memahami universal gate (NAND/NOR)</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Gerbang Logika Dasar: NAND sebagai Gerbang Universal" (Bidang Kelistrikan, cabang Elektronika, Semikonduktor, dan Mikroelektronika, kelompok Elektronika Digital dan Sistem Logika). Isi bab bergerak melalui pengertian universal gate (NAND/NOR) dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar universal gate (NAND/NOR); Penerapan universal gate (NAND/NOR) pada kasus nyata; Batas keabsahan dan kegagalan model universal gate (NAND/NOR). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan perbandingan pendekatan dalam memahami universal gate (NAND/NOR) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian universal gate (NAND/NOR) dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan universal gate (NAND/NOR) secara tepat dalam rangkaian perbandingan pendekatan dalam memahami universal gate (NAND/NOR). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil universal gate (NAND/NOR) dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian universal gate (NAND/NOR) dalam perbandingan pendekatan dalam memahami universal gate (NAND/NOR)</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: peta Karnaugh menyederhanakan ekspresi Boolean; dimensi hitung terkait: multiplexer memilih satu dari banyak masukan</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti universal gate (NAND/NOR) sebagaimana dirumuskan pakem kelompok Elektronika Digital dan Sistem Logika: NAND dan NOR adalah gerbang universal. Pembaca dikenalkan pada kosakata pokoknya — universal gate (NAND/NOR) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di perbandingan pendekatan dalam memahami universal gate (NAND/NOR), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur universal gate (NAND/NOR) diringkas oleh pakem kelompok berikut: flip-flop menyimpan satu bit; register dan counter dibangun darinya. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi universal gate (NAND/NOR) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus universal gate (NAND/NOR) dari awal sampai akhir: rumusan soal, penerapan pakem peta Karnaugh menyederhanakan ekspresi Boolean pada universal gate (NAND/NOR), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data universal gate (NAND/NOR) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang universal gate (NAND/NOR) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini perbandingan pendekatan dalam memahami universal gate (NAND/NOR) dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar universal gate (NAND/NOR)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, universal gate (NAND/NOR) meletakkan bekal bagi seluruh rangkaian perbandingan pendekatan dalam memahami universal gate (NAND/NOR). Ke depan, hasilnya diteruskan ke "Besaran penentu dan hubungan dasar universal gate (NAND/NOR)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Elektronika, Semikonduktor, dan Mikroelektronika ditopang oleh pakem tabel kebenaran mendahului penyederhanaan rangkaian; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil universal gate (NAND/NOR) sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar universal gate (NAND/NOR)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan universal gate (NAND/NOR) secara tepat dalam rangkaian perbandingan pendekatan dalam memahami universal gate (NAND/NOR). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil universal gate (NAND/NOR) dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam perbandingan pendekatan dalam memahami universal gate (NAND/NOR)</li>
    <li>Pokok hubungan dasar universal gate (NAND/NOR) pada subbab ini</li>
    <li>Kerangka: flip-flop menyimpan satu bit; register dan counter dibangun darinya; dimensi hitung terkait: encoder dan decoder saling berkebalikan fungsi</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti universal gate (NAND/NOR) sebagaimana dirumuskan pakem kelompok Elektronika Digital dan Sistem Logika: NAND dan NOR adalah gerbang universal. Unsur istilah yang menyusunnya (universal gate (NAND/NOR)) diurai lebih dulu, sebab kekeliruan pada perbandingan pendekatan dalam memahami universal gate (NAND/NOR) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur universal gate (NAND/NOR) diringkas oleh pakem kelompok berikut: tabel kebenaran mendahului penyederhanaan rangkaian. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi universal gate (NAND/NOR) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus universal gate (NAND/NOR) dari awal sampai akhir: rumusan soal, penerapan pakem peta Karnaugh menyederhanakan ekspresi Boolean pada universal gate (NAND/NOR), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data universal gate (NAND/NOR) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang universal gate (NAND/NOR) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam perbandingan pendekatan dalam memahami universal gate (NAND/NOR). Ruang subbab sebelumnya ("Pengertian universal gate (NAND/NOR) dan kedudukannya dalam bab ini") dan subbab berikutnya ("Penerapan universal gate (NAND/NOR) pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian universal gate (NAND/NOR) dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, universal gate (NAND/NOR) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan universal gate (NAND/NOR) pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Elektronika, Semikonduktor, dan Mikroelektronika ditopang oleh pakem multiplexer memilih satu dari banyak masukan; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil universal gate (NAND/NOR) sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada universal gate (NAND/NOR) rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam perbandingan pendekatan dalam memahami universal gate (NAND/NOR). Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem tabel kebenaran mendahului penyederhanaan rangkaian, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>C. Penerapan universal gate (NAND/NOR) pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan universal gate (NAND/NOR) secara tepat dalam rangkaian perbandingan pendekatan dalam memahami universal gate (NAND/NOR). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil universal gate (NAND/NOR) dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan universal gate (NAND/NOR) pada kasus nyata dalam perbandingan pendekatan dalam memahami universal gate (NAND/NOR)</li>
    <li>Kerangka: peta Karnaugh menyederhanakan ekspresi Boolean; kerangka kerja terkait: encoder dan decoder saling berkebalikan fungsi</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: universal gate (NAND/NOR) dipahami mengikuti pakem kelompok Elektronika Digital dan Sistem Logika — NAND dan NOR adalah gerbang universal. Istilah penyusunnya — universal gate (NAND/NOR) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam perbandingan pendekatan dalam memahami universal gate (NAND/NOR). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada universal gate (NAND/NOR) bertumpu pada pakem kelompok ini: encoder dan decoder saling berkebalikan fungsi. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal universal gate (NAND/NOR) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi perbandingan pendekatan dalam memahami universal gate (NAND/NOR) diambil kasus yang memuat universal gate (NAND/NOR), lalu universal gate (NAND/NOR) dikerjakan mengikuti pakem flip-flop menyimpan satu bit; register dan counter dibangun darinya sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data universal gate (NAND/NOR) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga universal gate (NAND/NOR) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam perbandingan pendekatan dalam memahami universal gate (NAND/NOR). Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar universal gate (NAND/NOR)") dan subbab berikutnya ("Batas keabsahan dan kegagalan model universal gate (NAND/NOR)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar universal gate (NAND/NOR)" sebagai bekal masuk; tanpa bekal itu, universal gate (NAND/NOR) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model universal gate (NAND/NOR)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Elektronika, Semikonduktor, dan Mikroelektronika, subbab ini menempati simpul yang menghubungkan perbandingan pendekatan dalam memahami universal gate (NAND/NOR) dengan pakem tabel kebenaran mendahului penyederhanaan rangkaian; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada universal gate (NAND/NOR), kekeliruan khas pembaca adalah tertukar antara universal gate (NAND/NOR) dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>D. Batas keabsahan dan kegagalan model universal gate (NAND/NOR)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan universal gate (NAND/NOR) secara tepat dalam rangkaian perbandingan pendekatan dalam memahami universal gate (NAND/NOR). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai universal gate (NAND/NOR) — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam perbandingan pendekatan dalam memahami universal gate (NAND/NOR)</li>
    <li>Pokok kegagalan model universal gate (NAND/NOR) pada subbab ini</li>
    <li>Kerangka: hukum De Morgan menukar AND-OR lewat inversi; kerangka kerja terkait: flip-flop menyimpan satu bit; register dan counter dibangun darinya</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti universal gate (NAND/NOR) sebagaimana dirumuskan pakem kelompok Elektronika Digital dan Sistem Logika: NAND dan NOR adalah gerbang universal. Istilah penyusunnya — universal gate (NAND/NOR) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam perbandingan pendekatan dalam memahami universal gate (NAND/NOR). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur universal gate (NAND/NOR) diringkas oleh pakem kelompok berikut: peta Karnaugh menyederhanakan ekspresi Boolean. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi universal gate (NAND/NOR) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus universal gate (NAND/NOR) dari awal sampai akhir: rumusan soal, penerapan pakem encoder dan decoder saling berkebalikan fungsi pada universal gate (NAND/NOR), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data universal gate (NAND/NOR) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang universal gate (NAND/NOR) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam perbandingan pendekatan dalam memahami universal gate (NAND/NOR). Ruang subbab sebelumnya ("Penerapan universal gate (NAND/NOR) pada kasus nyata") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam universal gate (NAND/NOR)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan universal gate (NAND/NOR) pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, universal gate (NAND/NOR) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam universal gate (NAND/NOR)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Elektronika, Semikonduktor, dan Mikroelektronika ditopang oleh pakem flip-flop menyimpan satu bit; register dan counter dibangun darinya; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil universal gate (NAND/NOR) sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>E. Perbandingan dengan pendekatan lain dalam universal gate (NAND/NOR)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan universal gate (NAND/NOR) secara tepat dalam rangkaian perbandingan pendekatan dalam memahami universal gate (NAND/NOR). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil universal gate (NAND/NOR) dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam universal gate (NAND/NOR) dalam perbandingan pendekatan dalam memahami universal gate (NAND/NOR)</li>
    <li>Kerangka: encoder dan decoder saling berkebalikan fungsi; kerangka kerja terkait: tabel kebenaran mendahului penyederhanaan rangkaian</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: universal gate (NAND/NOR) dipahami mengikuti pakem kelompok Elektronika Digital dan Sistem Logika — NAND dan NOR adalah gerbang universal. Istilah penyusunnya — universal gate (NAND/NOR) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam perbandingan pendekatan dalam memahami universal gate (NAND/NOR). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada universal gate (NAND/NOR) bertumpu pada pakem kelompok ini: flip-flop menyimpan satu bit; register dan counter dibangun darinya. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal universal gate (NAND/NOR) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi perbandingan pendekatan dalam memahami universal gate (NAND/NOR) diambil kasus yang memuat universal gate (NAND/NOR), lalu universal gate (NAND/NOR) dikerjakan mengikuti pakem hukum De Morgan menukar AND-OR lewat inversi sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data universal gate (NAND/NOR) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga universal gate (NAND/NOR) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam perbandingan pendekatan dalam memahami universal gate (NAND/NOR). Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model universal gate (NAND/NOR)") dan subbab berikutnya ("Sintesis sementara mengenai universal gate (NAND/NOR)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model universal gate (NAND/NOR)" sebagai bekal masuk; tanpa bekal itu, universal gate (NAND/NOR) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai universal gate (NAND/NOR)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Elektronika, Semikonduktor, dan Mikroelektronika, subbab ini menempati simpul yang menghubungkan perbandingan pendekatan dalam memahami universal gate (NAND/NOR) dengan pakem tabel kebenaran mendahului penyederhanaan rangkaian; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>F. Sintesis sementara mengenai universal gate (NAND/NOR)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan universal gate (NAND/NOR) secara tepat dalam rangkaian perbandingan pendekatan dalam memahami universal gate (NAND/NOR). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok universal gate (NAND/NOR) tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai universal gate (NAND/NOR) dalam perbandingan pendekatan dalam memahami universal gate (NAND/NOR)</li>
    <li>Kerangka: peta Karnaugh menyederhanakan ekspresi Boolean; kerangka kerja terkait: NAND dan NOR adalah gerbang universal</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: universal gate (NAND/NOR) dipahami mengikuti pakem kelompok Elektronika Digital dan Sistem Logika — NAND dan NOR adalah gerbang universal. Unsur istilah yang menyusunnya (universal gate (NAND/NOR)) diurai lebih dulu, sebab kekeliruan pada perbandingan pendekatan dalam memahami universal gate (NAND/NOR) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada universal gate (NAND/NOR) bertumpu pada pakem kelompok ini: flip-flop menyimpan satu bit; register dan counter dibangun darinya. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal universal gate (NAND/NOR) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi perbandingan pendekatan dalam memahami universal gate (NAND/NOR) diambil kasus yang memuat universal gate (NAND/NOR), lalu universal gate (NAND/NOR) dikerjakan mengikuti pakem multiplexer memilih satu dari banyak masukan sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data universal gate (NAND/NOR) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga universal gate (NAND/NOR) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini perbandingan pendekatan dalam memahami universal gate (NAND/NOR) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam universal gate (NAND/NOR)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Perbandingan dengan pendekatan lain dalam universal gate (NAND/NOR)" sebagai bekal masuk; tanpa bekal itu, universal gate (NAND/NOR) kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal perbandingan pendekatan dalam memahami universal gate (NAND/NOR) untuk dipakai pada bab berikutnya, "Besaran dan hubungan kunci pada implementasi CMOS dan TTL". Dalam susunan cabang Elektronika, Semikonduktor, dan Mikroelektronika, subbab ini menempati simpul yang menghubungkan perbandingan pendekatan dalam memahami universal gate (NAND/NOR) dengan pakem peta Karnaugh menyederhanakan ekspresi Boolean; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 22: Besaran dan hubungan kunci pada implementasi CMOS dan TTL</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Gerbang Logika Dasar: NAND sebagai Gerbang Universal" (Bidang Kelistrikan, cabang Elektronika, Semikonduktor, dan Mikroelektronika, kelompok Elektronika Digital dan Sistem Logika). Isi bab bergerak melalui pengertian implementasi CMOS dan TTL dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar implementasi CMOS dan TTL; Mekanisme implementasi CMOS dan TTL langkah demi langkah; Bukti, data, dan contoh pendukung implementasi CMOS dan TTL. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan besaran dan hubungan kunci pada implementasi CMOS dan TTL sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian implementasi CMOS dan TTL dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan implementasi CMOS dan TTL secara tepat dalam rangkaian besaran dan hubungan kunci pada implementasi CMOS dan TTL. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok implementasi CMOS tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian implementasi CMOS dalam besaran dan hubungan kunci pada implementasi CMOS dan TTL</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: multiplexer memilih satu dari banyak masukan; kerangka kerja terkait: encoder dan decoder saling berkebalikan fungsi</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti implementasi CMOS dan TTL sebagaimana dirumuskan pakem kelompok Elektronika Digital dan Sistem Logika: encoder dan decoder saling berkebalikan fungsi. Istilah penyusunnya — implementasi CMOS — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam besaran dan hubungan kunci pada implementasi CMOS dan TTL. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur implementasi CMOS dan TTL diringkas oleh pakem kelompok berikut: flip-flop menyimpan satu bit; register dan counter dibangun darinya. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi implementasi CMOS dan TTL pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus implementasi CMOS dari awal sampai akhir: rumusan soal, penerapan pakem NAND dan NOR adalah gerbang universal pada implementasi CMOS dan TTL, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data implementasi CMOS yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang implementasi CMOS dan TTL dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam besaran dan hubungan kunci pada implementasi CMOS dan TTL. Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar implementasi CMOS dan TTL") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, implementasi CMOS dan TTL meletakkan bekal bagi seluruh rangkaian besaran dan hubungan kunci pada implementasi CMOS dan TTL. Ke depan, hasilnya diteruskan ke "Besaran penentu dan hubungan dasar implementasi CMOS dan TTL", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Elektronika, Semikonduktor, dan Mikroelektronika ditopang oleh pakem tabel kebenaran mendahului penyederhanaan rangkaian; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil implementasi CMOS dan TTL sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar implementasi CMOS dan TTL</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan implementasi CMOS dan TTL secara tepat dalam rangkaian besaran dan hubungan kunci pada implementasi CMOS dan TTL. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok implementasi CMOS tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam besaran dan hubungan kunci pada implementasi CMOS dan TTL</li>
    <li>Pokok hubungan dasar implementasi CMOS pada subbab ini</li>
    <li>Kerangka: encoder dan decoder saling berkebalikan fungsi; dimensi hitung terkait: tabel kebenaran mendahului penyederhanaan rangkaian</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti implementasi CMOS dan TTL sebagaimana dirumuskan pakem kelompok Elektronika Digital dan Sistem Logika: multiplexer memilih satu dari banyak masukan. Unsur istilah yang menyusunnya (implementasi CMOS) diurai lebih dulu, sebab kekeliruan pada besaran dan hubungan kunci pada implementasi CMOS dan TTL umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur implementasi CMOS dan TTL diringkas oleh pakem kelompok berikut: encoder dan decoder saling berkebalikan fungsi. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi implementasi CMOS dan TTL pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus implementasi CMOS dari awal sampai akhir: rumusan soal, penerapan pakem NAND dan NOR adalah gerbang universal pada implementasi CMOS dan TTL, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data implementasi CMOS yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang implementasi CMOS dan TTL dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam besaran dan hubungan kunci pada implementasi CMOS dan TTL. Ruang subbab sebelumnya ("Pengertian implementasi CMOS dan TTL dan kedudukannya dalam bab ini") dan subbab berikutnya ("Mekanisme implementasi CMOS dan TTL langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian implementasi CMOS dan TTL dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, implementasi CMOS dan TTL kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Mekanisme implementasi CMOS dan TTL langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Elektronika, Semikonduktor, dan Mikroelektronika ditopang oleh pakem peta Karnaugh menyederhanakan ekspresi Boolean; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil implementasi CMOS dan TTL sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada implementasi CMOS dan TTL rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam besaran dan hubungan kunci pada implementasi CMOS dan TTL. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem encoder dan decoder saling berkebalikan fungsi, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>C. Mekanisme implementasi CMOS dan TTL langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan implementasi CMOS dan TTL secara tepat dalam rangkaian besaran dan hubungan kunci pada implementasi CMOS dan TTL. Pada akhir subbab, pembaca sanggup membedakan implementasi CMOS dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam besaran dan hubungan kunci pada implementasi CMOS dan TTL.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme implementasi CMOS dalam besaran dan hubungan kunci pada implementasi CMOS dan TTL</li>
    <li>Pokok TTL langkah demi langkah pada subbab ini</li>
    <li>Kerangka: flip-flop menyimpan satu bit; register dan counter dibangun darinya; kerangka kerja terkait: hukum De Morgan menukar AND-OR lewat inversi</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah implementasi CMOS dan TTL, dibaca persis dalam pakem kelompok Elektronika Digital dan Sistem Logika: peta Karnaugh menyederhanakan ekspresi Boolean. Unsur istilah yang menyusunnya (implementasi CMOS) diurai lebih dulu, sebab kekeliruan pada besaran dan hubungan kunci pada implementasi CMOS dan TTL umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: hukum De Morgan menukar AND-OR lewat inversi. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks implementasi CMOS dan TTL.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada implementasi CMOS dan TTL, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang besaran dan hubungan kunci pada implementasi CMOS dan TTL yang memuat implementasi CMOS: diketahui dan ditanyakan ditulis lebih dulu, pakem tabel kebenaran mendahului penyederhanaan rangkaian diterapkan pada implementasi CMOS dan TTL baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada implementasi CMOS diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada implementasi CMOS dan TTL, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini besaran dan hubungan kunci pada implementasi CMOS dan TTL dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar implementasi CMOS dan TTL") dan subbab berikutnya ("Bukti, data, dan contoh pendukung implementasi CMOS dan TTL") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar implementasi CMOS dan TTL" sebagai bekal masuk; tanpa bekal itu, implementasi CMOS dan TTL kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung implementasi CMOS dan TTL", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Elektronika, Semikonduktor, dan Mikroelektronika, pokok ini bertumpu pada pakem encoder dan decoder saling berkebalikan fungsi dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada implementasi CMOS dan TTL ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (hukum De Morgan menukar AND-OR lewat inversi); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>D. Bukti, data, dan contoh pendukung implementasi CMOS dan TTL</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan implementasi CMOS dan TTL secara tepat dalam rangkaian besaran dan hubungan kunci pada implementasi CMOS dan TTL. Pada akhir subbab, pembaca sanggup membedakan implementasi CMOS dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam besaran dan hubungan kunci pada implementasi CMOS dan TTL.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam besaran dan hubungan kunci pada implementasi CMOS dan TTL</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung implementasi CMOS pada subbab ini</li>
    <li>Kerangka: encoder dan decoder saling berkebalikan fungsi; dimensi hitung terkait: NAND dan NOR adalah gerbang universal</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti implementasi CMOS dan TTL sebagaimana dirumuskan pakem kelompok Elektronika Digital dan Sistem Logika: peta Karnaugh menyederhanakan ekspresi Boolean. Pembaca dikenalkan pada kosakata pokoknya — implementasi CMOS — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di besaran dan hubungan kunci pada implementasi CMOS dan TTL, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur implementasi CMOS dan TTL diringkas oleh pakem kelompok berikut: tabel kebenaran mendahului penyederhanaan rangkaian. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi implementasi CMOS dan TTL pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus implementasi CMOS dari awal sampai akhir: rumusan soal, penerapan pakem multiplexer memilih satu dari banyak masukan pada implementasi CMOS dan TTL, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data implementasi CMOS yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang implementasi CMOS dan TTL dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini besaran dan hubungan kunci pada implementasi CMOS dan TTL dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Mekanisme implementasi CMOS dan TTL langkah demi langkah") dan subbab berikutnya ("Pertanyaan terbuka terkait implementasi CMOS dan TTL") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme implementasi CMOS dan TTL langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, implementasi CMOS dan TTL kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait implementasi CMOS dan TTL", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Elektronika, Semikonduktor, dan Mikroelektronika ditopang oleh pakem NAND dan NOR adalah gerbang universal; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil implementasi CMOS dan TTL sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>E. Pertanyaan terbuka terkait implementasi CMOS dan TTL</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan implementasi CMOS dan TTL secara tepat dalam rangkaian besaran dan hubungan kunci pada implementasi CMOS dan TTL. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil implementasi CMOS dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait implementasi CMOS dalam besaran dan hubungan kunci pada implementasi CMOS dan TTL</li>
    <li>Kerangka: multiplexer memilih satu dari banyak masukan; dimensi hitung terkait: tabel kebenaran mendahului penyederhanaan rangkaian</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah implementasi CMOS dan TTL, dibaca persis dalam pakem kelompok Elektronika Digital dan Sistem Logika: encoder dan decoder saling berkebalikan fungsi. Pembaca dikenalkan pada kosakata pokoknya — implementasi CMOS — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di besaran dan hubungan kunci pada implementasi CMOS dan TTL, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: multiplexer memilih satu dari banyak masukan. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks implementasi CMOS dan TTL.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada implementasi CMOS dan TTL, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang besaran dan hubungan kunci pada implementasi CMOS dan TTL yang memuat implementasi CMOS: diketahui dan ditanyakan ditulis lebih dulu, pakem hukum De Morgan menukar AND-OR lewat inversi diterapkan pada implementasi CMOS dan TTL baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada implementasi CMOS diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada implementasi CMOS dan TTL, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam besaran dan hubungan kunci pada implementasi CMOS dan TTL. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung implementasi CMOS dan TTL") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan implementasi CMOS dan TTL") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung implementasi CMOS dan TTL" sebagai bekal masuk; tanpa bekal itu, implementasi CMOS dan TTL kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan implementasi CMOS dan TTL", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Elektronika, Semikonduktor, dan Mikroelektronika, pokok ini bertumpu pada pakem NAND dan NOR adalah gerbang universal dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>F. Teknik pengukuran yang terkait dengan implementasi CMOS dan TTL</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan implementasi CMOS dan TTL secara tepat dalam rangkaian besaran dan hubungan kunci pada implementasi CMOS dan TTL. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil implementasi CMOS dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan implementasi CMOS dalam besaran dan hubungan kunci pada implementasi CMOS dan TTL</li>
    <li>Kerangka: peta Karnaugh menyederhanakan ekspresi Boolean; kerangka kerja terkait: flip-flop menyimpan satu bit; register dan counter dibangun darinya</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti implementasi CMOS dan TTL sebagaimana dirumuskan pakem kelompok Elektronika Digital dan Sistem Logika: flip-flop menyimpan satu bit; register dan counter dibangun darinya. Istilah penyusunnya — implementasi CMOS — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam besaran dan hubungan kunci pada implementasi CMOS dan TTL. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur implementasi CMOS dan TTL diringkas oleh pakem kelompok berikut: hukum De Morgan menukar AND-OR lewat inversi. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi implementasi CMOS dan TTL pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus implementasi CMOS dari awal sampai akhir: rumusan soal, penerapan pakem tabel kebenaran mendahului penyederhanaan rangkaian pada implementasi CMOS dan TTL, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data implementasi CMOS yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang implementasi CMOS dan TTL dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini besaran dan hubungan kunci pada implementasi CMOS dan TTL dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait implementasi CMOS dan TTL") dan subbab berikutnya ("Sintesis sementara mengenai implementasi CMOS dan TTL") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait implementasi CMOS dan TTL" sebagai bekal masuk; tanpa bekal itu, implementasi CMOS dan TTL kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai implementasi CMOS dan TTL", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Elektronika, Semikonduktor, dan Mikroelektronika ditopang oleh pakem encoder dan decoder saling berkebalikan fungsi; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil implementasi CMOS dan TTL sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada implementasi CMOS dan TTL rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam besaran dan hubungan kunci pada implementasi CMOS dan TTL. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem hukum De Morgan menukar AND-OR lewat inversi, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>G. Sintesis sementara mengenai implementasi CMOS dan TTL</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan implementasi CMOS dan TTL secara tepat dalam rangkaian besaran dan hubungan kunci pada implementasi CMOS dan TTL. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai implementasi CMOS — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai implementasi CMOS dalam besaran dan hubungan kunci pada implementasi CMOS dan TTL</li>
    <li>Kerangka: encoder dan decoder saling berkebalikan fungsi; dimensi hitung terkait: tabel kebenaran mendahului penyederhanaan rangkaian</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti implementasi CMOS dan TTL sebagaimana dirumuskan pakem kelompok Elektronika Digital dan Sistem Logika: tabel kebenaran mendahului penyederhanaan rangkaian. Istilah penyusunnya — implementasi CMOS — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam besaran dan hubungan kunci pada implementasi CMOS dan TTL. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur implementasi CMOS dan TTL diringkas oleh pakem kelompok berikut: hukum De Morgan menukar AND-OR lewat inversi. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi implementasi CMOS dan TTL pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus implementasi CMOS dari awal sampai akhir: rumusan soal, penerapan pakem multiplexer memilih satu dari banyak masukan pada implementasi CMOS dan TTL, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data implementasi CMOS yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang implementasi CMOS dan TTL dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam besaran dan hubungan kunci pada implementasi CMOS dan TTL. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan implementasi CMOS dan TTL") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan implementasi CMOS dan TTL" sebagai bekal masuk; tanpa bekal itu, implementasi CMOS dan TTL kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal besaran dan hubungan kunci pada implementasi CMOS dan TTL untuk dipakai pada bab berikutnya, "Sintesis dan pertanyaan terbuka: gerbang Logika Dasar: NAND sebagai Gerbang Universal". Kedudukan subbab ini pada cabang Elektronika, Semikonduktor, dan Mikroelektronika ditopang oleh pakem encoder dan decoder saling berkebalikan fungsi; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil implementasi CMOS dan TTL sebagai bahan mentahnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 23: Sintesis dan pertanyaan terbuka: gerbang Logika Dasar: NAND sebagai Gerbang Universal</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Gerbang Logika Dasar: NAND sebagai Gerbang Universal" (Bidang Kelistrikan, cabang Elektronika, Semikonduktor, dan Mikroelektronika, kelompok Elektronika Digital dan Sistem Logika). Isi bab bergerak melalui mekanisme sintesis dan pertanyaan terbuka buku ini langkah demi langkah; Bukti, data, dan contoh pendukung sintesis dan pertanyaan terbuka buku ini; Penerapan sintesis dan pertanyaan terbuka buku ini pada kasus nyata; Salah tafsir yang lazim mengenai sintesis dan pertanyaan terbuka buku ini. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan sintesis dan pertanyaan terbuka: gerbang Logika Dasar: NAND sebagai Gerbang Universal sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Mekanisme sintesis dan pertanyaan terbuka buku ini langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: gerbang Logika Dasar: NAND sebagai Gerbang Universal. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai sintesis — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme sintesis dalam sintesis dan pertanyaan terbuka: gerbang Logika Dasar: NAND sebagai Gerbang Universal</li>
    <li>Pokok pertanyaan terbuka buku ini langkah demi langkah pada subbab ini</li>
    <li>Kerangka: hukum De Morgan menukar AND-OR lewat inversi; kerangka kerja terkait: peta Karnaugh menyederhanakan ekspresi Boolean</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah sintesis dan pertanyaan terbuka buku ini, dibaca persis dalam pakem kelompok Elektronika Digital dan Sistem Logika: NAND dan NOR adalah gerbang universal. Unsur istilah yang menyusunnya (sintesis; pertanyaan terbuka buku ini) diurai lebih dulu, sebab kekeliruan pada sintesis dan pertanyaan terbuka: gerbang Logika Dasar: NAND sebagai Gerbang Universal umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: tabel kebenaran mendahului penyederhanaan rangkaian. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks sintesis dan pertanyaan terbuka buku ini.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada sintesis dan pertanyaan terbuka buku ini, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang sintesis dan pertanyaan terbuka: gerbang Logika Dasar: NAND sebagai Gerbang Universal yang memuat sintesis: diketahui dan ditanyakan ditulis lebih dulu, pakem peta Karnaugh menyederhanakan ekspresi Boolean diterapkan pada sintesis dan pertanyaan terbuka buku ini baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada sintesis diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada sintesis dan pertanyaan terbuka buku ini, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini sintesis dan pertanyaan terbuka: gerbang Logika Dasar: NAND sebagai Gerbang Universal dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, sintesis dan pertanyaan terbuka buku ini meletakkan bekal bagi seluruh rangkaian sintesis dan pertanyaan terbuka: gerbang Logika Dasar: NAND sebagai Gerbang Universal. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung sintesis dan pertanyaan terbuka buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Elektronika, Semikonduktor, dan Mikroelektronika, pokok ini bertumpu pada pakem flip-flop menyimpan satu bit; register dan counter dibangun darinya dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada sintesis dan pertanyaan terbuka buku ini ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (tabel kebenaran mendahului penyederhanaan rangkaian); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung sintesis dan pertanyaan terbuka buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: gerbang Logika Dasar: NAND sebagai Gerbang Universal. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai sintesis — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam sintesis dan pertanyaan terbuka: gerbang Logika Dasar: NAND sebagai Gerbang Universal</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung sintesis pada subbab ini</li>
    <li>Kerangka: encoder dan decoder saling berkebalikan fungsi; dimensi hitung terkait: hukum De Morgan menukar AND-OR lewat inversi</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: sintesis dan pertanyaan terbuka buku ini dipahami mengikuti pakem kelompok Elektronika Digital dan Sistem Logika — NAND dan NOR adalah gerbang universal. Pembaca dikenalkan pada kosakata pokoknya — sintesis; pertanyaan terbuka buku ini — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di sintesis dan pertanyaan terbuka: gerbang Logika Dasar: NAND sebagai Gerbang Universal, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada sintesis dan pertanyaan terbuka buku ini bertumpu pada pakem kelompok ini: flip-flop menyimpan satu bit; register dan counter dibangun darinya. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal sintesis dan pertanyaan terbuka buku ini dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi sintesis dan pertanyaan terbuka: gerbang Logika Dasar: NAND sebagai Gerbang Universal diambil kasus yang memuat sintesis, lalu sintesis dan pertanyaan terbuka buku ini dikerjakan mengikuti pakem tabel kebenaran mendahului penyederhanaan rangkaian sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data sintesis dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga sintesis dan pertanyaan terbuka buku ini harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam sintesis dan pertanyaan terbuka: gerbang Logika Dasar: NAND sebagai Gerbang Universal. Ruang subbab sebelumnya ("Mekanisme sintesis dan pertanyaan terbuka buku ini langkah demi langkah") dan subbab berikutnya ("Penerapan sintesis dan pertanyaan terbuka buku ini pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme sintesis dan pertanyaan terbuka buku ini langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, sintesis dan pertanyaan terbuka buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan sintesis dan pertanyaan terbuka buku ini pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Elektronika, Semikonduktor, dan Mikroelektronika, subbab ini menempati simpul yang menghubungkan sintesis dan pertanyaan terbuka: gerbang Logika Dasar: NAND sebagai Gerbang Universal dengan pakem encoder dan decoder saling berkebalikan fungsi; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>C. Penerapan sintesis dan pertanyaan terbuka buku ini pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: gerbang Logika Dasar: NAND sebagai Gerbang Universal. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil sintesis dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan sintesis dalam sintesis dan pertanyaan terbuka: gerbang Logika Dasar: NAND sebagai Gerbang Universal</li>
    <li>Pokok pertanyaan terbuka buku ini pada kasus nyata pada subbab ini</li>
    <li>Kerangka: encoder dan decoder saling berkebalikan fungsi; dimensi hitung terkait: NAND dan NOR adalah gerbang universal</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah sintesis dan pertanyaan terbuka buku ini, dibaca persis dalam pakem kelompok Elektronika Digital dan Sistem Logika: NAND dan NOR adalah gerbang universal. Pembaca dikenalkan pada kosakata pokoknya — sintesis; pertanyaan terbuka buku ini — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di sintesis dan pertanyaan terbuka: gerbang Logika Dasar: NAND sebagai Gerbang Universal, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: peta Karnaugh menyederhanakan ekspresi Boolean. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks sintesis dan pertanyaan terbuka buku ini.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada sintesis dan pertanyaan terbuka buku ini, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang sintesis dan pertanyaan terbuka: gerbang Logika Dasar: NAND sebagai Gerbang Universal yang memuat sintesis: diketahui dan ditanyakan ditulis lebih dulu, pakem encoder dan decoder saling berkebalikan fungsi diterapkan pada sintesis dan pertanyaan terbuka buku ini baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada sintesis diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada sintesis dan pertanyaan terbuka buku ini, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam sintesis dan pertanyaan terbuka: gerbang Logika Dasar: NAND sebagai Gerbang Universal. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung sintesis dan pertanyaan terbuka buku ini") dan subbab berikutnya ("Salah tafsir yang lazim mengenai sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung sintesis dan pertanyaan terbuka buku ini" sebagai bekal masuk; tanpa bekal itu, sintesis dan pertanyaan terbuka buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai sintesis dan pertanyaan terbuka buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Elektronika, Semikonduktor, dan Mikroelektronika, pokok ini bertumpu pada pakem tabel kebenaran mendahului penyederhanaan rangkaian dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada sintesis dan pertanyaan terbuka buku ini ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (peta Karnaugh menyederhanakan ekspresi Boolean); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>D. Salah tafsir yang lazim mengenai sintesis dan pertanyaan terbuka buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: gerbang Logika Dasar: NAND sebagai Gerbang Universal. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok sintesis tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai sintesis dalam sintesis dan pertanyaan terbuka: gerbang Logika Dasar: NAND sebagai Gerbang Universal</li>
    <li>Pokok pertanyaan terbuka buku ini pada subbab ini</li>
    <li>Kerangka: hukum De Morgan menukar AND-OR lewat inversi; dimensi hitung terkait: NAND dan NOR adalah gerbang universal</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti sintesis dan pertanyaan terbuka buku ini sebagaimana dirumuskan pakem kelompok Elektronika Digital dan Sistem Logika: NAND dan NOR adalah gerbang universal. Unsur istilah yang menyusunnya (sintesis; pertanyaan terbuka buku ini) diurai lebih dulu, sebab kekeliruan pada sintesis dan pertanyaan terbuka: gerbang Logika Dasar: NAND sebagai Gerbang Universal umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur sintesis dan pertanyaan terbuka buku ini diringkas oleh pakem kelompok berikut: tabel kebenaran mendahului penyederhanaan rangkaian. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi sintesis dan pertanyaan terbuka buku ini pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus sintesis dari awal sampai akhir: rumusan soal, penerapan pakem multiplexer memilih satu dari banyak masukan pada sintesis dan pertanyaan terbuka buku ini, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data sintesis yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang sintesis dan pertanyaan terbuka buku ini dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini sintesis dan pertanyaan terbuka: gerbang Logika Dasar: NAND sebagai Gerbang Universal dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Penerapan sintesis dan pertanyaan terbuka buku ini pada kasus nyata") dan subbab berikutnya ("Sejarah singkat pemahaman tentang sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan sintesis dan pertanyaan terbuka buku ini pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, sintesis dan pertanyaan terbuka buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang sintesis dan pertanyaan terbuka buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Elektronika, Semikonduktor, dan Mikroelektronika ditopang oleh pakem hukum De Morgan menukar AND-OR lewat inversi; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil sintesis dan pertanyaan terbuka buku ini sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada sintesis dan pertanyaan terbuka buku ini rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam sintesis dan pertanyaan terbuka: gerbang Logika Dasar: NAND sebagai Gerbang Universal. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem tabel kebenaran mendahului penyederhanaan rangkaian, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>E. Sejarah singkat pemahaman tentang sintesis dan pertanyaan terbuka buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: gerbang Logika Dasar: NAND sebagai Gerbang Universal. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil sintesis dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang sintesis dalam sintesis dan pertanyaan terbuka: gerbang Logika Dasar: NAND sebagai Gerbang Universal</li>
    <li>Pokok pertanyaan terbuka buku ini pada subbab ini</li>
    <li>Kerangka: tabel kebenaran mendahului penyederhanaan rangkaian; dimensi hitung terkait: NAND dan NOR adalah gerbang universal</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti sintesis dan pertanyaan terbuka buku ini sebagaimana dirumuskan pakem kelompok Elektronika Digital dan Sistem Logika: NAND dan NOR adalah gerbang universal. Unsur istilah yang menyusunnya (sintesis; pertanyaan terbuka buku ini) diurai lebih dulu, sebab kekeliruan pada sintesis dan pertanyaan terbuka: gerbang Logika Dasar: NAND sebagai Gerbang Universal umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur sintesis dan pertanyaan terbuka buku ini diringkas oleh pakem kelompok berikut: tabel kebenaran mendahului penyederhanaan rangkaian. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi sintesis dan pertanyaan terbuka buku ini pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus sintesis dari awal sampai akhir: rumusan soal, penerapan pakem encoder dan decoder saling berkebalikan fungsi pada sintesis dan pertanyaan terbuka buku ini, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data sintesis yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang sintesis dan pertanyaan terbuka buku ini dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam sintesis dan pertanyaan terbuka: gerbang Logika Dasar: NAND sebagai Gerbang Universal. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai sintesis dan pertanyaan terbuka buku ini") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai sintesis dan pertanyaan terbuka buku ini" sebagai bekal masuk; tanpa bekal itu, sintesis dan pertanyaan terbuka buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan sintesis dan pertanyaan terbuka buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Elektronika, Semikonduktor, dan Mikroelektronika ditopang oleh pakem hukum De Morgan menukar AND-OR lewat inversi; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil sintesis dan pertanyaan terbuka buku ini sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>F. Teknik pengukuran yang terkait dengan sintesis dan pertanyaan terbuka buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: gerbang Logika Dasar: NAND sebagai Gerbang Universal. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai sintesis — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan sintesis dalam sintesis dan pertanyaan terbuka: gerbang Logika Dasar: NAND sebagai Gerbang Universal</li>
    <li>Pokok pertanyaan terbuka buku ini pada subbab ini</li>
    <li>Kerangka: flip-flop menyimpan satu bit; register dan counter dibangun darinya; kerangka kerja terkait: hukum De Morgan menukar AND-OR lewat inversi</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah sintesis dan pertanyaan terbuka buku ini, dibaca persis dalam pakem kelompok Elektronika Digital dan Sistem Logika: NAND dan NOR adalah gerbang universal. Unsur istilah yang menyusunnya (sintesis; pertanyaan terbuka buku ini) diurai lebih dulu, sebab kekeliruan pada sintesis dan pertanyaan terbuka: gerbang Logika Dasar: NAND sebagai Gerbang Universal umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: encoder dan decoder saling berkebalikan fungsi. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks sintesis dan pertanyaan terbuka buku ini.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada sintesis dan pertanyaan terbuka buku ini, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang sintesis dan pertanyaan terbuka: gerbang Logika Dasar: NAND sebagai Gerbang Universal yang memuat sintesis: diketahui dan ditanyakan ditulis lebih dulu, pakem multiplexer memilih satu dari banyak masukan diterapkan pada sintesis dan pertanyaan terbuka buku ini baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada sintesis diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada sintesis dan pertanyaan terbuka buku ini, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam sintesis dan pertanyaan terbuka: gerbang Logika Dasar: NAND sebagai Gerbang Universal. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang sintesis dan pertanyaan terbuka buku ini") dan subbab berikutnya ("Sintesis sementara mengenai sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang sintesis dan pertanyaan terbuka buku ini" sebagai bekal masuk; tanpa bekal itu, sintesis dan pertanyaan terbuka buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai sintesis dan pertanyaan terbuka buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Elektronika, Semikonduktor, dan Mikroelektronika, pokok ini bertumpu pada pakem tabel kebenaran mendahului penyederhanaan rangkaian dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada sintesis dan pertanyaan terbuka buku ini ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (encoder dan decoder saling berkebalikan fungsi); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>G. Sintesis sementara mengenai sintesis dan pertanyaan terbuka buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: gerbang Logika Dasar: NAND sebagai Gerbang Universal. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok sintesis tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai sintesis dalam sintesis dan pertanyaan terbuka: gerbang Logika Dasar: NAND sebagai Gerbang Universal</li>
    <li>Pokok pertanyaan terbuka buku ini pada subbab ini</li>
    <li>Kerangka: hukum De Morgan menukar AND-OR lewat inversi; dimensi hitung terkait: encoder dan decoder saling berkebalikan fungsi</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah sintesis dan pertanyaan terbuka buku ini, dibaca persis dalam pakem kelompok Elektronika Digital dan Sistem Logika: NAND dan NOR adalah gerbang universal. Unsur istilah yang menyusunnya (sintesis; pertanyaan terbuka buku ini) diurai lebih dulu, sebab kekeliruan pada sintesis dan pertanyaan terbuka: gerbang Logika Dasar: NAND sebagai Gerbang Universal umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: flip-flop menyimpan satu bit; register dan counter dibangun darinya. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks sintesis dan pertanyaan terbuka buku ini.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada sintesis dan pertanyaan terbuka buku ini, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang sintesis dan pertanyaan terbuka: gerbang Logika Dasar: NAND sebagai Gerbang Universal yang memuat sintesis: diketahui dan ditanyakan ditulis lebih dulu, pakem multiplexer memilih satu dari banyak masukan diterapkan pada sintesis dan pertanyaan terbuka buku ini baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada sintesis diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada sintesis dan pertanyaan terbuka buku ini, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini sintesis dan pertanyaan terbuka: gerbang Logika Dasar: NAND sebagai Gerbang Universal dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan sintesis dan pertanyaan terbuka buku ini" sebagai bekal masuk; tanpa bekal itu, sintesis dan pertanyaan terbuka buku ini kehilangan titik berangkatnya. Sebagai subbab penutup, pokok ini menjadi bekal akhir buku dan jembatan ke buku lain dalam kelompok Elektronika Digital dan Sistem Logika. Pada peta cabang Elektronika, Semikonduktor, dan Mikroelektronika, pokok ini bertumpu pada pakem tabel kebenaran mendahului penyederhanaan rangkaian dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>
