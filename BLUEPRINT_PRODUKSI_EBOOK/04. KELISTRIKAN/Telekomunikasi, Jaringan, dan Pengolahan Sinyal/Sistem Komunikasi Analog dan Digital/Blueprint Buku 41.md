<h1>Link Budget dan Noise Figure: Desain Sistem</h1>

<h2>Daftar Bab Buku 41</h2>

<p><strong>Batas Cakupan:</strong> Link budget (Tx power, antenna gain, path loss, Rx sensitivity); noise figure (NF); Friis formula; cascade NF; aplikasi di desain sistem komunikasi. TIDAK membahas satellite link budget (belum dialokasikan — kandidat buku baru)</p>

<details>
<summary><h2>Bab 1: Peta dan kedudukan bahasan: link Budget dan Noise Figure: Desain Sistem</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Link Budget dan Noise Figure: Desain Sistem" (Bidang Kelistrikan, cabang Telekomunikasi, Jaringan, dan Pengolahan Sinyal, kelompok Sistem Komunikasi Analog dan Digital). Isi bab bergerak melalui pengertian peta dan kedudukan bahasan buku ini dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar peta dan kedudukan bahasan buku ini; Mekanisme peta dan kedudukan bahasan buku ini langkah demi langkah; Penerapan peta dan kedudukan bahasan buku ini pada kasus nyata. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan peta dan kedudukan bahasan: link Budget dan Noise Figure: Desain Sistem sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian peta dan kedudukan bahasan buku ini dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: link Budget dan Noise Figure: Desain Sistem. Pada akhir subbab, pembaca sanggup membedakan peta dari kedudukan bahasan buku ini dan memilih pendekatan yang tepat untuk masing-masing di dalam peta dan kedudukan bahasan: link Budget dan Noise Figure: Desain Sistem.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian peta dalam peta dan kedudukan bahasan: link Budget dan Noise Figure: Desain Sistem</li>
    <li>Pokok kedudukan bahasan buku ini pada subbab ini</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: kapasitas Shannon C = B log2(1 + SNR); dimensi hitung terkait: indeks modulasi mengatur bandwidth FM</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: peta dan kedudukan bahasan buku ini dipahami mengikuti pakem kelompok Sistem Komunikasi Analog dan Digital — BER memburuk saat derau mendekati sinyal. Unsur istilah yang menyusunnya (peta; kedudukan bahasan buku ini) diurai lebih dulu, sebab kekeliruan pada peta dan kedudukan bahasan: link Budget dan Noise Figure: Desain Sistem umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada peta dan kedudukan bahasan buku ini bertumpu pada pakem kelompok ini: ASK, FSK, PSK, QAM adalah modulasi digital dasar. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal peta dan kedudukan bahasan buku ini dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi peta dan kedudukan bahasan: link Budget dan Noise Figure: Desain Sistem diambil kasus yang memuat peta, lalu peta dan kedudukan bahasan buku ini dikerjakan mengikuti pakem PSK lebih kebal derau daripada ASK sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data peta dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga peta dan kedudukan bahasan buku ini harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini peta dan kedudukan bahasan: link Budget dan Noise Figure: Desain Sistem dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, peta dan kedudukan bahasan buku ini meletakkan bekal bagi seluruh rangkaian peta dan kedudukan bahasan: link Budget dan Noise Figure: Desain Sistem. Ke depan, hasilnya diteruskan ke "Besaran penentu dan hubungan dasar peta dan kedudukan bahasan buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Telekomunikasi, Jaringan, dan Pengolahan Sinyal, subbab ini menempati simpul yang menghubungkan peta dan kedudukan bahasan: link Budget dan Noise Figure: Desain Sistem dengan pakem indeks modulasi mengatur bandwidth FM; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar peta dan kedudukan bahasan buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: link Budget dan Noise Figure: Desain Sistem. Pada akhir subbab, pembaca sanggup membedakan peta dari kedudukan bahasan buku ini dan memilih pendekatan yang tepat untuk masing-masing di dalam peta dan kedudukan bahasan: link Budget dan Noise Figure: Desain Sistem.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam peta dan kedudukan bahasan: link Budget dan Noise Figure: Desain Sistem</li>
    <li>Pokok hubungan dasar peta pada subbab ini</li>
    <li>Pokok kedudukan bahasan buku ini pada subbab ini</li>
    <li>Kerangka: kapasitas Shannon C = B log2(1 + SNR); kerangka kerja terkait: indeks modulasi mengatur bandwidth FM</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: peta dan kedudukan bahasan buku ini dipahami mengikuti pakem kelompok Sistem Komunikasi Analog dan Digital — baud menghitung simbol; bit rate menghitung bit. Pembaca dikenalkan pada kosakata pokoknya — peta; kedudukan bahasan buku ini — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di peta dan kedudukan bahasan: link Budget dan Noise Figure: Desain Sistem, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada peta dan kedudukan bahasan buku ini bertumpu pada pakem kelompok ini: kapasitas Shannon C = B log2(1 + SNR). Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal peta dan kedudukan bahasan buku ini dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi peta dan kedudukan bahasan: link Budget dan Noise Figure: Desain Sistem diambil kasus yang memuat peta, lalu peta dan kedudukan bahasan buku ini dikerjakan mengikuti pakem PSK lebih kebal derau daripada ASK sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data peta dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga peta dan kedudukan bahasan buku ini harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam peta dan kedudukan bahasan: link Budget dan Noise Figure: Desain Sistem. Ruang subbab sebelumnya ("Pengertian peta dan kedudukan bahasan buku ini dan kedudukannya dalam bab ini") dan subbab berikutnya ("Mekanisme peta dan kedudukan bahasan buku ini langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian peta dan kedudukan bahasan buku ini dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, peta dan kedudukan bahasan buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Mekanisme peta dan kedudukan bahasan buku ini langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Telekomunikasi, Jaringan, dan Pengolahan Sinyal, subbab ini menempati simpul yang menghubungkan peta dan kedudukan bahasan: link Budget dan Noise Figure: Desain Sistem dengan pakem BER memburuk saat derau mendekati sinyal; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada peta dan kedudukan bahasan buku ini, kekeliruan khas pembaca adalah tertukar antara peta dan kedudukan bahasan buku ini, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>C. Mekanisme peta dan kedudukan bahasan buku ini langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: link Budget dan Noise Figure: Desain Sistem. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai peta — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme peta dalam peta dan kedudukan bahasan: link Budget dan Noise Figure: Desain Sistem</li>
    <li>Pokok kedudukan bahasan buku ini langkah demi langkah pada subbab ini</li>
    <li>Kerangka: BER memburuk saat derau mendekati sinyal; dimensi hitung terkait: baud menghitung simbol; bit rate menghitung bit</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti peta dan kedudukan bahasan buku ini sebagaimana dirumuskan pakem kelompok Sistem Komunikasi Analog dan Digital: kapasitas Shannon C = B log2(1 + SNR). Istilah penyusunnya — peta; kedudukan bahasan buku ini — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam peta dan kedudukan bahasan: link Budget dan Noise Figure: Desain Sistem. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur peta dan kedudukan bahasan buku ini diringkas oleh pakem kelompok berikut: ASK, FSK, PSK, QAM adalah modulasi digital dasar. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi peta dan kedudukan bahasan buku ini pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus peta dari awal sampai akhir: rumusan soal, penerapan pakem PSK lebih kebal derau daripada ASK pada peta dan kedudukan bahasan buku ini, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data peta yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang peta dan kedudukan bahasan buku ini dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam peta dan kedudukan bahasan: link Budget dan Noise Figure: Desain Sistem. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar peta dan kedudukan bahasan buku ini") dan subbab berikutnya ("Penerapan peta dan kedudukan bahasan buku ini pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar peta dan kedudukan bahasan buku ini" sebagai bekal masuk; tanpa bekal itu, peta dan kedudukan bahasan buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan peta dan kedudukan bahasan buku ini pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Telekomunikasi, Jaringan, dan Pengolahan Sinyal ditopang oleh pakem BER memburuk saat derau mendekati sinyal; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil peta dan kedudukan bahasan buku ini sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada peta dan kedudukan bahasan buku ini rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam peta dan kedudukan bahasan: link Budget dan Noise Figure: Desain Sistem. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem ASK, FSK, PSK, QAM adalah modulasi digital dasar, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>D. Penerapan peta dan kedudukan bahasan buku ini pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: link Budget dan Noise Figure: Desain Sistem. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai peta — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan peta dalam peta dan kedudukan bahasan: link Budget dan Noise Figure: Desain Sistem</li>
    <li>Pokok kedudukan bahasan buku ini pada kasus nyata pada subbab ini</li>
    <li>Kerangka: BER memburuk saat derau mendekati sinyal; kerangka kerja terkait: kapasitas Shannon C = B log2(1 + SNR)</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah peta dan kedudukan bahasan buku ini, dibaca persis dalam pakem kelompok Sistem Komunikasi Analog dan Digital: indeks modulasi mengatur bandwidth FM. Istilah penyusunnya — peta; kedudukan bahasan buku ini — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam peta dan kedudukan bahasan: link Budget dan Noise Figure: Desain Sistem. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: baud menghitung simbol; bit rate menghitung bit. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks peta dan kedudukan bahasan buku ini.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada peta dan kedudukan bahasan buku ini, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang peta dan kedudukan bahasan: link Budget dan Noise Figure: Desain Sistem yang memuat peta: diketahui dan ditanyakan ditulis lebih dulu, pakem PSK lebih kebal derau daripada ASK diterapkan pada peta dan kedudukan bahasan buku ini baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada peta diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada peta dan kedudukan bahasan buku ini, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam peta dan kedudukan bahasan: link Budget dan Noise Figure: Desain Sistem. Ruang subbab sebelumnya ("Mekanisme peta dan kedudukan bahasan buku ini langkah demi langkah") dan subbab berikutnya ("Batas keabsahan dan kegagalan model peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme peta dan kedudukan bahasan buku ini langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, peta dan kedudukan bahasan buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model peta dan kedudukan bahasan buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Telekomunikasi, Jaringan, dan Pengolahan Sinyal, pokok ini bertumpu pada pakem BER memburuk saat derau mendekati sinyal dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada peta dan kedudukan bahasan buku ini ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (baud menghitung simbol; bit rate menghitung bit); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>E. Batas keabsahan dan kegagalan model peta dan kedudukan bahasan buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: link Budget dan Noise Figure: Desain Sistem. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil peta dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam peta dan kedudukan bahasan: link Budget dan Noise Figure: Desain Sistem</li>
    <li>Pokok kegagalan model peta pada subbab ini</li>
    <li>Pokok kedudukan bahasan buku ini pada subbab ini</li>
    <li>Kerangka: kapasitas Shannon C = B log2(1 + SNR); dimensi hitung terkait: indeks modulasi mengatur bandwidth FM</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah peta dan kedudukan bahasan buku ini, dibaca persis dalam pakem kelompok Sistem Komunikasi Analog dan Digital: baud menghitung simbol; bit rate menghitung bit. Pembaca dikenalkan pada kosakata pokoknya — peta; kedudukan bahasan buku ini — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di peta dan kedudukan bahasan: link Budget dan Noise Figure: Desain Sistem, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: BER memburuk saat derau mendekati sinyal. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks peta dan kedudukan bahasan buku ini.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada peta dan kedudukan bahasan buku ini, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang peta dan kedudukan bahasan: link Budget dan Noise Figure: Desain Sistem yang memuat peta: diketahui dan ditanyakan ditulis lebih dulu, pakem kapasitas Shannon C = B log2(1 + SNR) diterapkan pada peta dan kedudukan bahasan buku ini baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada peta diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada peta dan kedudukan bahasan buku ini, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini peta dan kedudukan bahasan: link Budget dan Noise Figure: Desain Sistem dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Penerapan peta dan kedudukan bahasan buku ini pada kasus nyata") dan subbab berikutnya ("Salah tafsir yang lazim mengenai peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan peta dan kedudukan bahasan buku ini pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, peta dan kedudukan bahasan buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai peta dan kedudukan bahasan buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Telekomunikasi, Jaringan, dan Pengolahan Sinyal, pokok ini bertumpu pada pakem indeks modulasi mengatur bandwidth FM dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>F. Salah tafsir yang lazim mengenai peta dan kedudukan bahasan buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: link Budget dan Noise Figure: Desain Sistem. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai peta — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai peta dalam peta dan kedudukan bahasan: link Budget dan Noise Figure: Desain Sistem</li>
    <li>Pokok kedudukan bahasan buku ini pada subbab ini</li>
    <li>Kerangka: PSK lebih kebal derau daripada ASK; dimensi hitung terkait: kapasitas Shannon C = B log2(1 + SNR)</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah peta dan kedudukan bahasan buku ini, dibaca persis dalam pakem kelompok Sistem Komunikasi Analog dan Digital: BER memburuk saat derau mendekati sinyal. Istilah penyusunnya — peta; kedudukan bahasan buku ini — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam peta dan kedudukan bahasan: link Budget dan Noise Figure: Desain Sistem. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: indeks modulasi mengatur bandwidth FM. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks peta dan kedudukan bahasan buku ini.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada peta dan kedudukan bahasan buku ini, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang peta dan kedudukan bahasan: link Budget dan Noise Figure: Desain Sistem yang memuat peta: diketahui dan ditanyakan ditulis lebih dulu, pakem kapasitas Shannon C = B log2(1 + SNR) diterapkan pada peta dan kedudukan bahasan buku ini baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada peta diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada peta dan kedudukan bahasan buku ini, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini peta dan kedudukan bahasan: link Budget dan Noise Figure: Desain Sistem dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model peta dan kedudukan bahasan buku ini") dan subbab berikutnya ("Pertanyaan terbuka terkait peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model peta dan kedudukan bahasan buku ini" sebagai bekal masuk; tanpa bekal itu, peta dan kedudukan bahasan buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait peta dan kedudukan bahasan buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Telekomunikasi, Jaringan, dan Pengolahan Sinyal, pokok ini bertumpu pada pakem baud menghitung simbol; bit rate menghitung bit dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada peta dan kedudukan bahasan buku ini ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (indeks modulasi mengatur bandwidth FM); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>G. Pertanyaan terbuka terkait peta dan kedudukan bahasan buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: link Budget dan Noise Figure: Desain Sistem. Pada akhir subbab, pembaca sanggup membedakan peta dari kedudukan bahasan buku ini dan memilih pendekatan yang tepat untuk masing-masing di dalam peta dan kedudukan bahasan: link Budget dan Noise Figure: Desain Sistem.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait peta dalam peta dan kedudukan bahasan: link Budget dan Noise Figure: Desain Sistem</li>
    <li>Pokok kedudukan bahasan buku ini pada subbab ini</li>
    <li>Kerangka: kapasitas Shannon C = B log2(1 + SNR); dimensi hitung terkait: indeks modulasi mengatur bandwidth FM</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah peta dan kedudukan bahasan buku ini, dibaca persis dalam pakem kelompok Sistem Komunikasi Analog dan Digital: indeks modulasi mengatur bandwidth FM. Istilah penyusunnya — peta; kedudukan bahasan buku ini — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam peta dan kedudukan bahasan: link Budget dan Noise Figure: Desain Sistem. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: kapasitas Shannon C = B log2(1 + SNR). Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks peta dan kedudukan bahasan buku ini.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada peta dan kedudukan bahasan buku ini, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang peta dan kedudukan bahasan: link Budget dan Noise Figure: Desain Sistem yang memuat peta: diketahui dan ditanyakan ditulis lebih dulu, pakem PSK lebih kebal derau daripada ASK diterapkan pada peta dan kedudukan bahasan buku ini baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada peta diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada peta dan kedudukan bahasan buku ini, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini peta dan kedudukan bahasan: link Budget dan Noise Figure: Desain Sistem dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai peta dan kedudukan bahasan buku ini" sebagai bekal masuk; tanpa bekal itu, peta dan kedudukan bahasan buku ini kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal peta dan kedudukan bahasan: link Budget dan Noise Figure: Desain Sistem untuk dipakai pada bab berikutnya, "Link budget (Tx power, antenna gain, path loss, Rx sensitivity)". Pada peta cabang Telekomunikasi, Jaringan, dan Pengolahan Sinyal, pokok ini bertumpu pada pakem baud menghitung simbol; bit rate menghitung bit dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 2: Link budget (Tx power, antenna gain, path loss, Rx sensitivity)</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Link Budget dan Noise Figure: Desain Sistem" (Bidang Kelistrikan, cabang Telekomunikasi, Jaringan, dan Pengolahan Sinyal, kelompok Sistem Komunikasi Analog dan Digital). Isi bab bergerak melalui pengertian link budget (Tx power, antenna gain, path loss, Rx sensitivity) dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar link budget (Tx power, antenna gain, path loss, Rx sensitivity); Mekanisme link budget (Tx power, antenna gain, path loss, Rx sensitivity) langkah demi langkah; Salah tafsir yang lazim mengenai link budget (Tx power, antenna gain, path loss, Rx sensitivity). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan link budget (Tx power, antenna gain, path loss, Rx sensitivity) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian link budget (Tx power, antenna gain, path loss, Rx sensitivity) dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan link budget (Tx power, antenna gain, path loss, Rx sensitivity) secara tepat dalam rangkaian link budget (Tx power, antenna gain, path loss, Rx sensitivity). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok link budget (Tx power tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian link budget (Tx power dalam link budget (Tx power, antenna gain, path loss, Rx sensitivity)</li>
    <li>Pokok antenna gain pada subbab ini</li>
    <li>Pokok path loss pada subbab ini</li>
    <li>Kerangka: baud menghitung simbol; bit rate menghitung bit; dimensi hitung terkait: ASK, FSK, PSK, QAM adalah modulasi digital dasar</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti link budget (Tx power, antenna gain, path loss, Rx sensitivity) sebagaimana dirumuskan pakem kelompok Sistem Komunikasi Analog dan Digital: BER memburuk saat derau mendekati sinyal. Pembaca dikenalkan pada kosakata pokoknya — link budget (Tx power; antenna gain; path loss — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di link budget (Tx power, antenna gain, path loss, Rx sensitivity), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur link budget (Tx power, antenna gain, path loss, Rx sensitivity) diringkas oleh pakem kelompok berikut: PSK lebih kebal derau daripada ASK. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi link budget (Tx power, antenna gain, path loss, Rx sensitivity) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus link budget (Tx power dari awal sampai akhir: rumusan soal, penerapan pakem kapasitas Shannon C = B log2(1 + SNR) pada link budget (Tx power, antenna gain, path loss, Rx sensitivity), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data link budget (Tx power yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang link budget (Tx power, antenna gain, path loss, Rx sensitivity) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam link budget (Tx power, antenna gain, path loss, Rx sensitivity). Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar link budget (Tx power, antenna gain, path loss, Rx sensitivity)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, link budget (Tx power, antenna gain, path loss, Rx sensitivity) meletakkan bekal bagi seluruh rangkaian link budget (Tx power, antenna gain, path loss, Rx sensitivity). Ke depan, hasilnya diteruskan ke "Besaran penentu dan hubungan dasar link budget (Tx power, antenna gain, path loss, Rx sensitivity)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Telekomunikasi, Jaringan, dan Pengolahan Sinyal ditopang oleh pakem ASK, FSK, PSK, QAM adalah modulasi digital dasar; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil link budget (Tx power, antenna gain, path loss, Rx sensitivity) sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar link budget (Tx power, antenna gain, path loss, Rx sensitivity)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan link budget (Tx power, antenna gain, path loss, Rx sensitivity) secara tepat dalam rangkaian link budget (Tx power, antenna gain, path loss, Rx sensitivity). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok link budget (Tx power tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam link budget (Tx power, antenna gain, path loss, Rx sensitivity)</li>
    <li>Pokok hubungan dasar link budget (Tx power pada subbab ini</li>
    <li>Pokok antenna gain pada subbab ini</li>
    <li>Kerangka: indeks modulasi mengatur bandwidth FM; dimensi hitung terkait: ASK, FSK, PSK, QAM adalah modulasi digital dasar</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: link budget (Tx power, antenna gain, path loss, Rx sensitivity) dipahami mengikuti pakem kelompok Sistem Komunikasi Analog dan Digital — PSK lebih kebal derau daripada ASK. Istilah penyusunnya — link budget (Tx power; antenna gain; path loss — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam link budget (Tx power, antenna gain, path loss, Rx sensitivity). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada link budget (Tx power, antenna gain, path loss, Rx sensitivity) bertumpu pada pakem kelompok ini: indeks modulasi mengatur bandwidth FM. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal link budget (Tx power, antenna gain, path loss, Rx sensitivity) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi link budget (Tx power, antenna gain, path loss, Rx sensitivity) diambil kasus yang memuat link budget (Tx power, lalu link budget (Tx power, antenna gain, path loss, Rx sensitivity) dikerjakan mengikuti pakem kapasitas Shannon C = B log2(1 + SNR) sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data link budget (Tx power dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga link budget (Tx power, antenna gain, path loss, Rx sensitivity) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam link budget (Tx power, antenna gain, path loss, Rx sensitivity). Ruang subbab sebelumnya ("Pengertian link budget (Tx power, antenna gain, path loss, Rx sensitivity) dan kedudukannya dalam bab ini") dan subbab berikutnya ("Mekanisme link budget (Tx power, antenna gain, path loss, Rx sensitivity) langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian link budget (Tx power, antenna gain, path loss, Rx sensitivity) dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, link budget (Tx power, antenna gain, path loss, Rx sensitivity) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Mekanisme link budget (Tx power, antenna gain, path loss, Rx sensitivity) langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Telekomunikasi, Jaringan, dan Pengolahan Sinyal, subbab ini menempati simpul yang menghubungkan link budget (Tx power, antenna gain, path loss, Rx sensitivity) dengan pakem BER memburuk saat derau mendekati sinyal; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada link budget (Tx power, antenna gain, path loss, Rx sensitivity), kekeliruan khas pembaca adalah tertukar antara link budget (Tx power dan antenna gain, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>C. Mekanisme link budget (Tx power, antenna gain, path loss, Rx sensitivity) langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan link budget (Tx power, antenna gain, path loss, Rx sensitivity) secara tepat dalam rangkaian link budget (Tx power, antenna gain, path loss, Rx sensitivity). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok link budget (Tx power tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme link budget (Tx power dalam link budget (Tx power, antenna gain, path loss, Rx sensitivity)</li>
    <li>Pokok antenna gain pada subbab ini</li>
    <li>Pokok path loss pada subbab ini</li>
    <li>Kerangka: kapasitas Shannon C = B log2(1 + SNR); dimensi hitung terkait: BER memburuk saat derau mendekati sinyal</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah link budget (Tx power, antenna gain, path loss, Rx sensitivity), dibaca persis dalam pakem kelompok Sistem Komunikasi Analog dan Digital: kapasitas Shannon C = B log2(1 + SNR). Unsur istilah yang menyusunnya (link budget (Tx power; antenna gain; path loss) diurai lebih dulu, sebab kekeliruan pada link budget (Tx power, antenna gain, path loss, Rx sensitivity) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: PSK lebih kebal derau daripada ASK. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks link budget (Tx power, antenna gain, path loss, Rx sensitivity).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada link budget (Tx power, antenna gain, path loss, Rx sensitivity), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang link budget (Tx power, antenna gain, path loss, Rx sensitivity) yang memuat link budget (Tx power: diketahui dan ditanyakan ditulis lebih dulu, pakem indeks modulasi mengatur bandwidth FM diterapkan pada link budget (Tx power, antenna gain, path loss, Rx sensitivity) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada link budget (Tx power diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada link budget (Tx power, antenna gain, path loss, Rx sensitivity), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini link budget (Tx power, antenna gain, path loss, Rx sensitivity) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar link budget (Tx power, antenna gain, path loss, Rx sensitivity)") dan subbab berikutnya ("Salah tafsir yang lazim mengenai link budget (Tx power, antenna gain, path loss, Rx sensitivity)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar link budget (Tx power, antenna gain, path loss, Rx sensitivity)" sebagai bekal masuk; tanpa bekal itu, link budget (Tx power, antenna gain, path loss, Rx sensitivity) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai link budget (Tx power, antenna gain, path loss, Rx sensitivity)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Telekomunikasi, Jaringan, dan Pengolahan Sinyal, pokok ini bertumpu pada pakem baud menghitung simbol; bit rate menghitung bit dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada link budget (Tx power, antenna gain, path loss, Rx sensitivity) ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (PSK lebih kebal derau daripada ASK); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>D. Salah tafsir yang lazim mengenai link budget (Tx power, antenna gain, path loss, Rx sensitivity)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan link budget (Tx power, antenna gain, path loss, Rx sensitivity) secara tepat dalam rangkaian link budget (Tx power, antenna gain, path loss, Rx sensitivity). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai link budget (Tx power — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai link budget (Tx power dalam link budget (Tx power, antenna gain, path loss, Rx sensitivity)</li>
    <li>Pokok antenna gain pada subbab ini</li>
    <li>Pokok path loss pada subbab ini</li>
    <li>Kerangka: PSK lebih kebal derau daripada ASK; dimensi hitung terkait: ASK, FSK, PSK, QAM adalah modulasi digital dasar</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: link budget (Tx power, antenna gain, path loss, Rx sensitivity) dipahami mengikuti pakem kelompok Sistem Komunikasi Analog dan Digital — kapasitas Shannon C = B log2(1 + SNR). Unsur istilah yang menyusunnya (link budget (Tx power; antenna gain; path loss) diurai lebih dulu, sebab kekeliruan pada link budget (Tx power, antenna gain, path loss, Rx sensitivity) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada link budget (Tx power, antenna gain, path loss, Rx sensitivity) bertumpu pada pakem kelompok ini: ASK, FSK, PSK, QAM adalah modulasi digital dasar. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal link budget (Tx power, antenna gain, path loss, Rx sensitivity) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi link budget (Tx power, antenna gain, path loss, Rx sensitivity) diambil kasus yang memuat link budget (Tx power, lalu link budget (Tx power, antenna gain, path loss, Rx sensitivity) dikerjakan mengikuti pakem PSK lebih kebal derau daripada ASK sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data link budget (Tx power dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga link budget (Tx power, antenna gain, path loss, Rx sensitivity) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam link budget (Tx power, antenna gain, path loss, Rx sensitivity). Ruang subbab sebelumnya ("Mekanisme link budget (Tx power, antenna gain, path loss, Rx sensitivity) langkah demi langkah") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam link budget (Tx power, antenna gain, path loss, Rx sensitivity)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme link budget (Tx power, antenna gain, path loss, Rx sensitivity) langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, link budget (Tx power, antenna gain, path loss, Rx sensitivity) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam link budget (Tx power, antenna gain, path loss, Rx sensitivity)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Telekomunikasi, Jaringan, dan Pengolahan Sinyal, subbab ini menempati simpul yang menghubungkan link budget (Tx power, antenna gain, path loss, Rx sensitivity) dengan pakem BER memburuk saat derau mendekati sinyal; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada link budget (Tx power, antenna gain, path loss, Rx sensitivity), kekeliruan khas pembaca adalah tertukar antara link budget (Tx power dan antenna gain, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>E. Perbandingan dengan pendekatan lain dalam link budget (Tx power, antenna gain, path loss, Rx sensitivity)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan link budget (Tx power, antenna gain, path loss, Rx sensitivity) secara tepat dalam rangkaian link budget (Tx power, antenna gain, path loss, Rx sensitivity). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil link budget (Tx power dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam link budget (Tx power dalam link budget (Tx power, antenna gain, path loss, Rx sensitivity)</li>
    <li>Pokok antenna gain pada subbab ini</li>
    <li>Pokok path loss pada subbab ini</li>
    <li>Kerangka: kapasitas Shannon C = B log2(1 + SNR); dimensi hitung terkait: baud menghitung simbol; bit rate menghitung bit</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti link budget (Tx power, antenna gain, path loss, Rx sensitivity) sebagaimana dirumuskan pakem kelompok Sistem Komunikasi Analog dan Digital: indeks modulasi mengatur bandwidth FM. Pembaca dikenalkan pada kosakata pokoknya — link budget (Tx power; antenna gain; path loss — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di link budget (Tx power, antenna gain, path loss, Rx sensitivity), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur link budget (Tx power, antenna gain, path loss, Rx sensitivity) diringkas oleh pakem kelompok berikut: PSK lebih kebal derau daripada ASK. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi link budget (Tx power, antenna gain, path loss, Rx sensitivity) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus link budget (Tx power dari awal sampai akhir: rumusan soal, penerapan pakem kapasitas Shannon C = B log2(1 + SNR) pada link budget (Tx power, antenna gain, path loss, Rx sensitivity), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data link budget (Tx power yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang link budget (Tx power, antenna gain, path loss, Rx sensitivity) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini link budget (Tx power, antenna gain, path loss, Rx sensitivity) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai link budget (Tx power, antenna gain, path loss, Rx sensitivity)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai link budget (Tx power, antenna gain, path loss, Rx sensitivity)" sebagai bekal masuk; tanpa bekal itu, link budget (Tx power, antenna gain, path loss, Rx sensitivity) kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal link budget (Tx power, antenna gain, path loss, Rx sensitivity) untuk dipakai pada bab berikutnya, "Contoh penerapan gagasan cascade NF". Kedudukan subbab ini pada cabang Telekomunikasi, Jaringan, dan Pengolahan Sinyal ditopang oleh pakem baud menghitung simbol; bit rate menghitung bit; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil link budget (Tx power, antenna gain, path loss, Rx sensitivity) sebagai bahan mentahnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 3: Contoh penerapan gagasan cascade NF</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Link Budget dan Noise Figure: Desain Sistem" (Bidang Kelistrikan, cabang Telekomunikasi, Jaringan, dan Pengolahan Sinyal, kelompok Sistem Komunikasi Analog dan Digital). Isi bab bergerak melalui pengertian cascade NF dan kedudukannya dalam bab ini; Mekanisme cascade NF langkah demi langkah; Bukti, data, dan contoh pendukung cascade NF; Sejarah singkat pemahaman tentang cascade NF. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan contoh penerapan gagasan cascade NF sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian cascade NF dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan cascade NF secara tepat dalam rangkaian contoh penerapan gagasan cascade NF. Pada akhir subbab, pembaca sanggup membedakan cascade NF dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam contoh penerapan gagasan cascade NF.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian cascade NF dalam contoh penerapan gagasan cascade NF</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: baud menghitung simbol; bit rate menghitung bit; dimensi hitung terkait: kapasitas Shannon C = B log2(1 + SNR)</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah cascade NF, dibaca persis dalam pakem kelompok Sistem Komunikasi Analog dan Digital: BER memburuk saat derau mendekati sinyal. Unsur istilah yang menyusunnya (cascade NF) diurai lebih dulu, sebab kekeliruan pada contoh penerapan gagasan cascade NF umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: ASK, FSK, PSK, QAM adalah modulasi digital dasar. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks cascade NF.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada cascade NF, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang contoh penerapan gagasan cascade NF yang memuat cascade NF: diketahui dan ditanyakan ditulis lebih dulu, pakem kapasitas Shannon C = B log2(1 + SNR) diterapkan pada cascade NF baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada cascade NF diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada cascade NF, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam contoh penerapan gagasan cascade NF. Ruang subbab berikutnya ("Mekanisme cascade NF langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, cascade NF meletakkan bekal bagi seluruh rangkaian contoh penerapan gagasan cascade NF. Ke depan, hasilnya diteruskan ke "Mekanisme cascade NF langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Telekomunikasi, Jaringan, dan Pengolahan Sinyal, pokok ini bertumpu pada pakem baud menghitung simbol; bit rate menghitung bit dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>B. Mekanisme cascade NF langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan cascade NF secara tepat dalam rangkaian contoh penerapan gagasan cascade NF. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok cascade NF tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme cascade NF langkah demi langkah dalam contoh penerapan gagasan cascade NF</li>
    <li>Kerangka: ASK, FSK, PSK, QAM adalah modulasi digital dasar; dimensi hitung terkait: PSK lebih kebal derau daripada ASK</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: cascade NF dipahami mengikuti pakem kelompok Sistem Komunikasi Analog dan Digital — baud menghitung simbol; bit rate menghitung bit. Istilah penyusunnya — cascade NF — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam contoh penerapan gagasan cascade NF. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada cascade NF bertumpu pada pakem kelompok ini: BER memburuk saat derau mendekati sinyal. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal cascade NF dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi contoh penerapan gagasan cascade NF diambil kasus yang memuat cascade NF, lalu cascade NF dikerjakan mengikuti pakem PSK lebih kebal derau daripada ASK sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data cascade NF dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga cascade NF harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam contoh penerapan gagasan cascade NF. Ruang subbab sebelumnya ("Pengertian cascade NF dan kedudukannya dalam bab ini") dan subbab berikutnya ("Bukti, data, dan contoh pendukung cascade NF") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian cascade NF dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, cascade NF kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung cascade NF", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Telekomunikasi, Jaringan, dan Pengolahan Sinyal, subbab ini menempati simpul yang menghubungkan contoh penerapan gagasan cascade NF dengan pakem indeks modulasi mengatur bandwidth FM; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada cascade NF, kekeliruan khas pembaca adalah tertukar antara cascade NF dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>C. Bukti, data, dan contoh pendukung cascade NF</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan cascade NF secara tepat dalam rangkaian contoh penerapan gagasan cascade NF. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok cascade NF tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam contoh penerapan gagasan cascade NF</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung cascade NF pada subbab ini</li>
    <li>Kerangka: indeks modulasi mengatur bandwidth FM; kerangka kerja terkait: PSK lebih kebal derau daripada ASK</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti cascade NF sebagaimana dirumuskan pakem kelompok Sistem Komunikasi Analog dan Digital: baud menghitung simbol; bit rate menghitung bit. Unsur istilah yang menyusunnya (cascade NF) diurai lebih dulu, sebab kekeliruan pada contoh penerapan gagasan cascade NF umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur cascade NF diringkas oleh pakem kelompok berikut: PSK lebih kebal derau daripada ASK. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi cascade NF pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus cascade NF dari awal sampai akhir: rumusan soal, penerapan pakem BER memburuk saat derau mendekati sinyal pada cascade NF, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data cascade NF yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang cascade NF dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini contoh penerapan gagasan cascade NF dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Mekanisme cascade NF langkah demi langkah") dan subbab berikutnya ("Sejarah singkat pemahaman tentang cascade NF") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme cascade NF langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, cascade NF kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang cascade NF", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Telekomunikasi, Jaringan, dan Pengolahan Sinyal ditopang oleh pakem kapasitas Shannon C = B log2(1 + SNR); dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil cascade NF sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>D. Sejarah singkat pemahaman tentang cascade NF</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan cascade NF secara tepat dalam rangkaian contoh penerapan gagasan cascade NF. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok cascade NF tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang cascade NF dalam contoh penerapan gagasan cascade NF</li>
    <li>Kerangka: kapasitas Shannon C = B log2(1 + SNR); kerangka kerja terkait: baud menghitung simbol; bit rate menghitung bit</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah cascade NF, dibaca persis dalam pakem kelompok Sistem Komunikasi Analog dan Digital: kapasitas Shannon C = B log2(1 + SNR). Unsur istilah yang menyusunnya (cascade NF) diurai lebih dulu, sebab kekeliruan pada contoh penerapan gagasan cascade NF umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: PSK lebih kebal derau daripada ASK. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks cascade NF.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada cascade NF, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang contoh penerapan gagasan cascade NF yang memuat cascade NF: diketahui dan ditanyakan ditulis lebih dulu, pakem baud menghitung simbol; bit rate menghitung bit diterapkan pada cascade NF baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada cascade NF diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada cascade NF, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam contoh penerapan gagasan cascade NF. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung cascade NF") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan cascade NF") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung cascade NF" sebagai bekal masuk; tanpa bekal itu, cascade NF kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan cascade NF", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Telekomunikasi, Jaringan, dan Pengolahan Sinyal, pokok ini bertumpu pada pakem ASK, FSK, PSK, QAM adalah modulasi digital dasar dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>E. Teknik pengukuran yang terkait dengan cascade NF</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan cascade NF secara tepat dalam rangkaian contoh penerapan gagasan cascade NF. Pada akhir subbab, pembaca sanggup membedakan cascade NF dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam contoh penerapan gagasan cascade NF.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan cascade NF dalam contoh penerapan gagasan cascade NF</li>
    <li>Kerangka: BER memburuk saat derau mendekati sinyal; dimensi hitung terkait: kapasitas Shannon C = B log2(1 + SNR)</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah cascade NF, dibaca persis dalam pakem kelompok Sistem Komunikasi Analog dan Digital: baud menghitung simbol; bit rate menghitung bit. Unsur istilah yang menyusunnya (cascade NF) diurai lebih dulu, sebab kekeliruan pada contoh penerapan gagasan cascade NF umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: kapasitas Shannon C = B log2(1 + SNR). Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks cascade NF.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada cascade NF, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang contoh penerapan gagasan cascade NF yang memuat cascade NF: diketahui dan ditanyakan ditulis lebih dulu, pakem PSK lebih kebal derau daripada ASK diterapkan pada cascade NF baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada cascade NF diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada cascade NF, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini contoh penerapan gagasan cascade NF dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang cascade NF") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang cascade NF" sebagai bekal masuk; tanpa bekal itu, cascade NF kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal contoh penerapan gagasan cascade NF untuk dipakai pada bab berikutnya, "Pendalaman: aplikasi di desain sistem komunikasi". Pada peta cabang Telekomunikasi, Jaringan, dan Pengolahan Sinyal, pokok ini bertumpu pada pakem BER memburuk saat derau mendekati sinyal dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada cascade NF ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (kapasitas Shannon C = B log2(1 + SNR)); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

</details>

<details>
<summary><h2>Bab 4: Pendalaman: aplikasi di desain sistem komunikasi</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Link Budget dan Noise Figure: Desain Sistem" (Bidang Kelistrikan, cabang Telekomunikasi, Jaringan, dan Pengolahan Sinyal, kelompok Sistem Komunikasi Analog dan Digital). Isi bab bergerak melalui mekanisme aplikasi di desain sistem komunikasi langkah demi langkah; Bukti, data, dan contoh pendukung aplikasi di desain sistem komunikasi; Sejarah singkat pemahaman tentang aplikasi di desain sistem komunikasi; Teknik pengukuran yang terkait dengan aplikasi di desain sistem komunikasi. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan pendalaman: aplikasi di desain sistem komunikasi sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Mekanisme aplikasi di desain sistem komunikasi langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi di desain sistem komunikasi secara tepat dalam rangkaian pendalaman: aplikasi di desain sistem komunikasi. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok aplikasi di desain sistem komunikasi tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme aplikasi di desain sistem komunikasi langkah demi langkah dalam pendalaman: aplikasi di desain sistem komunikasi</li>
    <li>Kerangka: BER memburuk saat derau mendekati sinyal; dimensi hitung terkait: PSK lebih kebal derau daripada ASK</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi di desain sistem komunikasi dipahami mengikuti pakem kelompok Sistem Komunikasi Analog dan Digital — baud menghitung simbol; bit rate menghitung bit. Pembaca dikenalkan pada kosakata pokoknya — aplikasi di desain sistem komunikasi — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di pendalaman: aplikasi di desain sistem komunikasi, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi di desain sistem komunikasi bertumpu pada pakem kelompok ini: indeks modulasi mengatur bandwidth FM. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi di desain sistem komunikasi dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi pendalaman: aplikasi di desain sistem komunikasi diambil kasus yang memuat aplikasi di desain sistem komunikasi, lalu aplikasi di desain sistem komunikasi dikerjakan mengikuti pakem kapasitas Shannon C = B log2(1 + SNR) sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi di desain sistem komunikasi dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi di desain sistem komunikasi harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pendalaman: aplikasi di desain sistem komunikasi. Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung aplikasi di desain sistem komunikasi") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, aplikasi di desain sistem komunikasi meletakkan bekal bagi seluruh rangkaian pendalaman: aplikasi di desain sistem komunikasi. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung aplikasi di desain sistem komunikasi", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Telekomunikasi, Jaringan, dan Pengolahan Sinyal, subbab ini menempati simpul yang menghubungkan pendalaman: aplikasi di desain sistem komunikasi dengan pakem ASK, FSK, PSK, QAM adalah modulasi digital dasar; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada aplikasi di desain sistem komunikasi, kekeliruan khas pembaca adalah tertukar antara aplikasi di desain sistem komunikasi dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung aplikasi di desain sistem komunikasi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi di desain sistem komunikasi secara tepat dalam rangkaian pendalaman: aplikasi di desain sistem komunikasi. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil aplikasi di desain sistem komunikasi dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam pendalaman: aplikasi di desain sistem komunikasi</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung aplikasi di desain sistem komunikasi pada subbab ini</li>
    <li>Kerangka: PSK lebih kebal derau daripada ASK; dimensi hitung terkait: BER memburuk saat derau mendekati sinyal</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi di desain sistem komunikasi dipahami mengikuti pakem kelompok Sistem Komunikasi Analog dan Digital — BER memburuk saat derau mendekati sinyal. Istilah penyusunnya — aplikasi di desain sistem komunikasi — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam pendalaman: aplikasi di desain sistem komunikasi. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi di desain sistem komunikasi bertumpu pada pakem kelompok ini: baud menghitung simbol; bit rate menghitung bit. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi di desain sistem komunikasi dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi pendalaman: aplikasi di desain sistem komunikasi diambil kasus yang memuat aplikasi di desain sistem komunikasi, lalu aplikasi di desain sistem komunikasi dikerjakan mengikuti pakem kapasitas Shannon C = B log2(1 + SNR) sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi di desain sistem komunikasi dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi di desain sistem komunikasi harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini pendalaman: aplikasi di desain sistem komunikasi dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Mekanisme aplikasi di desain sistem komunikasi langkah demi langkah") dan subbab berikutnya ("Sejarah singkat pemahaman tentang aplikasi di desain sistem komunikasi") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme aplikasi di desain sistem komunikasi langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, aplikasi di desain sistem komunikasi kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang aplikasi di desain sistem komunikasi", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Telekomunikasi, Jaringan, dan Pengolahan Sinyal, subbab ini menempati simpul yang menghubungkan pendalaman: aplikasi di desain sistem komunikasi dengan pakem indeks modulasi mengatur bandwidth FM; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>C. Sejarah singkat pemahaman tentang aplikasi di desain sistem komunikasi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi di desain sistem komunikasi secara tepat dalam rangkaian pendalaman: aplikasi di desain sistem komunikasi. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil aplikasi di desain sistem komunikasi dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang aplikasi di desain sistem komunikasi dalam pendalaman: aplikasi di desain sistem komunikasi</li>
    <li>Kerangka: ASK, FSK, PSK, QAM adalah modulasi digital dasar; kerangka kerja terkait: kapasitas Shannon C = B log2(1 + SNR)</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aplikasi di desain sistem komunikasi sebagaimana dirumuskan pakem kelompok Sistem Komunikasi Analog dan Digital: kapasitas Shannon C = B log2(1 + SNR). Istilah penyusunnya — aplikasi di desain sistem komunikasi — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam pendalaman: aplikasi di desain sistem komunikasi. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aplikasi di desain sistem komunikasi diringkas oleh pakem kelompok berikut: BER memburuk saat derau mendekati sinyal. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aplikasi di desain sistem komunikasi pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aplikasi di desain sistem komunikasi dari awal sampai akhir: rumusan soal, penerapan pakem baud menghitung simbol; bit rate menghitung bit pada aplikasi di desain sistem komunikasi, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aplikasi di desain sistem komunikasi yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aplikasi di desain sistem komunikasi dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pendalaman: aplikasi di desain sistem komunikasi. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung aplikasi di desain sistem komunikasi") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan aplikasi di desain sistem komunikasi") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung aplikasi di desain sistem komunikasi" sebagai bekal masuk; tanpa bekal itu, aplikasi di desain sistem komunikasi kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan aplikasi di desain sistem komunikasi", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Telekomunikasi, Jaringan, dan Pengolahan Sinyal ditopang oleh pakem ASK, FSK, PSK, QAM adalah modulasi digital dasar; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aplikasi di desain sistem komunikasi sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>D. Teknik pengukuran yang terkait dengan aplikasi di desain sistem komunikasi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi di desain sistem komunikasi secara tepat dalam rangkaian pendalaman: aplikasi di desain sistem komunikasi. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok aplikasi di desain sistem komunikasi tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan aplikasi di desain sistem komunikasi dalam pendalaman: aplikasi di desain sistem komunikasi</li>
    <li>Kerangka: BER memburuk saat derau mendekati sinyal; kerangka kerja terkait: ASK, FSK, PSK, QAM adalah modulasi digital dasar</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi di desain sistem komunikasi dipahami mengikuti pakem kelompok Sistem Komunikasi Analog dan Digital — ASK, FSK, PSK, QAM adalah modulasi digital dasar. Pembaca dikenalkan pada kosakata pokoknya — aplikasi di desain sistem komunikasi — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di pendalaman: aplikasi di desain sistem komunikasi, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi di desain sistem komunikasi bertumpu pada pakem kelompok ini: baud menghitung simbol; bit rate menghitung bit. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi di desain sistem komunikasi dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi pendalaman: aplikasi di desain sistem komunikasi diambil kasus yang memuat aplikasi di desain sistem komunikasi, lalu aplikasi di desain sistem komunikasi dikerjakan mengikuti pakem BER memburuk saat derau mendekati sinyal sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi di desain sistem komunikasi dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi di desain sistem komunikasi harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pendalaman: aplikasi di desain sistem komunikasi. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang aplikasi di desain sistem komunikasi") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam aplikasi di desain sistem komunikasi") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang aplikasi di desain sistem komunikasi" sebagai bekal masuk; tanpa bekal itu, aplikasi di desain sistem komunikasi kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam aplikasi di desain sistem komunikasi", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Telekomunikasi, Jaringan, dan Pengolahan Sinyal, subbab ini menempati simpul yang menghubungkan pendalaman: aplikasi di desain sistem komunikasi dengan pakem indeks modulasi mengatur bandwidth FM; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada aplikasi di desain sistem komunikasi, kekeliruan khas pembaca adalah tertukar antara aplikasi di desain sistem komunikasi dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>E. Perbandingan dengan pendekatan lain dalam aplikasi di desain sistem komunikasi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi di desain sistem komunikasi secara tepat dalam rangkaian pendalaman: aplikasi di desain sistem komunikasi. Pada akhir subbab, pembaca sanggup membedakan aplikasi di desain sistem komunikasi dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam pendalaman: aplikasi di desain sistem komunikasi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam aplikasi di desain sistem komunikasi dalam pendalaman: aplikasi di desain sistem komunikasi</li>
    <li>Kerangka: ASK, FSK, PSK, QAM adalah modulasi digital dasar; kerangka kerja terkait: BER memburuk saat derau mendekati sinyal</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi di desain sistem komunikasi, dibaca persis dalam pakem kelompok Sistem Komunikasi Analog dan Digital: kapasitas Shannon C = B log2(1 + SNR). Pembaca dikenalkan pada kosakata pokoknya — aplikasi di desain sistem komunikasi — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di pendalaman: aplikasi di desain sistem komunikasi, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: baud menghitung simbol; bit rate menghitung bit. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi di desain sistem komunikasi.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi di desain sistem komunikasi, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang pendalaman: aplikasi di desain sistem komunikasi yang memuat aplikasi di desain sistem komunikasi: diketahui dan ditanyakan ditulis lebih dulu, pakem PSK lebih kebal derau daripada ASK diterapkan pada aplikasi di desain sistem komunikasi baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi di desain sistem komunikasi diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi di desain sistem komunikasi, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pendalaman: aplikasi di desain sistem komunikasi. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan aplikasi di desain sistem komunikasi") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan aplikasi di desain sistem komunikasi" sebagai bekal masuk; tanpa bekal itu, aplikasi di desain sistem komunikasi kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal pendalaman: aplikasi di desain sistem komunikasi untuk dipakai pada bab berikutnya, "Sejarah perkembangan pemahaman tentang cascade NF". Pada peta cabang Telekomunikasi, Jaringan, dan Pengolahan Sinyal, pokok ini bertumpu pada pakem indeks modulasi mengatur bandwidth FM dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 5: Sejarah perkembangan pemahaman tentang cascade NF</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Link Budget dan Noise Figure: Desain Sistem" (Bidang Kelistrikan, cabang Telekomunikasi, Jaringan, dan Pengolahan Sinyal, kelompok Sistem Komunikasi Analog dan Digital). Isi bab bergerak melalui besaran penentu dan hubungan dasar cascade NF; Mekanisme cascade NF langkah demi langkah; Batas keabsahan dan kegagalan model cascade NF; Pertanyaan terbuka terkait cascade NF. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan sejarah perkembangan pemahaman tentang cascade NF sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar cascade NF</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan cascade NF secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang cascade NF. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok cascade NF tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam sejarah perkembangan pemahaman tentang cascade NF</li>
    <li>Pokok hubungan dasar cascade NF pada subbab ini</li>
    <li>Kerangka: ASK, FSK, PSK, QAM adalah modulasi digital dasar; kerangka kerja terkait: PSK lebih kebal derau daripada ASK</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: cascade NF dipahami mengikuti pakem kelompok Sistem Komunikasi Analog dan Digital — baud menghitung simbol; bit rate menghitung bit. Pembaca dikenalkan pada kosakata pokoknya — cascade NF — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di sejarah perkembangan pemahaman tentang cascade NF, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada cascade NF bertumpu pada pakem kelompok ini: BER memburuk saat derau mendekati sinyal. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal cascade NF dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi sejarah perkembangan pemahaman tentang cascade NF diambil kasus yang memuat cascade NF, lalu cascade NF dikerjakan mengikuti pakem PSK lebih kebal derau daripada ASK sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data cascade NF dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga cascade NF harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam sejarah perkembangan pemahaman tentang cascade NF. Ruang subbab berikutnya ("Mekanisme cascade NF langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, cascade NF meletakkan bekal bagi seluruh rangkaian sejarah perkembangan pemahaman tentang cascade NF. Ke depan, hasilnya diteruskan ke "Mekanisme cascade NF langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Telekomunikasi, Jaringan, dan Pengolahan Sinyal, subbab ini menempati simpul yang menghubungkan sejarah perkembangan pemahaman tentang cascade NF dengan pakem ASK, FSK, PSK, QAM adalah modulasi digital dasar; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada cascade NF, kekeliruan khas pembaca adalah tertukar antara cascade NF dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>B. Mekanisme cascade NF langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan cascade NF secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang cascade NF. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil cascade NF dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme cascade NF langkah demi langkah dalam sejarah perkembangan pemahaman tentang cascade NF</li>
    <li>Kerangka: indeks modulasi mengatur bandwidth FM; dimensi hitung terkait: BER memburuk saat derau mendekati sinyal</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: cascade NF dipahami mengikuti pakem kelompok Sistem Komunikasi Analog dan Digital — kapasitas Shannon C = B log2(1 + SNR). Unsur istilah yang menyusunnya (cascade NF) diurai lebih dulu, sebab kekeliruan pada sejarah perkembangan pemahaman tentang cascade NF umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada cascade NF bertumpu pada pakem kelompok ini: ASK, FSK, PSK, QAM adalah modulasi digital dasar. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal cascade NF dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi sejarah perkembangan pemahaman tentang cascade NF diambil kasus yang memuat cascade NF, lalu cascade NF dikerjakan mengikuti pakem indeks modulasi mengatur bandwidth FM sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data cascade NF dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga cascade NF harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini sejarah perkembangan pemahaman tentang cascade NF dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar cascade NF") dan subbab berikutnya ("Batas keabsahan dan kegagalan model cascade NF") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar cascade NF" sebagai bekal masuk; tanpa bekal itu, cascade NF kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model cascade NF", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Telekomunikasi, Jaringan, dan Pengolahan Sinyal, subbab ini menempati simpul yang menghubungkan sejarah perkembangan pemahaman tentang cascade NF dengan pakem BER memburuk saat derau mendekati sinyal; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada cascade NF, kekeliruan khas pembaca adalah tertukar antara cascade NF dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>C. Batas keabsahan dan kegagalan model cascade NF</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan cascade NF secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang cascade NF. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai cascade NF — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam sejarah perkembangan pemahaman tentang cascade NF</li>
    <li>Pokok kegagalan model cascade NF pada subbab ini</li>
    <li>Kerangka: ASK, FSK, PSK, QAM adalah modulasi digital dasar; kerangka kerja terkait: baud menghitung simbol; bit rate menghitung bit</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: cascade NF dipahami mengikuti pakem kelompok Sistem Komunikasi Analog dan Digital — kapasitas Shannon C = B log2(1 + SNR). Pembaca dikenalkan pada kosakata pokoknya — cascade NF — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di sejarah perkembangan pemahaman tentang cascade NF, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada cascade NF bertumpu pada pakem kelompok ini: indeks modulasi mengatur bandwidth FM. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal cascade NF dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi sejarah perkembangan pemahaman tentang cascade NF diambil kasus yang memuat cascade NF, lalu cascade NF dikerjakan mengikuti pakem PSK lebih kebal derau daripada ASK sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data cascade NF dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga cascade NF harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam sejarah perkembangan pemahaman tentang cascade NF. Ruang subbab sebelumnya ("Mekanisme cascade NF langkah demi langkah") dan subbab berikutnya ("Pertanyaan terbuka terkait cascade NF") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme cascade NF langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, cascade NF kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait cascade NF", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Telekomunikasi, Jaringan, dan Pengolahan Sinyal, subbab ini menempati simpul yang menghubungkan sejarah perkembangan pemahaman tentang cascade NF dengan pakem BER memburuk saat derau mendekati sinyal; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>D. Pertanyaan terbuka terkait cascade NF</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan cascade NF secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang cascade NF. Pada akhir subbab, pembaca sanggup membedakan cascade NF dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam sejarah perkembangan pemahaman tentang cascade NF.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait cascade NF dalam sejarah perkembangan pemahaman tentang cascade NF</li>
    <li>Kerangka: baud menghitung simbol; bit rate menghitung bit; kerangka kerja terkait: BER memburuk saat derau mendekati sinyal</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah cascade NF, dibaca persis dalam pakem kelompok Sistem Komunikasi Analog dan Digital: BER memburuk saat derau mendekati sinyal. Pembaca dikenalkan pada kosakata pokoknya — cascade NF — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di sejarah perkembangan pemahaman tentang cascade NF, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: PSK lebih kebal derau daripada ASK. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks cascade NF.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada cascade NF, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang sejarah perkembangan pemahaman tentang cascade NF yang memuat cascade NF: diketahui dan ditanyakan ditulis lebih dulu, pakem indeks modulasi mengatur bandwidth FM diterapkan pada cascade NF baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada cascade NF diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada cascade NF, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini sejarah perkembangan pemahaman tentang cascade NF dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model cascade NF") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan cascade NF") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model cascade NF" sebagai bekal masuk; tanpa bekal itu, cascade NF kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan cascade NF", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Telekomunikasi, Jaringan, dan Pengolahan Sinyal, pokok ini bertumpu pada pakem kapasitas Shannon C = B log2(1 + SNR) dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>E. Teknik pengukuran yang terkait dengan cascade NF</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan cascade NF secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang cascade NF. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok cascade NF tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan cascade NF dalam sejarah perkembangan pemahaman tentang cascade NF</li>
    <li>Kerangka: kapasitas Shannon C = B log2(1 + SNR); dimensi hitung terkait: indeks modulasi mengatur bandwidth FM</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti cascade NF sebagaimana dirumuskan pakem kelompok Sistem Komunikasi Analog dan Digital: PSK lebih kebal derau daripada ASK. Istilah penyusunnya — cascade NF — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam sejarah perkembangan pemahaman tentang cascade NF. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur cascade NF diringkas oleh pakem kelompok berikut: kapasitas Shannon C = B log2(1 + SNR). Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi cascade NF pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus cascade NF dari awal sampai akhir: rumusan soal, penerapan pakem indeks modulasi mengatur bandwidth FM pada cascade NF, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data cascade NF yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang cascade NF dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini sejarah perkembangan pemahaman tentang cascade NF dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait cascade NF") dan subbab berikutnya ("Sintesis sementara mengenai cascade NF") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait cascade NF" sebagai bekal masuk; tanpa bekal itu, cascade NF kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai cascade NF", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Telekomunikasi, Jaringan, dan Pengolahan Sinyal ditopang oleh pakem baud menghitung simbol; bit rate menghitung bit; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil cascade NF sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada cascade NF rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam sejarah perkembangan pemahaman tentang cascade NF. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem kapasitas Shannon C = B log2(1 + SNR), dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>F. Sintesis sementara mengenai cascade NF</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan cascade NF secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang cascade NF. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil cascade NF dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai cascade NF dalam sejarah perkembangan pemahaman tentang cascade NF</li>
    <li>Kerangka: baud menghitung simbol; bit rate menghitung bit; kerangka kerja terkait: BER memburuk saat derau mendekati sinyal</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah cascade NF, dibaca persis dalam pakem kelompok Sistem Komunikasi Analog dan Digital: PSK lebih kebal derau daripada ASK. Pembaca dikenalkan pada kosakata pokoknya — cascade NF — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di sejarah perkembangan pemahaman tentang cascade NF, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: ASK, FSK, PSK, QAM adalah modulasi digital dasar. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks cascade NF.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada cascade NF, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang sejarah perkembangan pemahaman tentang cascade NF yang memuat cascade NF: diketahui dan ditanyakan ditulis lebih dulu, pakem baud menghitung simbol; bit rate menghitung bit diterapkan pada cascade NF baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada cascade NF diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada cascade NF, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam sejarah perkembangan pemahaman tentang cascade NF. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan cascade NF") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan cascade NF" sebagai bekal masuk; tanpa bekal itu, cascade NF kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal sejarah perkembangan pemahaman tentang cascade NF untuk dipakai pada bab berikutnya, "Mekanisme di balik aplikasi di desain sistem komunikasi". Pada peta cabang Telekomunikasi, Jaringan, dan Pengolahan Sinyal, pokok ini bertumpu pada pakem BER memburuk saat derau mendekati sinyal dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 6: Mekanisme di balik aplikasi di desain sistem komunikasi</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Link Budget dan Noise Figure: Desain Sistem" (Bidang Kelistrikan, cabang Telekomunikasi, Jaringan, dan Pengolahan Sinyal, kelompok Sistem Komunikasi Analog dan Digital). Isi bab bergerak melalui bukti, data, dan contoh pendukung aplikasi di desain sistem komunikasi; Pertanyaan terbuka terkait aplikasi di desain sistem komunikasi; Sejarah singkat pemahaman tentang aplikasi di desain sistem komunikasi; Perbandingan dengan pendekatan lain dalam aplikasi di desain sistem komunikasi. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan mekanisme di balik aplikasi di desain sistem komunikasi sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Bukti, data, dan contoh pendukung aplikasi di desain sistem komunikasi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi di desain sistem komunikasi secara tepat dalam rangkaian mekanisme di balik aplikasi di desain sistem komunikasi. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil aplikasi di desain sistem komunikasi dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam mekanisme di balik aplikasi di desain sistem komunikasi</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung aplikasi di desain sistem komunikasi pada subbab ini</li>
    <li>Kerangka: ASK, FSK, PSK, QAM adalah modulasi digital dasar; kerangka kerja terkait: kapasitas Shannon C = B log2(1 + SNR)</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi di desain sistem komunikasi dipahami mengikuti pakem kelompok Sistem Komunikasi Analog dan Digital — BER memburuk saat derau mendekati sinyal. Unsur istilah yang menyusunnya (aplikasi di desain sistem komunikasi) diurai lebih dulu, sebab kekeliruan pada mekanisme di balik aplikasi di desain sistem komunikasi umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi di desain sistem komunikasi bertumpu pada pakem kelompok ini: baud menghitung simbol; bit rate menghitung bit. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi di desain sistem komunikasi dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi mekanisme di balik aplikasi di desain sistem komunikasi diambil kasus yang memuat aplikasi di desain sistem komunikasi, lalu aplikasi di desain sistem komunikasi dikerjakan mengikuti pakem indeks modulasi mengatur bandwidth FM sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi di desain sistem komunikasi dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi di desain sistem komunikasi harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam mekanisme di balik aplikasi di desain sistem komunikasi. Ruang subbab berikutnya ("Pertanyaan terbuka terkait aplikasi di desain sistem komunikasi") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, aplikasi di desain sistem komunikasi meletakkan bekal bagi seluruh rangkaian mekanisme di balik aplikasi di desain sistem komunikasi. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait aplikasi di desain sistem komunikasi", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Telekomunikasi, Jaringan, dan Pengolahan Sinyal, subbab ini menempati simpul yang menghubungkan mekanisme di balik aplikasi di desain sistem komunikasi dengan pakem ASK, FSK, PSK, QAM adalah modulasi digital dasar; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>B. Pertanyaan terbuka terkait aplikasi di desain sistem komunikasi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi di desain sistem komunikasi secara tepat dalam rangkaian mekanisme di balik aplikasi di desain sistem komunikasi. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil aplikasi di desain sistem komunikasi dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait aplikasi di desain sistem komunikasi dalam mekanisme di balik aplikasi di desain sistem komunikasi</li>
    <li>Kerangka: baud menghitung simbol; bit rate menghitung bit; kerangka kerja terkait: ASK, FSK, PSK, QAM adalah modulasi digital dasar</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi di desain sistem komunikasi dipahami mengikuti pakem kelompok Sistem Komunikasi Analog dan Digital — indeks modulasi mengatur bandwidth FM. Pembaca dikenalkan pada kosakata pokoknya — aplikasi di desain sistem komunikasi — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di mekanisme di balik aplikasi di desain sistem komunikasi, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi di desain sistem komunikasi bertumpu pada pakem kelompok ini: ASK, FSK, PSK, QAM adalah modulasi digital dasar. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi di desain sistem komunikasi dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi mekanisme di balik aplikasi di desain sistem komunikasi diambil kasus yang memuat aplikasi di desain sistem komunikasi, lalu aplikasi di desain sistem komunikasi dikerjakan mengikuti pakem PSK lebih kebal derau daripada ASK sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi di desain sistem komunikasi dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi di desain sistem komunikasi harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini mekanisme di balik aplikasi di desain sistem komunikasi dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung aplikasi di desain sistem komunikasi") dan subbab berikutnya ("Sejarah singkat pemahaman tentang aplikasi di desain sistem komunikasi") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung aplikasi di desain sistem komunikasi" sebagai bekal masuk; tanpa bekal itu, aplikasi di desain sistem komunikasi kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang aplikasi di desain sistem komunikasi", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Telekomunikasi, Jaringan, dan Pengolahan Sinyal, subbab ini menempati simpul yang menghubungkan mekanisme di balik aplikasi di desain sistem komunikasi dengan pakem baud menghitung simbol; bit rate menghitung bit; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>C. Sejarah singkat pemahaman tentang aplikasi di desain sistem komunikasi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi di desain sistem komunikasi secara tepat dalam rangkaian mekanisme di balik aplikasi di desain sistem komunikasi. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil aplikasi di desain sistem komunikasi dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang aplikasi di desain sistem komunikasi dalam mekanisme di balik aplikasi di desain sistem komunikasi</li>
    <li>Kerangka: kapasitas Shannon C = B log2(1 + SNR); dimensi hitung terkait: baud menghitung simbol; bit rate menghitung bit</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi di desain sistem komunikasi dipahami mengikuti pakem kelompok Sistem Komunikasi Analog dan Digital — baud menghitung simbol; bit rate menghitung bit. Istilah penyusunnya — aplikasi di desain sistem komunikasi — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam mekanisme di balik aplikasi di desain sistem komunikasi. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi di desain sistem komunikasi bertumpu pada pakem kelompok ini: PSK lebih kebal derau daripada ASK. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi di desain sistem komunikasi dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi mekanisme di balik aplikasi di desain sistem komunikasi diambil kasus yang memuat aplikasi di desain sistem komunikasi, lalu aplikasi di desain sistem komunikasi dikerjakan mengikuti pakem indeks modulasi mengatur bandwidth FM sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi di desain sistem komunikasi dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi di desain sistem komunikasi harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini mekanisme di balik aplikasi di desain sistem komunikasi dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait aplikasi di desain sistem komunikasi") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam aplikasi di desain sistem komunikasi") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait aplikasi di desain sistem komunikasi" sebagai bekal masuk; tanpa bekal itu, aplikasi di desain sistem komunikasi kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam aplikasi di desain sistem komunikasi", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Telekomunikasi, Jaringan, dan Pengolahan Sinyal, subbab ini menempati simpul yang menghubungkan mekanisme di balik aplikasi di desain sistem komunikasi dengan pakem ASK, FSK, PSK, QAM adalah modulasi digital dasar; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>D. Perbandingan dengan pendekatan lain dalam aplikasi di desain sistem komunikasi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi di desain sistem komunikasi secara tepat dalam rangkaian mekanisme di balik aplikasi di desain sistem komunikasi. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil aplikasi di desain sistem komunikasi dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam aplikasi di desain sistem komunikasi dalam mekanisme di balik aplikasi di desain sistem komunikasi</li>
    <li>Kerangka: BER memburuk saat derau mendekati sinyal; kerangka kerja terkait: baud menghitung simbol; bit rate menghitung bit</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aplikasi di desain sistem komunikasi sebagaimana dirumuskan pakem kelompok Sistem Komunikasi Analog dan Digital: PSK lebih kebal derau daripada ASK. Unsur istilah yang menyusunnya (aplikasi di desain sistem komunikasi) diurai lebih dulu, sebab kekeliruan pada mekanisme di balik aplikasi di desain sistem komunikasi umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aplikasi di desain sistem komunikasi diringkas oleh pakem kelompok berikut: baud menghitung simbol; bit rate menghitung bit. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aplikasi di desain sistem komunikasi pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aplikasi di desain sistem komunikasi dari awal sampai akhir: rumusan soal, penerapan pakem indeks modulasi mengatur bandwidth FM pada aplikasi di desain sistem komunikasi, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aplikasi di desain sistem komunikasi yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aplikasi di desain sistem komunikasi dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini mekanisme di balik aplikasi di desain sistem komunikasi dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang aplikasi di desain sistem komunikasi") dan subbab berikutnya ("Sintesis sementara mengenai aplikasi di desain sistem komunikasi") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang aplikasi di desain sistem komunikasi" sebagai bekal masuk; tanpa bekal itu, aplikasi di desain sistem komunikasi kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai aplikasi di desain sistem komunikasi", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Telekomunikasi, Jaringan, dan Pengolahan Sinyal ditopang oleh pakem ASK, FSK, PSK, QAM adalah modulasi digital dasar; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aplikasi di desain sistem komunikasi sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>E. Sintesis sementara mengenai aplikasi di desain sistem komunikasi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi di desain sistem komunikasi secara tepat dalam rangkaian mekanisme di balik aplikasi di desain sistem komunikasi. Pada akhir subbab, pembaca sanggup membedakan aplikasi di desain sistem komunikasi dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam mekanisme di balik aplikasi di desain sistem komunikasi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai aplikasi di desain sistem komunikasi dalam mekanisme di balik aplikasi di desain sistem komunikasi</li>
    <li>Kerangka: kapasitas Shannon C = B log2(1 + SNR); dimensi hitung terkait: ASK, FSK, PSK, QAM adalah modulasi digital dasar</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aplikasi di desain sistem komunikasi sebagaimana dirumuskan pakem kelompok Sistem Komunikasi Analog dan Digital: indeks modulasi mengatur bandwidth FM. Istilah penyusunnya — aplikasi di desain sistem komunikasi — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam mekanisme di balik aplikasi di desain sistem komunikasi. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aplikasi di desain sistem komunikasi diringkas oleh pakem kelompok berikut: kapasitas Shannon C = B log2(1 + SNR). Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aplikasi di desain sistem komunikasi pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aplikasi di desain sistem komunikasi dari awal sampai akhir: rumusan soal, penerapan pakem baud menghitung simbol; bit rate menghitung bit pada aplikasi di desain sistem komunikasi, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aplikasi di desain sistem komunikasi yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aplikasi di desain sistem komunikasi dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam mekanisme di balik aplikasi di desain sistem komunikasi. Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam aplikasi di desain sistem komunikasi") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Perbandingan dengan pendekatan lain dalam aplikasi di desain sistem komunikasi" sebagai bekal masuk; tanpa bekal itu, aplikasi di desain sistem komunikasi kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal mekanisme di balik aplikasi di desain sistem komunikasi untuk dipakai pada bab berikutnya, "Besaran dan hubungan kunci pada noise figure (NF)". Kedudukan subbab ini pada cabang Telekomunikasi, Jaringan, dan Pengolahan Sinyal ditopang oleh pakem PSK lebih kebal derau daripada ASK; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aplikasi di desain sistem komunikasi sebagai bahan mentahnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 7: Besaran dan hubungan kunci pada noise figure (NF)</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Link Budget dan Noise Figure: Desain Sistem" (Bidang Kelistrikan, cabang Telekomunikasi, Jaringan, dan Pengolahan Sinyal, kelompok Sistem Komunikasi Analog dan Digital). Isi bab bergerak melalui penerapan noise figure (NF) pada kasus nyata; Batas keabsahan dan kegagalan model noise figure (NF); Salah tafsir yang lazim mengenai noise figure (NF); Pertanyaan terbuka terkait noise figure (NF). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan besaran dan hubungan kunci pada noise figure (NF) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Penerapan noise figure (NF) pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan noise figure (NF) secara tepat dalam rangkaian besaran dan hubungan kunci pada noise figure (NF). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai noise figure (NF) — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan noise figure (NF) pada kasus nyata dalam besaran dan hubungan kunci pada noise figure (NF)</li>
    <li>Kerangka: kapasitas Shannon C = B log2(1 + SNR); dimensi hitung terkait: baud menghitung simbol; bit rate menghitung bit</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: noise figure (NF) dipahami mengikuti pakem kelompok Sistem Komunikasi Analog dan Digital — kapasitas Shannon C = B log2(1 + SNR). Pembaca dikenalkan pada kosakata pokoknya — noise figure (NF) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di besaran dan hubungan kunci pada noise figure (NF), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada noise figure (NF) bertumpu pada pakem kelompok ini: PSK lebih kebal derau daripada ASK. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal noise figure (NF) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi besaran dan hubungan kunci pada noise figure (NF) diambil kasus yang memuat noise figure (NF), lalu noise figure (NF) dikerjakan mengikuti pakem BER memburuk saat derau mendekati sinyal sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data noise figure (NF) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga noise figure (NF) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam besaran dan hubungan kunci pada noise figure (NF). Ruang subbab berikutnya ("Batas keabsahan dan kegagalan model noise figure (NF)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, noise figure (NF) meletakkan bekal bagi seluruh rangkaian besaran dan hubungan kunci pada noise figure (NF). Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model noise figure (NF)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Telekomunikasi, Jaringan, dan Pengolahan Sinyal, subbab ini menempati simpul yang menghubungkan besaran dan hubungan kunci pada noise figure (NF) dengan pakem ASK, FSK, PSK, QAM adalah modulasi digital dasar; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada noise figure (NF), kekeliruan khas pembaca adalah tertukar antara noise figure (NF) dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>B. Batas keabsahan dan kegagalan model noise figure (NF)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan noise figure (NF) secara tepat dalam rangkaian besaran dan hubungan kunci pada noise figure (NF). Pada akhir subbab, pembaca sanggup membedakan noise figure (NF) dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam besaran dan hubungan kunci pada noise figure (NF).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam besaran dan hubungan kunci pada noise figure (NF)</li>
    <li>Pokok kegagalan model noise figure (NF) pada subbab ini</li>
    <li>Kerangka: BER memburuk saat derau mendekati sinyal; kerangka kerja terkait: ASK, FSK, PSK, QAM adalah modulasi digital dasar</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti noise figure (NF) sebagaimana dirumuskan pakem kelompok Sistem Komunikasi Analog dan Digital: baud menghitung simbol; bit rate menghitung bit. Unsur istilah yang menyusunnya (noise figure (NF)) diurai lebih dulu, sebab kekeliruan pada besaran dan hubungan kunci pada noise figure (NF) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur noise figure (NF) diringkas oleh pakem kelompok berikut: indeks modulasi mengatur bandwidth FM. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi noise figure (NF) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus noise figure (NF) dari awal sampai akhir: rumusan soal, penerapan pakem BER memburuk saat derau mendekati sinyal pada noise figure (NF), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data noise figure (NF) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang noise figure (NF) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam besaran dan hubungan kunci pada noise figure (NF). Ruang subbab sebelumnya ("Penerapan noise figure (NF) pada kasus nyata") dan subbab berikutnya ("Salah tafsir yang lazim mengenai noise figure (NF)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan noise figure (NF) pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, noise figure (NF) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai noise figure (NF)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Telekomunikasi, Jaringan, dan Pengolahan Sinyal ditopang oleh pakem kapasitas Shannon C = B log2(1 + SNR); dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil noise figure (NF) sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>C. Salah tafsir yang lazim mengenai noise figure (NF)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan noise figure (NF) secara tepat dalam rangkaian besaran dan hubungan kunci pada noise figure (NF). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil noise figure (NF) dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai noise figure (NF) dalam besaran dan hubungan kunci pada noise figure (NF)</li>
    <li>Kerangka: kapasitas Shannon C = B log2(1 + SNR); dimensi hitung terkait: baud menghitung simbol; bit rate menghitung bit</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti noise figure (NF) sebagaimana dirumuskan pakem kelompok Sistem Komunikasi Analog dan Digital: PSK lebih kebal derau daripada ASK. Unsur istilah yang menyusunnya (noise figure (NF)) diurai lebih dulu, sebab kekeliruan pada besaran dan hubungan kunci pada noise figure (NF) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur noise figure (NF) diringkas oleh pakem kelompok berikut: kapasitas Shannon C = B log2(1 + SNR). Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi noise figure (NF) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus noise figure (NF) dari awal sampai akhir: rumusan soal, penerapan pakem baud menghitung simbol; bit rate menghitung bit pada noise figure (NF), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data noise figure (NF) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang noise figure (NF) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam besaran dan hubungan kunci pada noise figure (NF). Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model noise figure (NF)") dan subbab berikutnya ("Pertanyaan terbuka terkait noise figure (NF)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model noise figure (NF)" sebagai bekal masuk; tanpa bekal itu, noise figure (NF) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait noise figure (NF)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Telekomunikasi, Jaringan, dan Pengolahan Sinyal ditopang oleh pakem ASK, FSK, PSK, QAM adalah modulasi digital dasar; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil noise figure (NF) sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada noise figure (NF) rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam besaran dan hubungan kunci pada noise figure (NF). Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem kapasitas Shannon C = B log2(1 + SNR), dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>D. Pertanyaan terbuka terkait noise figure (NF)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan noise figure (NF) secara tepat dalam rangkaian besaran dan hubungan kunci pada noise figure (NF). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil noise figure (NF) dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait noise figure (NF) dalam besaran dan hubungan kunci pada noise figure (NF)</li>
    <li>Kerangka: baud menghitung simbol; bit rate menghitung bit; kerangka kerja terkait: ASK, FSK, PSK, QAM adalah modulasi digital dasar</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah noise figure (NF), dibaca persis dalam pakem kelompok Sistem Komunikasi Analog dan Digital: BER memburuk saat derau mendekati sinyal. Istilah penyusunnya — noise figure (NF) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam besaran dan hubungan kunci pada noise figure (NF). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: kapasitas Shannon C = B log2(1 + SNR). Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks noise figure (NF).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada noise figure (NF), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang besaran dan hubungan kunci pada noise figure (NF) yang memuat noise figure (NF): diketahui dan ditanyakan ditulis lebih dulu, pakem PSK lebih kebal derau daripada ASK diterapkan pada noise figure (NF) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada noise figure (NF) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada noise figure (NF), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam besaran dan hubungan kunci pada noise figure (NF). Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai noise figure (NF)") dan subbab berikutnya ("Sejarah singkat pemahaman tentang noise figure (NF)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai noise figure (NF)" sebagai bekal masuk; tanpa bekal itu, noise figure (NF) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang noise figure (NF)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Telekomunikasi, Jaringan, dan Pengolahan Sinyal, pokok ini bertumpu pada pakem ASK, FSK, PSK, QAM adalah modulasi digital dasar dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>E. Sejarah singkat pemahaman tentang noise figure (NF)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan noise figure (NF) secara tepat dalam rangkaian besaran dan hubungan kunci pada noise figure (NF). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok noise figure (NF) tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang noise figure (NF) dalam besaran dan hubungan kunci pada noise figure (NF)</li>
    <li>Kerangka: baud menghitung simbol; bit rate menghitung bit; dimensi hitung terkait: BER memburuk saat derau mendekati sinyal</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah noise figure (NF), dibaca persis dalam pakem kelompok Sistem Komunikasi Analog dan Digital: indeks modulasi mengatur bandwidth FM. Istilah penyusunnya — noise figure (NF) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam besaran dan hubungan kunci pada noise figure (NF). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: baud menghitung simbol; bit rate menghitung bit. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks noise figure (NF).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada noise figure (NF), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang besaran dan hubungan kunci pada noise figure (NF) yang memuat noise figure (NF): diketahui dan ditanyakan ditulis lebih dulu, pakem ASK, FSK, PSK, QAM adalah modulasi digital dasar diterapkan pada noise figure (NF) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada noise figure (NF) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada noise figure (NF), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam besaran dan hubungan kunci pada noise figure (NF). Ruang subbab sebelumnya ("Pertanyaan terbuka terkait noise figure (NF)") dan subbab berikutnya ("Sintesis sementara mengenai noise figure (NF)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait noise figure (NF)" sebagai bekal masuk; tanpa bekal itu, noise figure (NF) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai noise figure (NF)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Telekomunikasi, Jaringan, dan Pengolahan Sinyal, pokok ini bertumpu pada pakem kapasitas Shannon C = B log2(1 + SNR) dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>F. Sintesis sementara mengenai noise figure (NF)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan noise figure (NF) secara tepat dalam rangkaian besaran dan hubungan kunci pada noise figure (NF). Pada akhir subbab, pembaca sanggup membedakan noise figure (NF) dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam besaran dan hubungan kunci pada noise figure (NF).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai noise figure (NF) dalam besaran dan hubungan kunci pada noise figure (NF)</li>
    <li>Kerangka: PSK lebih kebal derau daripada ASK; dimensi hitung terkait: baud menghitung simbol; bit rate menghitung bit</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: noise figure (NF) dipahami mengikuti pakem kelompok Sistem Komunikasi Analog dan Digital — indeks modulasi mengatur bandwidth FM. Unsur istilah yang menyusunnya (noise figure (NF)) diurai lebih dulu, sebab kekeliruan pada besaran dan hubungan kunci pada noise figure (NF) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada noise figure (NF) bertumpu pada pakem kelompok ini: PSK lebih kebal derau daripada ASK. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal noise figure (NF) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi besaran dan hubungan kunci pada noise figure (NF) diambil kasus yang memuat noise figure (NF), lalu noise figure (NF) dikerjakan mengikuti pakem ASK, FSK, PSK, QAM adalah modulasi digital dasar sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data noise figure (NF) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga noise figure (NF) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini besaran dan hubungan kunci pada noise figure (NF) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang noise figure (NF)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang noise figure (NF)" sebagai bekal masuk; tanpa bekal itu, noise figure (NF) kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal besaran dan hubungan kunci pada noise figure (NF) untuk dipakai pada bab berikutnya, "Bukti dan data mengenai friis formula". Dalam susunan cabang Telekomunikasi, Jaringan, dan Pengolahan Sinyal, subbab ini menempati simpul yang menghubungkan besaran dan hubungan kunci pada noise figure (NF) dengan pakem baud menghitung simbol; bit rate menghitung bit; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 8: Bukti dan data mengenai friis formula</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Link Budget dan Noise Figure: Desain Sistem" (Bidang Kelistrikan, cabang Telekomunikasi, Jaringan, dan Pengolahan Sinyal, kelompok Sistem Komunikasi Analog dan Digital). Isi bab bergerak melalui pengertian friis formula dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar friis formula; Mekanisme friis formula langkah demi langkah; Penerapan friis formula pada kasus nyata. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan bukti dan data mengenai friis formula sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian friis formula dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan friis formula secara tepat dalam rangkaian bukti dan data mengenai friis formula. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok friis formula tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian friis formula dalam bukti dan data mengenai friis formula</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: PSK lebih kebal derau daripada ASK; kerangka kerja terkait: ASK, FSK, PSK, QAM adalah modulasi digital dasar</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: friis formula dipahami mengikuti pakem kelompok Sistem Komunikasi Analog dan Digital — baud menghitung simbol; bit rate menghitung bit. Pembaca dikenalkan pada kosakata pokoknya — friis formula — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di bukti dan data mengenai friis formula, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada friis formula bertumpu pada pakem kelompok ini: BER memburuk saat derau mendekati sinyal. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal friis formula dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi bukti dan data mengenai friis formula diambil kasus yang memuat friis formula, lalu friis formula dikerjakan mengikuti pakem ASK, FSK, PSK, QAM adalah modulasi digital dasar sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data friis formula dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga friis formula harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini bukti dan data mengenai friis formula dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar friis formula") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, friis formula meletakkan bekal bagi seluruh rangkaian bukti dan data mengenai friis formula. Ke depan, hasilnya diteruskan ke "Besaran penentu dan hubungan dasar friis formula", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Telekomunikasi, Jaringan, dan Pengolahan Sinyal, subbab ini menempati simpul yang menghubungkan bukti dan data mengenai friis formula dengan pakem indeks modulasi mengatur bandwidth FM; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar friis formula</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan friis formula secara tepat dalam rangkaian bukti dan data mengenai friis formula. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil friis formula dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam bukti dan data mengenai friis formula</li>
    <li>Pokok hubungan dasar friis formula pada subbab ini</li>
    <li>Kerangka: ASK, FSK, PSK, QAM adalah modulasi digital dasar; dimensi hitung terkait: baud menghitung simbol; bit rate menghitung bit</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah friis formula, dibaca persis dalam pakem kelompok Sistem Komunikasi Analog dan Digital: ASK, FSK, PSK, QAM adalah modulasi digital dasar. Unsur istilah yang menyusunnya (friis formula) diurai lebih dulu, sebab kekeliruan pada bukti dan data mengenai friis formula umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: indeks modulasi mengatur bandwidth FM. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks friis formula.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada friis formula, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang bukti dan data mengenai friis formula yang memuat friis formula: diketahui dan ditanyakan ditulis lebih dulu, pakem BER memburuk saat derau mendekati sinyal diterapkan pada friis formula baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada friis formula diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada friis formula, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam bukti dan data mengenai friis formula. Ruang subbab sebelumnya ("Pengertian friis formula dan kedudukannya dalam bab ini") dan subbab berikutnya ("Mekanisme friis formula langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian friis formula dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, friis formula kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Mekanisme friis formula langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Telekomunikasi, Jaringan, dan Pengolahan Sinyal, pokok ini bertumpu pada pakem baud menghitung simbol; bit rate menghitung bit dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada friis formula ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (indeks modulasi mengatur bandwidth FM); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>C. Mekanisme friis formula langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan friis formula secara tepat dalam rangkaian bukti dan data mengenai friis formula. Pada akhir subbab, pembaca sanggup membedakan friis formula dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam bukti dan data mengenai friis formula.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme friis formula langkah demi langkah dalam bukti dan data mengenai friis formula</li>
    <li>Kerangka: BER memburuk saat derau mendekati sinyal; dimensi hitung terkait: kapasitas Shannon C = B log2(1 + SNR)</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah friis formula, dibaca persis dalam pakem kelompok Sistem Komunikasi Analog dan Digital: ASK, FSK, PSK, QAM adalah modulasi digital dasar. Pembaca dikenalkan pada kosakata pokoknya — friis formula — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di bukti dan data mengenai friis formula, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: baud menghitung simbol; bit rate menghitung bit. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks friis formula.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada friis formula, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang bukti dan data mengenai friis formula yang memuat friis formula: diketahui dan ditanyakan ditulis lebih dulu, pakem indeks modulasi mengatur bandwidth FM diterapkan pada friis formula baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada friis formula diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada friis formula, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam bukti dan data mengenai friis formula. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar friis formula") dan subbab berikutnya ("Penerapan friis formula pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar friis formula" sebagai bekal masuk; tanpa bekal itu, friis formula kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan friis formula pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Telekomunikasi, Jaringan, dan Pengolahan Sinyal, pokok ini bertumpu pada pakem PSK lebih kebal derau daripada ASK dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada friis formula ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (baud menghitung simbol; bit rate menghitung bit); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>D. Penerapan friis formula pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan friis formula secara tepat dalam rangkaian bukti dan data mengenai friis formula. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok friis formula tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan friis formula pada kasus nyata dalam bukti dan data mengenai friis formula</li>
    <li>Kerangka: PSK lebih kebal derau daripada ASK; dimensi hitung terkait: baud menghitung simbol; bit rate menghitung bit</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: friis formula dipahami mengikuti pakem kelompok Sistem Komunikasi Analog dan Digital — ASK, FSK, PSK, QAM adalah modulasi digital dasar. Unsur istilah yang menyusunnya (friis formula) diurai lebih dulu, sebab kekeliruan pada bukti dan data mengenai friis formula umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada friis formula bertumpu pada pakem kelompok ini: baud menghitung simbol; bit rate menghitung bit. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal friis formula dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi bukti dan data mengenai friis formula diambil kasus yang memuat friis formula, lalu friis formula dikerjakan mengikuti pakem kapasitas Shannon C = B log2(1 + SNR) sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data friis formula dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga friis formula harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini bukti dan data mengenai friis formula dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Mekanisme friis formula langkah demi langkah") dan subbab berikutnya ("Batas keabsahan dan kegagalan model friis formula") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme friis formula langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, friis formula kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model friis formula", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Telekomunikasi, Jaringan, dan Pengolahan Sinyal, subbab ini menempati simpul yang menghubungkan bukti dan data mengenai friis formula dengan pakem PSK lebih kebal derau daripada ASK; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada friis formula, kekeliruan khas pembaca adalah tertukar antara friis formula dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>E. Batas keabsahan dan kegagalan model friis formula</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan friis formula secara tepat dalam rangkaian bukti dan data mengenai friis formula. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil friis formula dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam bukti dan data mengenai friis formula</li>
    <li>Pokok kegagalan model friis formula pada subbab ini</li>
    <li>Kerangka: ASK, FSK, PSK, QAM adalah modulasi digital dasar; kerangka kerja terkait: BER memburuk saat derau mendekati sinyal</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah friis formula, dibaca persis dalam pakem kelompok Sistem Komunikasi Analog dan Digital: ASK, FSK, PSK, QAM adalah modulasi digital dasar. Unsur istilah yang menyusunnya (friis formula) diurai lebih dulu, sebab kekeliruan pada bukti dan data mengenai friis formula umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: kapasitas Shannon C = B log2(1 + SNR). Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks friis formula.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada friis formula, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang bukti dan data mengenai friis formula yang memuat friis formula: diketahui dan ditanyakan ditulis lebih dulu, pakem PSK lebih kebal derau daripada ASK diterapkan pada friis formula baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada friis formula diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada friis formula, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam bukti dan data mengenai friis formula. Ruang subbab sebelumnya ("Penerapan friis formula pada kasus nyata") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam friis formula") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan friis formula pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, friis formula kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam friis formula", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Telekomunikasi, Jaringan, dan Pengolahan Sinyal, pokok ini bertumpu pada pakem indeks modulasi mengatur bandwidth FM dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>F. Perbandingan dengan pendekatan lain dalam friis formula</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan friis formula secara tepat dalam rangkaian bukti dan data mengenai friis formula. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai friis formula — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam friis formula dalam bukti dan data mengenai friis formula</li>
    <li>Kerangka: ASK, FSK, PSK, QAM adalah modulasi digital dasar; dimensi hitung terkait: baud menghitung simbol; bit rate menghitung bit</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti friis formula sebagaimana dirumuskan pakem kelompok Sistem Komunikasi Analog dan Digital: PSK lebih kebal derau daripada ASK. Istilah penyusunnya — friis formula — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam bukti dan data mengenai friis formula. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur friis formula diringkas oleh pakem kelompok berikut: baud menghitung simbol; bit rate menghitung bit. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi friis formula pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus friis formula dari awal sampai akhir: rumusan soal, penerapan pakem indeks modulasi mengatur bandwidth FM pada friis formula, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data friis formula yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang friis formula dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini bukti dan data mengenai friis formula dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model friis formula") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model friis formula" sebagai bekal masuk; tanpa bekal itu, friis formula kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal bukti dan data mengenai friis formula untuk dipakai pada bab berikutnya, "Contoh penerapan gagasan friis formula". Kedudukan subbab ini pada cabang Telekomunikasi, Jaringan, dan Pengolahan Sinyal ditopang oleh pakem BER memburuk saat derau mendekati sinyal; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil friis formula sebagai bahan mentahnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 9: Contoh penerapan gagasan friis formula</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Link Budget dan Noise Figure: Desain Sistem" (Bidang Kelistrikan, cabang Telekomunikasi, Jaringan, dan Pengolahan Sinyal, kelompok Sistem Komunikasi Analog dan Digital). Isi bab bergerak melalui besaran penentu dan hubungan dasar friis formula; Bukti, data, dan contoh pendukung friis formula; Batas keabsahan dan kegagalan model friis formula; Teknik pengukuran yang terkait dengan friis formula. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan contoh penerapan gagasan friis formula sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar friis formula</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan friis formula secara tepat dalam rangkaian contoh penerapan gagasan friis formula. Pada akhir subbab, pembaca sanggup membedakan friis formula dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam contoh penerapan gagasan friis formula.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam contoh penerapan gagasan friis formula</li>
    <li>Pokok hubungan dasar friis formula pada subbab ini</li>
    <li>Kerangka: indeks modulasi mengatur bandwidth FM; kerangka kerja terkait: PSK lebih kebal derau daripada ASK</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: friis formula dipahami mengikuti pakem kelompok Sistem Komunikasi Analog dan Digital — BER memburuk saat derau mendekati sinyal. Istilah penyusunnya — friis formula — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam contoh penerapan gagasan friis formula. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada friis formula bertumpu pada pakem kelompok ini: indeks modulasi mengatur bandwidth FM. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal friis formula dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi contoh penerapan gagasan friis formula diambil kasus yang memuat friis formula, lalu friis formula dikerjakan mengikuti pakem PSK lebih kebal derau daripada ASK sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data friis formula dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga friis formula harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam contoh penerapan gagasan friis formula. Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung friis formula") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, friis formula meletakkan bekal bagi seluruh rangkaian contoh penerapan gagasan friis formula. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung friis formula", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Telekomunikasi, Jaringan, dan Pengolahan Sinyal, subbab ini menempati simpul yang menghubungkan contoh penerapan gagasan friis formula dengan pakem kapasitas Shannon C = B log2(1 + SNR); menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada friis formula, kekeliruan khas pembaca adalah tertukar antara friis formula dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung friis formula</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan friis formula secara tepat dalam rangkaian contoh penerapan gagasan friis formula. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok friis formula tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam contoh penerapan gagasan friis formula</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung friis formula pada subbab ini</li>
    <li>Kerangka: ASK, FSK, PSK, QAM adalah modulasi digital dasar; dimensi hitung terkait: baud menghitung simbol; bit rate menghitung bit</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti friis formula sebagaimana dirumuskan pakem kelompok Sistem Komunikasi Analog dan Digital: BER memburuk saat derau mendekati sinyal. Unsur istilah yang menyusunnya (friis formula) diurai lebih dulu, sebab kekeliruan pada contoh penerapan gagasan friis formula umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur friis formula diringkas oleh pakem kelompok berikut: baud menghitung simbol; bit rate menghitung bit. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi friis formula pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus friis formula dari awal sampai akhir: rumusan soal, penerapan pakem kapasitas Shannon C = B log2(1 + SNR) pada friis formula, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data friis formula yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang friis formula dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini contoh penerapan gagasan friis formula dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar friis formula") dan subbab berikutnya ("Batas keabsahan dan kegagalan model friis formula") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar friis formula" sebagai bekal masuk; tanpa bekal itu, friis formula kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model friis formula", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Telekomunikasi, Jaringan, dan Pengolahan Sinyal ditopang oleh pakem PSK lebih kebal derau daripada ASK; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil friis formula sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>C. Batas keabsahan dan kegagalan model friis formula</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan friis formula secara tepat dalam rangkaian contoh penerapan gagasan friis formula. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok friis formula tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam contoh penerapan gagasan friis formula</li>
    <li>Pokok kegagalan model friis formula pada subbab ini</li>
    <li>Kerangka: indeks modulasi mengatur bandwidth FM; kerangka kerja terkait: ASK, FSK, PSK, QAM adalah modulasi digital dasar</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah friis formula, dibaca persis dalam pakem kelompok Sistem Komunikasi Analog dan Digital: baud menghitung simbol; bit rate menghitung bit. Unsur istilah yang menyusunnya (friis formula) diurai lebih dulu, sebab kekeliruan pada contoh penerapan gagasan friis formula umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: BER memburuk saat derau mendekati sinyal. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks friis formula.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada friis formula, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang contoh penerapan gagasan friis formula yang memuat friis formula: diketahui dan ditanyakan ditulis lebih dulu, pakem PSK lebih kebal derau daripada ASK diterapkan pada friis formula baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada friis formula diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada friis formula, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam contoh penerapan gagasan friis formula. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung friis formula") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan friis formula") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung friis formula" sebagai bekal masuk; tanpa bekal itu, friis formula kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan friis formula", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Telekomunikasi, Jaringan, dan Pengolahan Sinyal, pokok ini bertumpu pada pakem kapasitas Shannon C = B log2(1 + SNR) dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>D. Teknik pengukuran yang terkait dengan friis formula</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan friis formula secara tepat dalam rangkaian contoh penerapan gagasan friis formula. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai friis formula — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan friis formula dalam contoh penerapan gagasan friis formula</li>
    <li>Kerangka: baud menghitung simbol; bit rate menghitung bit; kerangka kerja terkait: BER memburuk saat derau mendekati sinyal</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: friis formula dipahami mengikuti pakem kelompok Sistem Komunikasi Analog dan Digital — baud menghitung simbol; bit rate menghitung bit. Istilah penyusunnya — friis formula — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam contoh penerapan gagasan friis formula. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada friis formula bertumpu pada pakem kelompok ini: indeks modulasi mengatur bandwidth FM. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal friis formula dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi contoh penerapan gagasan friis formula diambil kasus yang memuat friis formula, lalu friis formula dikerjakan mengikuti pakem PSK lebih kebal derau daripada ASK sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data friis formula dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga friis formula harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam contoh penerapan gagasan friis formula. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model friis formula") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam friis formula") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model friis formula" sebagai bekal masuk; tanpa bekal itu, friis formula kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam friis formula", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Telekomunikasi, Jaringan, dan Pengolahan Sinyal, subbab ini menempati simpul yang menghubungkan contoh penerapan gagasan friis formula dengan pakem kapasitas Shannon C = B log2(1 + SNR); menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada friis formula, kekeliruan khas pembaca adalah tertukar antara friis formula dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>E. Perbandingan dengan pendekatan lain dalam friis formula</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan friis formula secara tepat dalam rangkaian contoh penerapan gagasan friis formula. Pada akhir subbab, pembaca sanggup membedakan friis formula dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam contoh penerapan gagasan friis formula.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam friis formula dalam contoh penerapan gagasan friis formula</li>
    <li>Kerangka: BER memburuk saat derau mendekati sinyal; dimensi hitung terkait: indeks modulasi mengatur bandwidth FM</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: friis formula dipahami mengikuti pakem kelompok Sistem Komunikasi Analog dan Digital — BER memburuk saat derau mendekati sinyal. Pembaca dikenalkan pada kosakata pokoknya — friis formula — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di contoh penerapan gagasan friis formula, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada friis formula bertumpu pada pakem kelompok ini: ASK, FSK, PSK, QAM adalah modulasi digital dasar. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal friis formula dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi contoh penerapan gagasan friis formula diambil kasus yang memuat friis formula, lalu friis formula dikerjakan mengikuti pakem PSK lebih kebal derau daripada ASK sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data friis formula dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga friis formula harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam contoh penerapan gagasan friis formula. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan friis formula") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan friis formula" sebagai bekal masuk; tanpa bekal itu, friis formula kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal contoh penerapan gagasan friis formula untuk dipakai pada bab berikutnya, "Salah tafsir yang lazim tentang link budget (Tx power, antenna gain, path loss, Rx sensitivity)". Dalam susunan cabang Telekomunikasi, Jaringan, dan Pengolahan Sinyal, subbab ini menempati simpul yang menghubungkan contoh penerapan gagasan friis formula dengan pakem indeks modulasi mengatur bandwidth FM; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 10: Salah tafsir yang lazim tentang link budget (Tx power, antenna gain, path loss, Rx sensitivity)</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Link Budget dan Noise Figure: Desain Sistem" (Bidang Kelistrikan, cabang Telekomunikasi, Jaringan, dan Pengolahan Sinyal, kelompok Sistem Komunikasi Analog dan Digital). Isi bab bergerak melalui pengertian link budget (Tx power, antenna gain, path loss, Rx sensitivity) dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar link budget (Tx power, antenna gain, path loss, Rx sensitivity); Mekanisme link budget (Tx power, antenna gain, path loss, Rx sensitivity) langkah demi langkah; Batas keabsahan dan kegagalan model link budget (Tx power, antenna gain, path loss, Rx sensitivity). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan salah tafsir yang lazim tentang link budget (Tx power, antenna gain, path loss, Rx sensitivity) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian link budget (Tx power, antenna gain, path loss, Rx sensitivity) dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan link budget (Tx power, antenna gain, path loss, Rx sensitivity) secara tepat dalam rangkaian salah tafsir yang lazim tentang link budget (Tx power, antenna gain, path loss, Rx sensitivity). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok link budget (Tx power tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian link budget (Tx power dalam salah tafsir yang lazim tentang link budget (Tx power, antenna gain, path loss, Rx sensitivity)</li>
    <li>Pokok antenna gain pada subbab ini</li>
    <li>Pokok path loss pada subbab ini</li>
    <li>Kerangka: indeks modulasi mengatur bandwidth FM; kerangka kerja terkait: PSK lebih kebal derau daripada ASK</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti link budget (Tx power, antenna gain, path loss, Rx sensitivity) sebagaimana dirumuskan pakem kelompok Sistem Komunikasi Analog dan Digital: kapasitas Shannon C = B log2(1 + SNR). Istilah penyusunnya — link budget (Tx power; antenna gain; path loss — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam salah tafsir yang lazim tentang link budget (Tx power, antenna gain, path loss, Rx sensitivity). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur link budget (Tx power, antenna gain, path loss, Rx sensitivity) diringkas oleh pakem kelompok berikut: baud menghitung simbol; bit rate menghitung bit. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi link budget (Tx power, antenna gain, path loss, Rx sensitivity) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus link budget (Tx power dari awal sampai akhir: rumusan soal, penerapan pakem PSK lebih kebal derau daripada ASK pada link budget (Tx power, antenna gain, path loss, Rx sensitivity), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data link budget (Tx power yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang link budget (Tx power, antenna gain, path loss, Rx sensitivity) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam salah tafsir yang lazim tentang link budget (Tx power, antenna gain, path loss, Rx sensitivity). Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar link budget (Tx power, antenna gain, path loss, Rx sensitivity)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, link budget (Tx power, antenna gain, path loss, Rx sensitivity) meletakkan bekal bagi seluruh rangkaian salah tafsir yang lazim tentang link budget (Tx power, antenna gain, path loss, Rx sensitivity). Ke depan, hasilnya diteruskan ke "Besaran penentu dan hubungan dasar link budget (Tx power, antenna gain, path loss, Rx sensitivity)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Telekomunikasi, Jaringan, dan Pengolahan Sinyal ditopang oleh pakem ASK, FSK, PSK, QAM adalah modulasi digital dasar; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil link budget (Tx power, antenna gain, path loss, Rx sensitivity) sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar link budget (Tx power, antenna gain, path loss, Rx sensitivity)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan link budget (Tx power, antenna gain, path loss, Rx sensitivity) secara tepat dalam rangkaian salah tafsir yang lazim tentang link budget (Tx power, antenna gain, path loss, Rx sensitivity). Pada akhir subbab, pembaca sanggup membedakan link budget (Tx power dari antenna gain dan memilih pendekatan yang tepat untuk masing-masing di dalam salah tafsir yang lazim tentang link budget (Tx power, antenna gain, path loss, Rx sensitivity).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam salah tafsir yang lazim tentang link budget (Tx power, antenna gain, path loss, Rx sensitivity)</li>
    <li>Pokok hubungan dasar link budget (Tx power pada subbab ini</li>
    <li>Pokok antenna gain pada subbab ini</li>
    <li>Kerangka: ASK, FSK, PSK, QAM adalah modulasi digital dasar; dimensi hitung terkait: kapasitas Shannon C = B log2(1 + SNR)</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti link budget (Tx power, antenna gain, path loss, Rx sensitivity) sebagaimana dirumuskan pakem kelompok Sistem Komunikasi Analog dan Digital: baud menghitung simbol; bit rate menghitung bit. Unsur istilah yang menyusunnya (link budget (Tx power; antenna gain; path loss) diurai lebih dulu, sebab kekeliruan pada salah tafsir yang lazim tentang link budget (Tx power, antenna gain, path loss, Rx sensitivity) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur link budget (Tx power, antenna gain, path loss, Rx sensitivity) diringkas oleh pakem kelompok berikut: BER memburuk saat derau mendekati sinyal. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi link budget (Tx power, antenna gain, path loss, Rx sensitivity) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus link budget (Tx power dari awal sampai akhir: rumusan soal, penerapan pakem PSK lebih kebal derau daripada ASK pada link budget (Tx power, antenna gain, path loss, Rx sensitivity), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data link budget (Tx power yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang link budget (Tx power, antenna gain, path loss, Rx sensitivity) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam salah tafsir yang lazim tentang link budget (Tx power, antenna gain, path loss, Rx sensitivity). Ruang subbab sebelumnya ("Pengertian link budget (Tx power, antenna gain, path loss, Rx sensitivity) dan kedudukannya dalam bab ini") dan subbab berikutnya ("Mekanisme link budget (Tx power, antenna gain, path loss, Rx sensitivity) langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian link budget (Tx power, antenna gain, path loss, Rx sensitivity) dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, link budget (Tx power, antenna gain, path loss, Rx sensitivity) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Mekanisme link budget (Tx power, antenna gain, path loss, Rx sensitivity) langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Telekomunikasi, Jaringan, dan Pengolahan Sinyal ditopang oleh pakem kapasitas Shannon C = B log2(1 + SNR); dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil link budget (Tx power, antenna gain, path loss, Rx sensitivity) sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada link budget (Tx power, antenna gain, path loss, Rx sensitivity) rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam salah tafsir yang lazim tentang link budget (Tx power, antenna gain, path loss, Rx sensitivity). Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem BER memburuk saat derau mendekati sinyal, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>C. Mekanisme link budget (Tx power, antenna gain, path loss, Rx sensitivity) langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan link budget (Tx power, antenna gain, path loss, Rx sensitivity) secara tepat dalam rangkaian salah tafsir yang lazim tentang link budget (Tx power, antenna gain, path loss, Rx sensitivity). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok link budget (Tx power tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme link budget (Tx power dalam salah tafsir yang lazim tentang link budget (Tx power, antenna gain, path loss, Rx sensitivity)</li>
    <li>Pokok antenna gain pada subbab ini</li>
    <li>Pokok path loss pada subbab ini</li>
    <li>Kerangka: baud menghitung simbol; bit rate menghitung bit; dimensi hitung terkait: PSK lebih kebal derau daripada ASK</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti link budget (Tx power, antenna gain, path loss, Rx sensitivity) sebagaimana dirumuskan pakem kelompok Sistem Komunikasi Analog dan Digital: indeks modulasi mengatur bandwidth FM. Pembaca dikenalkan pada kosakata pokoknya — link budget (Tx power; antenna gain; path loss — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di salah tafsir yang lazim tentang link budget (Tx power, antenna gain, path loss, Rx sensitivity), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur link budget (Tx power, antenna gain, path loss, Rx sensitivity) diringkas oleh pakem kelompok berikut: PSK lebih kebal derau daripada ASK. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi link budget (Tx power, antenna gain, path loss, Rx sensitivity) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus link budget (Tx power dari awal sampai akhir: rumusan soal, penerapan pakem BER memburuk saat derau mendekati sinyal pada link budget (Tx power, antenna gain, path loss, Rx sensitivity), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data link budget (Tx power yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang link budget (Tx power, antenna gain, path loss, Rx sensitivity) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam salah tafsir yang lazim tentang link budget (Tx power, antenna gain, path loss, Rx sensitivity). Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar link budget (Tx power, antenna gain, path loss, Rx sensitivity)") dan subbab berikutnya ("Batas keabsahan dan kegagalan model link budget (Tx power, antenna gain, path loss, Rx sensitivity)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar link budget (Tx power, antenna gain, path loss, Rx sensitivity)" sebagai bekal masuk; tanpa bekal itu, link budget (Tx power, antenna gain, path loss, Rx sensitivity) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model link budget (Tx power, antenna gain, path loss, Rx sensitivity)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Telekomunikasi, Jaringan, dan Pengolahan Sinyal ditopang oleh pakem ASK, FSK, PSK, QAM adalah modulasi digital dasar; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil link budget (Tx power, antenna gain, path loss, Rx sensitivity) sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada link budget (Tx power, antenna gain, path loss, Rx sensitivity) rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam salah tafsir yang lazim tentang link budget (Tx power, antenna gain, path loss, Rx sensitivity). Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem PSK lebih kebal derau daripada ASK, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>D. Batas keabsahan dan kegagalan model link budget (Tx power, antenna gain, path loss, Rx sensitivity)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan link budget (Tx power, antenna gain, path loss, Rx sensitivity) secara tepat dalam rangkaian salah tafsir yang lazim tentang link budget (Tx power, antenna gain, path loss, Rx sensitivity). Pada akhir subbab, pembaca sanggup membedakan link budget (Tx power dari antenna gain dan memilih pendekatan yang tepat untuk masing-masing di dalam salah tafsir yang lazim tentang link budget (Tx power, antenna gain, path loss, Rx sensitivity).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam salah tafsir yang lazim tentang link budget (Tx power, antenna gain, path loss, Rx sensitivity)</li>
    <li>Pokok kegagalan model link budget (Tx power pada subbab ini</li>
    <li>Pokok antenna gain pada subbab ini</li>
    <li>Kerangka: baud menghitung simbol; bit rate menghitung bit; kerangka kerja terkait: PSK lebih kebal derau daripada ASK</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: link budget (Tx power, antenna gain, path loss, Rx sensitivity) dipahami mengikuti pakem kelompok Sistem Komunikasi Analog dan Digital — BER memburuk saat derau mendekati sinyal. Unsur istilah yang menyusunnya (link budget (Tx power; antenna gain; path loss) diurai lebih dulu, sebab kekeliruan pada salah tafsir yang lazim tentang link budget (Tx power, antenna gain, path loss, Rx sensitivity) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada link budget (Tx power, antenna gain, path loss, Rx sensitivity) bertumpu pada pakem kelompok ini: indeks modulasi mengatur bandwidth FM. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal link budget (Tx power, antenna gain, path loss, Rx sensitivity) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi salah tafsir yang lazim tentang link budget (Tx power, antenna gain, path loss, Rx sensitivity) diambil kasus yang memuat link budget (Tx power, lalu link budget (Tx power, antenna gain, path loss, Rx sensitivity) dikerjakan mengikuti pakem PSK lebih kebal derau daripada ASK sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data link budget (Tx power dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga link budget (Tx power, antenna gain, path loss, Rx sensitivity) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam salah tafsir yang lazim tentang link budget (Tx power, antenna gain, path loss, Rx sensitivity). Ruang subbab sebelumnya ("Mekanisme link budget (Tx power, antenna gain, path loss, Rx sensitivity) langkah demi langkah") dan subbab berikutnya ("Salah tafsir yang lazim mengenai link budget (Tx power, antenna gain, path loss, Rx sensitivity)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme link budget (Tx power, antenna gain, path loss, Rx sensitivity) langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, link budget (Tx power, antenna gain, path loss, Rx sensitivity) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai link budget (Tx power, antenna gain, path loss, Rx sensitivity)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Telekomunikasi, Jaringan, dan Pengolahan Sinyal, subbab ini menempati simpul yang menghubungkan salah tafsir yang lazim tentang link budget (Tx power, antenna gain, path loss, Rx sensitivity) dengan pakem ASK, FSK, PSK, QAM adalah modulasi digital dasar; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>E. Salah tafsir yang lazim mengenai link budget (Tx power, antenna gain, path loss, Rx sensitivity)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan link budget (Tx power, antenna gain, path loss, Rx sensitivity) secara tepat dalam rangkaian salah tafsir yang lazim tentang link budget (Tx power, antenna gain, path loss, Rx sensitivity). Pada akhir subbab, pembaca sanggup membedakan link budget (Tx power dari antenna gain dan memilih pendekatan yang tepat untuk masing-masing di dalam salah tafsir yang lazim tentang link budget (Tx power, antenna gain, path loss, Rx sensitivity).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai link budget (Tx power dalam salah tafsir yang lazim tentang link budget (Tx power, antenna gain, path loss, Rx sensitivity)</li>
    <li>Pokok antenna gain pada subbab ini</li>
    <li>Pokok path loss pada subbab ini</li>
    <li>Kerangka: kapasitas Shannon C = B log2(1 + SNR); dimensi hitung terkait: ASK, FSK, PSK, QAM adalah modulasi digital dasar</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah link budget (Tx power, antenna gain, path loss, Rx sensitivity), dibaca persis dalam pakem kelompok Sistem Komunikasi Analog dan Digital: ASK, FSK, PSK, QAM adalah modulasi digital dasar. Unsur istilah yang menyusunnya (link budget (Tx power; antenna gain; path loss) diurai lebih dulu, sebab kekeliruan pada salah tafsir yang lazim tentang link budget (Tx power, antenna gain, path loss, Rx sensitivity) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: baud menghitung simbol; bit rate menghitung bit. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks link budget (Tx power, antenna gain, path loss, Rx sensitivity).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada link budget (Tx power, antenna gain, path loss, Rx sensitivity), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang salah tafsir yang lazim tentang link budget (Tx power, antenna gain, path loss, Rx sensitivity) yang memuat link budget (Tx power: diketahui dan ditanyakan ditulis lebih dulu, pakem BER memburuk saat derau mendekati sinyal diterapkan pada link budget (Tx power, antenna gain, path loss, Rx sensitivity) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada link budget (Tx power diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada link budget (Tx power, antenna gain, path loss, Rx sensitivity), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam salah tafsir yang lazim tentang link budget (Tx power, antenna gain, path loss, Rx sensitivity). Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model link budget (Tx power, antenna gain, path loss, Rx sensitivity)") dan subbab berikutnya ("Pertanyaan terbuka terkait link budget (Tx power, antenna gain, path loss, Rx sensitivity)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model link budget (Tx power, antenna gain, path loss, Rx sensitivity)" sebagai bekal masuk; tanpa bekal itu, link budget (Tx power, antenna gain, path loss, Rx sensitivity) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait link budget (Tx power, antenna gain, path loss, Rx sensitivity)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Telekomunikasi, Jaringan, dan Pengolahan Sinyal, pokok ini bertumpu pada pakem PSK lebih kebal derau daripada ASK dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada link budget (Tx power, antenna gain, path loss, Rx sensitivity) ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (baud menghitung simbol; bit rate menghitung bit); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>F. Pertanyaan terbuka terkait link budget (Tx power, antenna gain, path loss, Rx sensitivity)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan link budget (Tx power, antenna gain, path loss, Rx sensitivity) secara tepat dalam rangkaian salah tafsir yang lazim tentang link budget (Tx power, antenna gain, path loss, Rx sensitivity). Pada akhir subbab, pembaca sanggup membedakan link budget (Tx power dari antenna gain dan memilih pendekatan yang tepat untuk masing-masing di dalam salah tafsir yang lazim tentang link budget (Tx power, antenna gain, path loss, Rx sensitivity).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait link budget (Tx power dalam salah tafsir yang lazim tentang link budget (Tx power, antenna gain, path loss, Rx sensitivity)</li>
    <li>Pokok antenna gain pada subbab ini</li>
    <li>Pokok path loss pada subbab ini</li>
    <li>Kerangka: kapasitas Shannon C = B log2(1 + SNR); kerangka kerja terkait: BER memburuk saat derau mendekati sinyal</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti link budget (Tx power, antenna gain, path loss, Rx sensitivity) sebagaimana dirumuskan pakem kelompok Sistem Komunikasi Analog dan Digital: ASK, FSK, PSK, QAM adalah modulasi digital dasar. Istilah penyusunnya — link budget (Tx power; antenna gain; path loss — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam salah tafsir yang lazim tentang link budget (Tx power, antenna gain, path loss, Rx sensitivity). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur link budget (Tx power, antenna gain, path loss, Rx sensitivity) diringkas oleh pakem kelompok berikut: kapasitas Shannon C = B log2(1 + SNR). Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi link budget (Tx power, antenna gain, path loss, Rx sensitivity) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus link budget (Tx power dari awal sampai akhir: rumusan soal, penerapan pakem indeks modulasi mengatur bandwidth FM pada link budget (Tx power, antenna gain, path loss, Rx sensitivity), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data link budget (Tx power yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang link budget (Tx power, antenna gain, path loss, Rx sensitivity) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam salah tafsir yang lazim tentang link budget (Tx power, antenna gain, path loss, Rx sensitivity). Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai link budget (Tx power, antenna gain, path loss, Rx sensitivity)") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan link budget (Tx power, antenna gain, path loss, Rx sensitivity)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai link budget (Tx power, antenna gain, path loss, Rx sensitivity)" sebagai bekal masuk; tanpa bekal itu, link budget (Tx power, antenna gain, path loss, Rx sensitivity) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan link budget (Tx power, antenna gain, path loss, Rx sensitivity)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Telekomunikasi, Jaringan, dan Pengolahan Sinyal ditopang oleh pakem PSK lebih kebal derau daripada ASK; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil link budget (Tx power, antenna gain, path loss, Rx sensitivity) sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>G. Teknik pengukuran yang terkait dengan link budget (Tx power, antenna gain, path loss, Rx sensitivity)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan link budget (Tx power, antenna gain, path loss, Rx sensitivity) secara tepat dalam rangkaian salah tafsir yang lazim tentang link budget (Tx power, antenna gain, path loss, Rx sensitivity). Pada akhir subbab, pembaca sanggup membedakan link budget (Tx power dari antenna gain dan memilih pendekatan yang tepat untuk masing-masing di dalam salah tafsir yang lazim tentang link budget (Tx power, antenna gain, path loss, Rx sensitivity).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan link budget (Tx power dalam salah tafsir yang lazim tentang link budget (Tx power, antenna gain, path loss, Rx sensitivity)</li>
    <li>Pokok antenna gain pada subbab ini</li>
    <li>Pokok path loss pada subbab ini</li>
    <li>Kerangka: baud menghitung simbol; bit rate menghitung bit; dimensi hitung terkait: BER memburuk saat derau mendekati sinyal</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah link budget (Tx power, antenna gain, path loss, Rx sensitivity), dibaca persis dalam pakem kelompok Sistem Komunikasi Analog dan Digital: baud menghitung simbol; bit rate menghitung bit. Istilah penyusunnya — link budget (Tx power; antenna gain; path loss — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam salah tafsir yang lazim tentang link budget (Tx power, antenna gain, path loss, Rx sensitivity). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: indeks modulasi mengatur bandwidth FM. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks link budget (Tx power, antenna gain, path loss, Rx sensitivity).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada link budget (Tx power, antenna gain, path loss, Rx sensitivity), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang salah tafsir yang lazim tentang link budget (Tx power, antenna gain, path loss, Rx sensitivity) yang memuat link budget (Tx power: diketahui dan ditanyakan ditulis lebih dulu, pakem ASK, FSK, PSK, QAM adalah modulasi digital dasar diterapkan pada link budget (Tx power, antenna gain, path loss, Rx sensitivity) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada link budget (Tx power diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada link budget (Tx power, antenna gain, path loss, Rx sensitivity), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam salah tafsir yang lazim tentang link budget (Tx power, antenna gain, path loss, Rx sensitivity). Ruang subbab sebelumnya ("Pertanyaan terbuka terkait link budget (Tx power, antenna gain, path loss, Rx sensitivity)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait link budget (Tx power, antenna gain, path loss, Rx sensitivity)" sebagai bekal masuk; tanpa bekal itu, link budget (Tx power, antenna gain, path loss, Rx sensitivity) kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal salah tafsir yang lazim tentang link budget (Tx power, antenna gain, path loss, Rx sensitivity) untuk dipakai pada bab berikutnya, "Friis formula". Pada peta cabang Telekomunikasi, Jaringan, dan Pengolahan Sinyal, pokok ini bertumpu pada pakem BER memburuk saat derau mendekati sinyal dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada link budget (Tx power, antenna gain, path loss, Rx sensitivity) ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (indeks modulasi mengatur bandwidth FM); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

</details>

<details>
<summary><h2>Bab 11: Friis formula</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Link Budget dan Noise Figure: Desain Sistem" (Bidang Kelistrikan, cabang Telekomunikasi, Jaringan, dan Pengolahan Sinyal, kelompok Sistem Komunikasi Analog dan Digital). Isi bab bergerak melalui mekanisme friis formula langkah demi langkah; Penerapan friis formula pada kasus nyata; Batas keabsahan dan kegagalan model friis formula; Pertanyaan terbuka terkait friis formula. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan friis formula sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Mekanisme friis formula langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan friis formula secara tepat dalam rangkaian friis formula. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil friis formula dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme friis formula langkah demi langkah dalam friis formula</li>
    <li>Kerangka: kapasitas Shannon C = B log2(1 + SNR); dimensi hitung terkait: ASK, FSK, PSK, QAM adalah modulasi digital dasar</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah friis formula, dibaca persis dalam pakem kelompok Sistem Komunikasi Analog dan Digital: ASK, FSK, PSK, QAM adalah modulasi digital dasar. Pembaca dikenalkan pada kosakata pokoknya — friis formula — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di friis formula, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: indeks modulasi mengatur bandwidth FM. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks friis formula.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada friis formula, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang friis formula yang memuat friis formula: diketahui dan ditanyakan ditulis lebih dulu, pakem PSK lebih kebal derau daripada ASK diterapkan pada friis formula baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada friis formula diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada friis formula, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam friis formula. Ruang subbab berikutnya ("Penerapan friis formula pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, friis formula meletakkan bekal bagi seluruh rangkaian friis formula. Ke depan, hasilnya diteruskan ke "Penerapan friis formula pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Telekomunikasi, Jaringan, dan Pengolahan Sinyal, pokok ini bertumpu pada pakem kapasitas Shannon C = B log2(1 + SNR) dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada friis formula ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (indeks modulasi mengatur bandwidth FM); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>B. Penerapan friis formula pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan friis formula secara tepat dalam rangkaian friis formula. Pada akhir subbab, pembaca sanggup membedakan friis formula dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam friis formula.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan friis formula pada kasus nyata dalam friis formula</li>
    <li>Kerangka: ASK, FSK, PSK, QAM adalah modulasi digital dasar; dimensi hitung terkait: baud menghitung simbol; bit rate menghitung bit</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti friis formula sebagaimana dirumuskan pakem kelompok Sistem Komunikasi Analog dan Digital: baud menghitung simbol; bit rate menghitung bit. Pembaca dikenalkan pada kosakata pokoknya — friis formula — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di friis formula, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur friis formula diringkas oleh pakem kelompok berikut: ASK, FSK, PSK, QAM adalah modulasi digital dasar. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi friis formula pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus friis formula dari awal sampai akhir: rumusan soal, penerapan pakem PSK lebih kebal derau daripada ASK pada friis formula, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data friis formula yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang friis formula dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini friis formula dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Mekanisme friis formula langkah demi langkah") dan subbab berikutnya ("Batas keabsahan dan kegagalan model friis formula") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme friis formula langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, friis formula kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model friis formula", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Telekomunikasi, Jaringan, dan Pengolahan Sinyal ditopang oleh pakem indeks modulasi mengatur bandwidth FM; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil friis formula sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada friis formula rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam friis formula. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem ASK, FSK, PSK, QAM adalah modulasi digital dasar, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>C. Batas keabsahan dan kegagalan model friis formula</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan friis formula secara tepat dalam rangkaian friis formula. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil friis formula dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam friis formula</li>
    <li>Pokok kegagalan model friis formula pada subbab ini</li>
    <li>Kerangka: ASK, FSK, PSK, QAM adalah modulasi digital dasar; kerangka kerja terkait: BER memburuk saat derau mendekati sinyal</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti friis formula sebagaimana dirumuskan pakem kelompok Sistem Komunikasi Analog dan Digital: BER memburuk saat derau mendekati sinyal. Pembaca dikenalkan pada kosakata pokoknya — friis formula — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di friis formula, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur friis formula diringkas oleh pakem kelompok berikut: PSK lebih kebal derau daripada ASK. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi friis formula pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus friis formula dari awal sampai akhir: rumusan soal, penerapan pakem ASK, FSK, PSK, QAM adalah modulasi digital dasar pada friis formula, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data friis formula yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang friis formula dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam friis formula. Ruang subbab sebelumnya ("Penerapan friis formula pada kasus nyata") dan subbab berikutnya ("Pertanyaan terbuka terkait friis formula") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan friis formula pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, friis formula kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait friis formula", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Telekomunikasi, Jaringan, dan Pengolahan Sinyal ditopang oleh pakem baud menghitung simbol; bit rate menghitung bit; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil friis formula sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>D. Pertanyaan terbuka terkait friis formula</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan friis formula secara tepat dalam rangkaian friis formula. Pada akhir subbab, pembaca sanggup membedakan friis formula dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam friis formula.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait friis formula dalam friis formula</li>
    <li>Kerangka: PSK lebih kebal derau daripada ASK; dimensi hitung terkait: baud menghitung simbol; bit rate menghitung bit</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah friis formula, dibaca persis dalam pakem kelompok Sistem Komunikasi Analog dan Digital: ASK, FSK, PSK, QAM adalah modulasi digital dasar. Unsur istilah yang menyusunnya (friis formula) diurai lebih dulu, sebab kekeliruan pada friis formula umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: baud menghitung simbol; bit rate menghitung bit. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks friis formula.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada friis formula, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang friis formula yang memuat friis formula: diketahui dan ditanyakan ditulis lebih dulu, pakem indeks modulasi mengatur bandwidth FM diterapkan pada friis formula baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada friis formula diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada friis formula, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini friis formula dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model friis formula") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam friis formula") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model friis formula" sebagai bekal masuk; tanpa bekal itu, friis formula kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam friis formula", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Telekomunikasi, Jaringan, dan Pengolahan Sinyal, pokok ini bertumpu pada pakem BER memburuk saat derau mendekati sinyal dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>E. Perbandingan dengan pendekatan lain dalam friis formula</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan friis formula secara tepat dalam rangkaian friis formula. Pada akhir subbab, pembaca sanggup membedakan friis formula dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam friis formula.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam friis formula dalam friis formula</li>
    <li>Kerangka: ASK, FSK, PSK, QAM adalah modulasi digital dasar; kerangka kerja terkait: indeks modulasi mengatur bandwidth FM</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti friis formula sebagaimana dirumuskan pakem kelompok Sistem Komunikasi Analog dan Digital: indeks modulasi mengatur bandwidth FM. Pembaca dikenalkan pada kosakata pokoknya — friis formula — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di friis formula, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur friis formula diringkas oleh pakem kelompok berikut: kapasitas Shannon C = B log2(1 + SNR). Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi friis formula pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus friis formula dari awal sampai akhir: rumusan soal, penerapan pakem BER memburuk saat derau mendekati sinyal pada friis formula, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data friis formula yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang friis formula dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam friis formula. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait friis formula") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait friis formula" sebagai bekal masuk; tanpa bekal itu, friis formula kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal friis formula untuk dipakai pada bab berikutnya, "Aplikasi di desain sistem komunikasi". Kedudukan subbab ini pada cabang Telekomunikasi, Jaringan, dan Pengolahan Sinyal ditopang oleh pakem PSK lebih kebal derau daripada ASK; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil friis formula sebagai bahan mentahnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 12: Aplikasi di desain sistem komunikasi</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Link Budget dan Noise Figure: Desain Sistem" (Bidang Kelistrikan, cabang Telekomunikasi, Jaringan, dan Pengolahan Sinyal, kelompok Sistem Komunikasi Analog dan Digital). Isi bab bergerak melalui pengertian aplikasi di desain sistem komunikasi dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar aplikasi di desain sistem komunikasi; Penerapan aplikasi di desain sistem komunikasi pada kasus nyata; Salah tafsir yang lazim mengenai aplikasi di desain sistem komunikasi. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan aplikasi di desain sistem komunikasi sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian aplikasi di desain sistem komunikasi dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi di desain sistem komunikasi secara tepat dalam rangkaian aplikasi di desain sistem komunikasi. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok aplikasi di desain sistem komunikasi tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian aplikasi di desain sistem komunikasi dalam aplikasi di desain sistem komunikasi</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: PSK lebih kebal derau daripada ASK; kerangka kerja terkait: baud menghitung simbol; bit rate menghitung bit</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi di desain sistem komunikasi dipahami mengikuti pakem kelompok Sistem Komunikasi Analog dan Digital — PSK lebih kebal derau daripada ASK. Unsur istilah yang menyusunnya (aplikasi di desain sistem komunikasi) diurai lebih dulu, sebab kekeliruan pada aplikasi di desain sistem komunikasi umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi di desain sistem komunikasi bertumpu pada pakem kelompok ini: baud menghitung simbol; bit rate menghitung bit. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi di desain sistem komunikasi dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi aplikasi di desain sistem komunikasi diambil kasus yang memuat aplikasi di desain sistem komunikasi, lalu aplikasi di desain sistem komunikasi dikerjakan mengikuti pakem ASK, FSK, PSK, QAM adalah modulasi digital dasar sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi di desain sistem komunikasi dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi di desain sistem komunikasi harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam aplikasi di desain sistem komunikasi. Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar aplikasi di desain sistem komunikasi") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, aplikasi di desain sistem komunikasi meletakkan bekal bagi seluruh rangkaian aplikasi di desain sistem komunikasi. Ke depan, hasilnya diteruskan ke "Besaran penentu dan hubungan dasar aplikasi di desain sistem komunikasi", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Telekomunikasi, Jaringan, dan Pengolahan Sinyal, subbab ini menempati simpul yang menghubungkan aplikasi di desain sistem komunikasi dengan pakem indeks modulasi mengatur bandwidth FM; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar aplikasi di desain sistem komunikasi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi di desain sistem komunikasi secara tepat dalam rangkaian aplikasi di desain sistem komunikasi. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil aplikasi di desain sistem komunikasi dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam aplikasi di desain sistem komunikasi</li>
    <li>Pokok hubungan dasar aplikasi di desain sistem komunikasi pada subbab ini</li>
    <li>Kerangka: baud menghitung simbol; bit rate menghitung bit; kerangka kerja terkait: ASK, FSK, PSK, QAM adalah modulasi digital dasar</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aplikasi di desain sistem komunikasi sebagaimana dirumuskan pakem kelompok Sistem Komunikasi Analog dan Digital: PSK lebih kebal derau daripada ASK. Unsur istilah yang menyusunnya (aplikasi di desain sistem komunikasi) diurai lebih dulu, sebab kekeliruan pada aplikasi di desain sistem komunikasi umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aplikasi di desain sistem komunikasi diringkas oleh pakem kelompok berikut: BER memburuk saat derau mendekati sinyal. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aplikasi di desain sistem komunikasi pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aplikasi di desain sistem komunikasi dari awal sampai akhir: rumusan soal, penerapan pakem baud menghitung simbol; bit rate menghitung bit pada aplikasi di desain sistem komunikasi, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aplikasi di desain sistem komunikasi yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aplikasi di desain sistem komunikasi dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam aplikasi di desain sistem komunikasi. Ruang subbab sebelumnya ("Pengertian aplikasi di desain sistem komunikasi dan kedudukannya dalam bab ini") dan subbab berikutnya ("Penerapan aplikasi di desain sistem komunikasi pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian aplikasi di desain sistem komunikasi dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, aplikasi di desain sistem komunikasi kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan aplikasi di desain sistem komunikasi pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Telekomunikasi, Jaringan, dan Pengolahan Sinyal ditopang oleh pakem kapasitas Shannon C = B log2(1 + SNR); dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aplikasi di desain sistem komunikasi sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada aplikasi di desain sistem komunikasi rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam aplikasi di desain sistem komunikasi. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem BER memburuk saat derau mendekati sinyal, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>C. Penerapan aplikasi di desain sistem komunikasi pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi di desain sistem komunikasi secara tepat dalam rangkaian aplikasi di desain sistem komunikasi. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai aplikasi di desain sistem komunikasi — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan aplikasi di desain sistem komunikasi pada kasus nyata dalam aplikasi di desain sistem komunikasi</li>
    <li>Kerangka: ASK, FSK, PSK, QAM adalah modulasi digital dasar; kerangka kerja terkait: PSK lebih kebal derau daripada ASK</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi di desain sistem komunikasi, dibaca persis dalam pakem kelompok Sistem Komunikasi Analog dan Digital: BER memburuk saat derau mendekati sinyal. Istilah penyusunnya — aplikasi di desain sistem komunikasi — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam aplikasi di desain sistem komunikasi. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: baud menghitung simbol; bit rate menghitung bit. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi di desain sistem komunikasi.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi di desain sistem komunikasi, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang aplikasi di desain sistem komunikasi yang memuat aplikasi di desain sistem komunikasi: diketahui dan ditanyakan ditulis lebih dulu, pakem ASK, FSK, PSK, QAM adalah modulasi digital dasar diterapkan pada aplikasi di desain sistem komunikasi baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi di desain sistem komunikasi diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi di desain sistem komunikasi, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini aplikasi di desain sistem komunikasi dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar aplikasi di desain sistem komunikasi") dan subbab berikutnya ("Salah tafsir yang lazim mengenai aplikasi di desain sistem komunikasi") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar aplikasi di desain sistem komunikasi" sebagai bekal masuk; tanpa bekal itu, aplikasi di desain sistem komunikasi kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai aplikasi di desain sistem komunikasi", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Telekomunikasi, Jaringan, dan Pengolahan Sinyal, pokok ini bertumpu pada pakem PSK lebih kebal derau daripada ASK dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada aplikasi di desain sistem komunikasi ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (baud menghitung simbol; bit rate menghitung bit); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>D. Salah tafsir yang lazim mengenai aplikasi di desain sistem komunikasi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi di desain sistem komunikasi secara tepat dalam rangkaian aplikasi di desain sistem komunikasi. Pada akhir subbab, pembaca sanggup membedakan aplikasi di desain sistem komunikasi dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam aplikasi di desain sistem komunikasi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai aplikasi di desain sistem komunikasi dalam aplikasi di desain sistem komunikasi</li>
    <li>Kerangka: baud menghitung simbol; bit rate menghitung bit; kerangka kerja terkait: BER memburuk saat derau mendekati sinyal</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi di desain sistem komunikasi dipahami mengikuti pakem kelompok Sistem Komunikasi Analog dan Digital — PSK lebih kebal derau daripada ASK. Unsur istilah yang menyusunnya (aplikasi di desain sistem komunikasi) diurai lebih dulu, sebab kekeliruan pada aplikasi di desain sistem komunikasi umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi di desain sistem komunikasi bertumpu pada pakem kelompok ini: ASK, FSK, PSK, QAM adalah modulasi digital dasar. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi di desain sistem komunikasi dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi aplikasi di desain sistem komunikasi diambil kasus yang memuat aplikasi di desain sistem komunikasi, lalu aplikasi di desain sistem komunikasi dikerjakan mengikuti pakem kapasitas Shannon C = B log2(1 + SNR) sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi di desain sistem komunikasi dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi di desain sistem komunikasi harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam aplikasi di desain sistem komunikasi. Ruang subbab sebelumnya ("Penerapan aplikasi di desain sistem komunikasi pada kasus nyata") dan subbab berikutnya ("Pertanyaan terbuka terkait aplikasi di desain sistem komunikasi") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan aplikasi di desain sistem komunikasi pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, aplikasi di desain sistem komunikasi kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait aplikasi di desain sistem komunikasi", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Telekomunikasi, Jaringan, dan Pengolahan Sinyal, subbab ini menempati simpul yang menghubungkan aplikasi di desain sistem komunikasi dengan pakem indeks modulasi mengatur bandwidth FM; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada aplikasi di desain sistem komunikasi, kekeliruan khas pembaca adalah tertukar antara aplikasi di desain sistem komunikasi dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>E. Pertanyaan terbuka terkait aplikasi di desain sistem komunikasi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi di desain sistem komunikasi secara tepat dalam rangkaian aplikasi di desain sistem komunikasi. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil aplikasi di desain sistem komunikasi dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait aplikasi di desain sistem komunikasi dalam aplikasi di desain sistem komunikasi</li>
    <li>Kerangka: indeks modulasi mengatur bandwidth FM; kerangka kerja terkait: BER memburuk saat derau mendekati sinyal</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aplikasi di desain sistem komunikasi sebagaimana dirumuskan pakem kelompok Sistem Komunikasi Analog dan Digital: baud menghitung simbol; bit rate menghitung bit. Istilah penyusunnya — aplikasi di desain sistem komunikasi — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam aplikasi di desain sistem komunikasi. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aplikasi di desain sistem komunikasi diringkas oleh pakem kelompok berikut: indeks modulasi mengatur bandwidth FM. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aplikasi di desain sistem komunikasi pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aplikasi di desain sistem komunikasi dari awal sampai akhir: rumusan soal, penerapan pakem PSK lebih kebal derau daripada ASK pada aplikasi di desain sistem komunikasi, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aplikasi di desain sistem komunikasi yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aplikasi di desain sistem komunikasi dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini aplikasi di desain sistem komunikasi dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai aplikasi di desain sistem komunikasi") dan subbab berikutnya ("Sejarah singkat pemahaman tentang aplikasi di desain sistem komunikasi") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai aplikasi di desain sistem komunikasi" sebagai bekal masuk; tanpa bekal itu, aplikasi di desain sistem komunikasi kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang aplikasi di desain sistem komunikasi", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Telekomunikasi, Jaringan, dan Pengolahan Sinyal ditopang oleh pakem kapasitas Shannon C = B log2(1 + SNR); dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aplikasi di desain sistem komunikasi sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>F. Sejarah singkat pemahaman tentang aplikasi di desain sistem komunikasi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi di desain sistem komunikasi secara tepat dalam rangkaian aplikasi di desain sistem komunikasi. Pada akhir subbab, pembaca sanggup membedakan aplikasi di desain sistem komunikasi dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam aplikasi di desain sistem komunikasi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang aplikasi di desain sistem komunikasi dalam aplikasi di desain sistem komunikasi</li>
    <li>Kerangka: ASK, FSK, PSK, QAM adalah modulasi digital dasar; dimensi hitung terkait: baud menghitung simbol; bit rate menghitung bit</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aplikasi di desain sistem komunikasi sebagaimana dirumuskan pakem kelompok Sistem Komunikasi Analog dan Digital: indeks modulasi mengatur bandwidth FM. Istilah penyusunnya — aplikasi di desain sistem komunikasi — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam aplikasi di desain sistem komunikasi. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aplikasi di desain sistem komunikasi diringkas oleh pakem kelompok berikut: baud menghitung simbol; bit rate menghitung bit. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aplikasi di desain sistem komunikasi pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aplikasi di desain sistem komunikasi dari awal sampai akhir: rumusan soal, penerapan pakem kapasitas Shannon C = B log2(1 + SNR) pada aplikasi di desain sistem komunikasi, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aplikasi di desain sistem komunikasi yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aplikasi di desain sistem komunikasi dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam aplikasi di desain sistem komunikasi. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait aplikasi di desain sistem komunikasi") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan aplikasi di desain sistem komunikasi") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait aplikasi di desain sistem komunikasi" sebagai bekal masuk; tanpa bekal itu, aplikasi di desain sistem komunikasi kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan aplikasi di desain sistem komunikasi", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Telekomunikasi, Jaringan, dan Pengolahan Sinyal ditopang oleh pakem ASK, FSK, PSK, QAM adalah modulasi digital dasar; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aplikasi di desain sistem komunikasi sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>G. Teknik pengukuran yang terkait dengan aplikasi di desain sistem komunikasi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi di desain sistem komunikasi secara tepat dalam rangkaian aplikasi di desain sistem komunikasi. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai aplikasi di desain sistem komunikasi — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan aplikasi di desain sistem komunikasi dalam aplikasi di desain sistem komunikasi</li>
    <li>Kerangka: ASK, FSK, PSK, QAM adalah modulasi digital dasar; kerangka kerja terkait: PSK lebih kebal derau daripada ASK</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aplikasi di desain sistem komunikasi sebagaimana dirumuskan pakem kelompok Sistem Komunikasi Analog dan Digital: baud menghitung simbol; bit rate menghitung bit. Pembaca dikenalkan pada kosakata pokoknya — aplikasi di desain sistem komunikasi — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di aplikasi di desain sistem komunikasi, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aplikasi di desain sistem komunikasi diringkas oleh pakem kelompok berikut: ASK, FSK, PSK, QAM adalah modulasi digital dasar. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aplikasi di desain sistem komunikasi pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aplikasi di desain sistem komunikasi dari awal sampai akhir: rumusan soal, penerapan pakem kapasitas Shannon C = B log2(1 + SNR) pada aplikasi di desain sistem komunikasi, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aplikasi di desain sistem komunikasi yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aplikasi di desain sistem komunikasi dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam aplikasi di desain sistem komunikasi. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang aplikasi di desain sistem komunikasi") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang aplikasi di desain sistem komunikasi" sebagai bekal masuk; tanpa bekal itu, aplikasi di desain sistem komunikasi kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal aplikasi di desain sistem komunikasi untuk dipakai pada bab berikutnya, "Parameter penentu dan sensitivitasnya pada cascade NF". Kedudukan subbab ini pada cabang Telekomunikasi, Jaringan, dan Pengolahan Sinyal ditopang oleh pakem BER memburuk saat derau mendekati sinyal; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aplikasi di desain sistem komunikasi sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada aplikasi di desain sistem komunikasi rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam aplikasi di desain sistem komunikasi. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem ASK, FSK, PSK, QAM adalah modulasi digital dasar, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

</details>

<details>
<summary><h2>Bab 13: Parameter penentu dan sensitivitasnya pada cascade NF</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Link Budget dan Noise Figure: Desain Sistem" (Bidang Kelistrikan, cabang Telekomunikasi, Jaringan, dan Pengolahan Sinyal, kelompok Sistem Komunikasi Analog dan Digital). Isi bab bergerak melalui pengertian cascade NF dan kedudukannya dalam bab ini; Mekanisme cascade NF langkah demi langkah; Penerapan cascade NF pada kasus nyata; Batas keabsahan dan kegagalan model cascade NF. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan parameter penentu dan sensitivitasnya pada cascade NF sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian cascade NF dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan cascade NF secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada cascade NF. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil cascade NF dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian cascade NF dalam parameter penentu dan sensitivitasnya pada cascade NF</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: baud menghitung simbol; bit rate menghitung bit; dimensi hitung terkait: BER memburuk saat derau mendekati sinyal</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: cascade NF dipahami mengikuti pakem kelompok Sistem Komunikasi Analog dan Digital — BER memburuk saat derau mendekati sinyal. Istilah penyusunnya — cascade NF — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam parameter penentu dan sensitivitasnya pada cascade NF. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada cascade NF bertumpu pada pakem kelompok ini: PSK lebih kebal derau daripada ASK. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal cascade NF dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi parameter penentu dan sensitivitasnya pada cascade NF diambil kasus yang memuat cascade NF, lalu cascade NF dikerjakan mengikuti pakem indeks modulasi mengatur bandwidth FM sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data cascade NF dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga cascade NF harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini parameter penentu dan sensitivitasnya pada cascade NF dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Mekanisme cascade NF langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, cascade NF meletakkan bekal bagi seluruh rangkaian parameter penentu dan sensitivitasnya pada cascade NF. Ke depan, hasilnya diteruskan ke "Mekanisme cascade NF langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Telekomunikasi, Jaringan, dan Pengolahan Sinyal, subbab ini menempati simpul yang menghubungkan parameter penentu dan sensitivitasnya pada cascade NF dengan pakem kapasitas Shannon C = B log2(1 + SNR); menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>B. Mekanisme cascade NF langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan cascade NF secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada cascade NF. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok cascade NF tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme cascade NF langkah demi langkah dalam parameter penentu dan sensitivitasnya pada cascade NF</li>
    <li>Kerangka: BER memburuk saat derau mendekati sinyal; kerangka kerja terkait: PSK lebih kebal derau daripada ASK</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti cascade NF sebagaimana dirumuskan pakem kelompok Sistem Komunikasi Analog dan Digital: BER memburuk saat derau mendekati sinyal. Istilah penyusunnya — cascade NF — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam parameter penentu dan sensitivitasnya pada cascade NF. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur cascade NF diringkas oleh pakem kelompok berikut: PSK lebih kebal derau daripada ASK. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi cascade NF pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus cascade NF dari awal sampai akhir: rumusan soal, penerapan pakem baud menghitung simbol; bit rate menghitung bit pada cascade NF, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data cascade NF yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang cascade NF dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam parameter penentu dan sensitivitasnya pada cascade NF. Ruang subbab sebelumnya ("Pengertian cascade NF dan kedudukannya dalam bab ini") dan subbab berikutnya ("Penerapan cascade NF pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian cascade NF dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, cascade NF kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan cascade NF pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Telekomunikasi, Jaringan, dan Pengolahan Sinyal ditopang oleh pakem ASK, FSK, PSK, QAM adalah modulasi digital dasar; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil cascade NF sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada cascade NF rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam parameter penentu dan sensitivitasnya pada cascade NF. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem PSK lebih kebal derau daripada ASK, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>C. Penerapan cascade NF pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan cascade NF secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada cascade NF. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok cascade NF tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan cascade NF pada kasus nyata dalam parameter penentu dan sensitivitasnya pada cascade NF</li>
    <li>Kerangka: ASK, FSK, PSK, QAM adalah modulasi digital dasar; kerangka kerja terkait: kapasitas Shannon C = B log2(1 + SNR)</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah cascade NF, dibaca persis dalam pakem kelompok Sistem Komunikasi Analog dan Digital: indeks modulasi mengatur bandwidth FM. Pembaca dikenalkan pada kosakata pokoknya — cascade NF — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di parameter penentu dan sensitivitasnya pada cascade NF, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: PSK lebih kebal derau daripada ASK. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks cascade NF.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada cascade NF, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang parameter penentu dan sensitivitasnya pada cascade NF yang memuat cascade NF: diketahui dan ditanyakan ditulis lebih dulu, pakem baud menghitung simbol; bit rate menghitung bit diterapkan pada cascade NF baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada cascade NF diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada cascade NF, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam parameter penentu dan sensitivitasnya pada cascade NF. Ruang subbab sebelumnya ("Mekanisme cascade NF langkah demi langkah") dan subbab berikutnya ("Batas keabsahan dan kegagalan model cascade NF") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme cascade NF langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, cascade NF kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model cascade NF", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Telekomunikasi, Jaringan, dan Pengolahan Sinyal, pokok ini bertumpu pada pakem kapasitas Shannon C = B log2(1 + SNR) dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada cascade NF ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (PSK lebih kebal derau daripada ASK); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>D. Batas keabsahan dan kegagalan model cascade NF</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan cascade NF secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada cascade NF. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok cascade NF tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam parameter penentu dan sensitivitasnya pada cascade NF</li>
    <li>Pokok kegagalan model cascade NF pada subbab ini</li>
    <li>Kerangka: baud menghitung simbol; bit rate menghitung bit; kerangka kerja terkait: ASK, FSK, PSK, QAM adalah modulasi digital dasar</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: cascade NF dipahami mengikuti pakem kelompok Sistem Komunikasi Analog dan Digital — PSK lebih kebal derau daripada ASK. Unsur istilah yang menyusunnya (cascade NF) diurai lebih dulu, sebab kekeliruan pada parameter penentu dan sensitivitasnya pada cascade NF umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada cascade NF bertumpu pada pakem kelompok ini: kapasitas Shannon C = B log2(1 + SNR). Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal cascade NF dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi parameter penentu dan sensitivitasnya pada cascade NF diambil kasus yang memuat cascade NF, lalu cascade NF dikerjakan mengikuti pakem BER memburuk saat derau mendekati sinyal sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data cascade NF dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga cascade NF harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini parameter penentu dan sensitivitasnya pada cascade NF dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Penerapan cascade NF pada kasus nyata") dan subbab berikutnya ("Salah tafsir yang lazim mengenai cascade NF") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan cascade NF pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, cascade NF kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai cascade NF", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Telekomunikasi, Jaringan, dan Pengolahan Sinyal, subbab ini menempati simpul yang menghubungkan parameter penentu dan sensitivitasnya pada cascade NF dengan pakem baud menghitung simbol; bit rate menghitung bit; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>E. Salah tafsir yang lazim mengenai cascade NF</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan cascade NF secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada cascade NF. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil cascade NF dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai cascade NF dalam parameter penentu dan sensitivitasnya pada cascade NF</li>
    <li>Kerangka: kapasitas Shannon C = B log2(1 + SNR); dimensi hitung terkait: ASK, FSK, PSK, QAM adalah modulasi digital dasar</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah cascade NF, dibaca persis dalam pakem kelompok Sistem Komunikasi Analog dan Digital: baud menghitung simbol; bit rate menghitung bit. Unsur istilah yang menyusunnya (cascade NF) diurai lebih dulu, sebab kekeliruan pada parameter penentu dan sensitivitasnya pada cascade NF umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: indeks modulasi mengatur bandwidth FM. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks cascade NF.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada cascade NF, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang parameter penentu dan sensitivitasnya pada cascade NF yang memuat cascade NF: diketahui dan ditanyakan ditulis lebih dulu, pakem BER memburuk saat derau mendekati sinyal diterapkan pada cascade NF baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada cascade NF diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada cascade NF, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam parameter penentu dan sensitivitasnya pada cascade NF. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model cascade NF") dan subbab berikutnya ("Pertanyaan terbuka terkait cascade NF") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model cascade NF" sebagai bekal masuk; tanpa bekal itu, cascade NF kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait cascade NF", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Telekomunikasi, Jaringan, dan Pengolahan Sinyal, pokok ini bertumpu pada pakem ASK, FSK, PSK, QAM adalah modulasi digital dasar dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada cascade NF ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (indeks modulasi mengatur bandwidth FM); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>F. Pertanyaan terbuka terkait cascade NF</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan cascade NF secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada cascade NF. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai cascade NF — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait cascade NF dalam parameter penentu dan sensitivitasnya pada cascade NF</li>
    <li>Kerangka: indeks modulasi mengatur bandwidth FM; dimensi hitung terkait: PSK lebih kebal derau daripada ASK</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti cascade NF sebagaimana dirumuskan pakem kelompok Sistem Komunikasi Analog dan Digital: ASK, FSK, PSK, QAM adalah modulasi digital dasar. Pembaca dikenalkan pada kosakata pokoknya — cascade NF — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di parameter penentu dan sensitivitasnya pada cascade NF, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur cascade NF diringkas oleh pakem kelompok berikut: BER memburuk saat derau mendekati sinyal. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi cascade NF pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus cascade NF dari awal sampai akhir: rumusan soal, penerapan pakem kapasitas Shannon C = B log2(1 + SNR) pada cascade NF, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data cascade NF yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang cascade NF dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini parameter penentu dan sensitivitasnya pada cascade NF dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai cascade NF") dan subbab berikutnya ("Sejarah singkat pemahaman tentang cascade NF") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai cascade NF" sebagai bekal masuk; tanpa bekal itu, cascade NF kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang cascade NF", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Telekomunikasi, Jaringan, dan Pengolahan Sinyal ditopang oleh pakem indeks modulasi mengatur bandwidth FM; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil cascade NF sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>G. Sejarah singkat pemahaman tentang cascade NF</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan cascade NF secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada cascade NF. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok cascade NF tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang cascade NF dalam parameter penentu dan sensitivitasnya pada cascade NF</li>
    <li>Kerangka: BER memburuk saat derau mendekati sinyal; dimensi hitung terkait: PSK lebih kebal derau daripada ASK</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah cascade NF, dibaca persis dalam pakem kelompok Sistem Komunikasi Analog dan Digital: baud menghitung simbol; bit rate menghitung bit. Istilah penyusunnya — cascade NF — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam parameter penentu dan sensitivitasnya pada cascade NF. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: PSK lebih kebal derau daripada ASK. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks cascade NF.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada cascade NF, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang parameter penentu dan sensitivitasnya pada cascade NF yang memuat cascade NF: diketahui dan ditanyakan ditulis lebih dulu, pakem ASK, FSK, PSK, QAM adalah modulasi digital dasar diterapkan pada cascade NF baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada cascade NF diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada cascade NF, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini parameter penentu dan sensitivitasnya pada cascade NF dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait cascade NF") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait cascade NF" sebagai bekal masuk; tanpa bekal itu, cascade NF kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal parameter penentu dan sensitivitasnya pada cascade NF untuk dipakai pada bab berikutnya, "Keterkaitan link budget (Tx power, antenna gain, path loss, Rx sensitivity) dengan bahasan lain di buku ini". Pada peta cabang Telekomunikasi, Jaringan, dan Pengolahan Sinyal, pokok ini bertumpu pada pakem BER memburuk saat derau mendekati sinyal dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 14: Keterkaitan link budget (Tx power, antenna gain, path loss, Rx sensitivity) dengan bahasan lain di buku ini</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Link Budget dan Noise Figure: Desain Sistem" (Bidang Kelistrikan, cabang Telekomunikasi, Jaringan, dan Pengolahan Sinyal, kelompok Sistem Komunikasi Analog dan Digital). Isi bab bergerak melalui bukti, data, dan contoh pendukung link budget (Tx power, antenna gain, path loss, Rx sensitivity); Batas keabsahan dan kegagalan model link budget (Tx power, antenna gain, path loss, Rx sensitivity); Salah tafsir yang lazim mengenai link budget (Tx power, antenna gain, path loss, Rx sensitivity); Perbandingan dengan pendekatan lain dalam link budget (Tx power, antenna gain, path loss, Rx sensitivity). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan keterkaitan link budget (Tx power, antenna gain, path loss, Rx sensitivity) dengan bahasan lain di buku ini sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Bukti, data, dan contoh pendukung link budget (Tx power, antenna gain, path loss, Rx sensitivity)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan link budget (Tx power, antenna gain, path loss, Rx sensitivity) secara tepat dalam rangkaian keterkaitan link budget (Tx power, antenna gain, path loss, Rx sensitivity) dengan bahasan lain di buku ini. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil link budget (Tx power dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam keterkaitan link budget (Tx power, antenna gain, path loss, Rx sensitivity) dengan bahasan lain di buku ini</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung link budget (Tx power pada subbab ini</li>
    <li>Kerangka: baud menghitung simbol; bit rate menghitung bit; dimensi hitung terkait: indeks modulasi mengatur bandwidth FM</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti link budget (Tx power, antenna gain, path loss, Rx sensitivity) sebagaimana dirumuskan pakem kelompok Sistem Komunikasi Analog dan Digital: PSK lebih kebal derau daripada ASK. Istilah penyusunnya — link budget (Tx power; antenna gain; path loss — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam keterkaitan link budget (Tx power, antenna gain, path loss, Rx sensitivity) dengan bahasan lain di buku ini. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur link budget (Tx power, antenna gain, path loss, Rx sensitivity) diringkas oleh pakem kelompok berikut: BER memburuk saat derau mendekati sinyal. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi link budget (Tx power, antenna gain, path loss, Rx sensitivity) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus link budget (Tx power dari awal sampai akhir: rumusan soal, penerapan pakem ASK, FSK, PSK, QAM adalah modulasi digital dasar pada link budget (Tx power, antenna gain, path loss, Rx sensitivity), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data link budget (Tx power yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang link budget (Tx power, antenna gain, path loss, Rx sensitivity) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam keterkaitan link budget (Tx power, antenna gain, path loss, Rx sensitivity) dengan bahasan lain di buku ini. Ruang subbab berikutnya ("Batas keabsahan dan kegagalan model link budget (Tx power, antenna gain, path loss, Rx sensitivity)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, link budget (Tx power, antenna gain, path loss, Rx sensitivity) meletakkan bekal bagi seluruh rangkaian keterkaitan link budget (Tx power, antenna gain, path loss, Rx sensitivity) dengan bahasan lain di buku ini. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model link budget (Tx power, antenna gain, path loss, Rx sensitivity)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Telekomunikasi, Jaringan, dan Pengolahan Sinyal ditopang oleh pakem baud menghitung simbol; bit rate menghitung bit; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil link budget (Tx power, antenna gain, path loss, Rx sensitivity) sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>B. Batas keabsahan dan kegagalan model link budget (Tx power, antenna gain, path loss, Rx sensitivity)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan link budget (Tx power, antenna gain, path loss, Rx sensitivity) secara tepat dalam rangkaian keterkaitan link budget (Tx power, antenna gain, path loss, Rx sensitivity) dengan bahasan lain di buku ini. Pada akhir subbab, pembaca sanggup membedakan link budget (Tx power dari antenna gain dan memilih pendekatan yang tepat untuk masing-masing di dalam keterkaitan link budget (Tx power, antenna gain, path loss, Rx sensitivity) dengan bahasan lain di buku ini.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam keterkaitan link budget (Tx power, antenna gain, path loss, Rx sensitivity) dengan bahasan lain di buku ini</li>
    <li>Pokok kegagalan model link budget (Tx power pada subbab ini</li>
    <li>Pokok antenna gain pada subbab ini</li>
    <li>Kerangka: indeks modulasi mengatur bandwidth FM; dimensi hitung terkait: ASK, FSK, PSK, QAM adalah modulasi digital dasar</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah link budget (Tx power, antenna gain, path loss, Rx sensitivity), dibaca persis dalam pakem kelompok Sistem Komunikasi Analog dan Digital: indeks modulasi mengatur bandwidth FM. Pembaca dikenalkan pada kosakata pokoknya — link budget (Tx power; antenna gain; path loss — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di keterkaitan link budget (Tx power, antenna gain, path loss, Rx sensitivity) dengan bahasan lain di buku ini, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: baud menghitung simbol; bit rate menghitung bit. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks link budget (Tx power, antenna gain, path loss, Rx sensitivity).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada link budget (Tx power, antenna gain, path loss, Rx sensitivity), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang keterkaitan link budget (Tx power, antenna gain, path loss, Rx sensitivity) dengan bahasan lain di buku ini yang memuat link budget (Tx power: diketahui dan ditanyakan ditulis lebih dulu, pakem BER memburuk saat derau mendekati sinyal diterapkan pada link budget (Tx power, antenna gain, path loss, Rx sensitivity) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada link budget (Tx power diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada link budget (Tx power, antenna gain, path loss, Rx sensitivity), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam keterkaitan link budget (Tx power, antenna gain, path loss, Rx sensitivity) dengan bahasan lain di buku ini. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung link budget (Tx power, antenna gain, path loss, Rx sensitivity)") dan subbab berikutnya ("Salah tafsir yang lazim mengenai link budget (Tx power, antenna gain, path loss, Rx sensitivity)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung link budget (Tx power, antenna gain, path loss, Rx sensitivity)" sebagai bekal masuk; tanpa bekal itu, link budget (Tx power, antenna gain, path loss, Rx sensitivity) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai link budget (Tx power, antenna gain, path loss, Rx sensitivity)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Telekomunikasi, Jaringan, dan Pengolahan Sinyal, pokok ini bertumpu pada pakem kapasitas Shannon C = B log2(1 + SNR) dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>C. Salah tafsir yang lazim mengenai link budget (Tx power, antenna gain, path loss, Rx sensitivity)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan link budget (Tx power, antenna gain, path loss, Rx sensitivity) secara tepat dalam rangkaian keterkaitan link budget (Tx power, antenna gain, path loss, Rx sensitivity) dengan bahasan lain di buku ini. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai link budget (Tx power — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai link budget (Tx power dalam keterkaitan link budget (Tx power, antenna gain, path loss, Rx sensitivity) dengan bahasan lain di buku ini</li>
    <li>Pokok antenna gain pada subbab ini</li>
    <li>Pokok path loss pada subbab ini</li>
    <li>Kerangka: indeks modulasi mengatur bandwidth FM; kerangka kerja terkait: BER memburuk saat derau mendekati sinyal</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti link budget (Tx power, antenna gain, path loss, Rx sensitivity) sebagaimana dirumuskan pakem kelompok Sistem Komunikasi Analog dan Digital: kapasitas Shannon C = B log2(1 + SNR). Unsur istilah yang menyusunnya (link budget (Tx power; antenna gain; path loss) diurai lebih dulu, sebab kekeliruan pada keterkaitan link budget (Tx power, antenna gain, path loss, Rx sensitivity) dengan bahasan lain di buku ini umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur link budget (Tx power, antenna gain, path loss, Rx sensitivity) diringkas oleh pakem kelompok berikut: BER memburuk saat derau mendekati sinyal. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi link budget (Tx power, antenna gain, path loss, Rx sensitivity) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus link budget (Tx power dari awal sampai akhir: rumusan soal, penerapan pakem PSK lebih kebal derau daripada ASK pada link budget (Tx power, antenna gain, path loss, Rx sensitivity), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data link budget (Tx power yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang link budget (Tx power, antenna gain, path loss, Rx sensitivity) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam keterkaitan link budget (Tx power, antenna gain, path loss, Rx sensitivity) dengan bahasan lain di buku ini. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model link budget (Tx power, antenna gain, path loss, Rx sensitivity)") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam link budget (Tx power, antenna gain, path loss, Rx sensitivity)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model link budget (Tx power, antenna gain, path loss, Rx sensitivity)" sebagai bekal masuk; tanpa bekal itu, link budget (Tx power, antenna gain, path loss, Rx sensitivity) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam link budget (Tx power, antenna gain, path loss, Rx sensitivity)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Telekomunikasi, Jaringan, dan Pengolahan Sinyal ditopang oleh pakem indeks modulasi mengatur bandwidth FM; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil link budget (Tx power, antenna gain, path loss, Rx sensitivity) sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada link budget (Tx power, antenna gain, path loss, Rx sensitivity) rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam keterkaitan link budget (Tx power, antenna gain, path loss, Rx sensitivity) dengan bahasan lain di buku ini. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem BER memburuk saat derau mendekati sinyal, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>D. Perbandingan dengan pendekatan lain dalam link budget (Tx power, antenna gain, path loss, Rx sensitivity)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan link budget (Tx power, antenna gain, path loss, Rx sensitivity) secara tepat dalam rangkaian keterkaitan link budget (Tx power, antenna gain, path loss, Rx sensitivity) dengan bahasan lain di buku ini. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai link budget (Tx power — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam link budget (Tx power dalam keterkaitan link budget (Tx power, antenna gain, path loss, Rx sensitivity) dengan bahasan lain di buku ini</li>
    <li>Pokok antenna gain pada subbab ini</li>
    <li>Pokok path loss pada subbab ini</li>
    <li>Kerangka: PSK lebih kebal derau daripada ASK; dimensi hitung terkait: baud menghitung simbol; bit rate menghitung bit</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: link budget (Tx power, antenna gain, path loss, Rx sensitivity) dipahami mengikuti pakem kelompok Sistem Komunikasi Analog dan Digital — ASK, FSK, PSK, QAM adalah modulasi digital dasar. Istilah penyusunnya — link budget (Tx power; antenna gain; path loss — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam keterkaitan link budget (Tx power, antenna gain, path loss, Rx sensitivity) dengan bahasan lain di buku ini. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada link budget (Tx power, antenna gain, path loss, Rx sensitivity) bertumpu pada pakem kelompok ini: indeks modulasi mengatur bandwidth FM. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal link budget (Tx power, antenna gain, path loss, Rx sensitivity) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi keterkaitan link budget (Tx power, antenna gain, path loss, Rx sensitivity) dengan bahasan lain di buku ini diambil kasus yang memuat link budget (Tx power, lalu link budget (Tx power, antenna gain, path loss, Rx sensitivity) dikerjakan mengikuti pakem baud menghitung simbol; bit rate menghitung bit sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data link budget (Tx power dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga link budget (Tx power, antenna gain, path loss, Rx sensitivity) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini keterkaitan link budget (Tx power, antenna gain, path loss, Rx sensitivity) dengan bahasan lain di buku ini dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai link budget (Tx power, antenna gain, path loss, Rx sensitivity)") dan subbab berikutnya ("Sintesis sementara mengenai link budget (Tx power, antenna gain, path loss, Rx sensitivity)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai link budget (Tx power, antenna gain, path loss, Rx sensitivity)" sebagai bekal masuk; tanpa bekal itu, link budget (Tx power, antenna gain, path loss, Rx sensitivity) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai link budget (Tx power, antenna gain, path loss, Rx sensitivity)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Telekomunikasi, Jaringan, dan Pengolahan Sinyal, subbab ini menempati simpul yang menghubungkan keterkaitan link budget (Tx power, antenna gain, path loss, Rx sensitivity) dengan bahasan lain di buku ini dengan pakem BER memburuk saat derau mendekati sinyal; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>E. Sintesis sementara mengenai link budget (Tx power, antenna gain, path loss, Rx sensitivity)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan link budget (Tx power, antenna gain, path loss, Rx sensitivity) secara tepat dalam rangkaian keterkaitan link budget (Tx power, antenna gain, path loss, Rx sensitivity) dengan bahasan lain di buku ini. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok link budget (Tx power tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai link budget (Tx power dalam keterkaitan link budget (Tx power, antenna gain, path loss, Rx sensitivity) dengan bahasan lain di buku ini</li>
    <li>Pokok antenna gain pada subbab ini</li>
    <li>Pokok path loss pada subbab ini</li>
    <li>Kerangka: PSK lebih kebal derau daripada ASK; kerangka kerja terkait: BER memburuk saat derau mendekati sinyal</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: link budget (Tx power, antenna gain, path loss, Rx sensitivity) dipahami mengikuti pakem kelompok Sistem Komunikasi Analog dan Digital — ASK, FSK, PSK, QAM adalah modulasi digital dasar. Unsur istilah yang menyusunnya (link budget (Tx power; antenna gain; path loss) diurai lebih dulu, sebab kekeliruan pada keterkaitan link budget (Tx power, antenna gain, path loss, Rx sensitivity) dengan bahasan lain di buku ini umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada link budget (Tx power, antenna gain, path loss, Rx sensitivity) bertumpu pada pakem kelompok ini: PSK lebih kebal derau daripada ASK. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal link budget (Tx power, antenna gain, path loss, Rx sensitivity) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi keterkaitan link budget (Tx power, antenna gain, path loss, Rx sensitivity) dengan bahasan lain di buku ini diambil kasus yang memuat link budget (Tx power, lalu link budget (Tx power, antenna gain, path loss, Rx sensitivity) dikerjakan mengikuti pakem baud menghitung simbol; bit rate menghitung bit sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data link budget (Tx power dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga link budget (Tx power, antenna gain, path loss, Rx sensitivity) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam keterkaitan link budget (Tx power, antenna gain, path loss, Rx sensitivity) dengan bahasan lain di buku ini. Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam link budget (Tx power, antenna gain, path loss, Rx sensitivity)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Perbandingan dengan pendekatan lain dalam link budget (Tx power, antenna gain, path loss, Rx sensitivity)" sebagai bekal masuk; tanpa bekal itu, link budget (Tx power, antenna gain, path loss, Rx sensitivity) kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal keterkaitan link budget (Tx power, antenna gain, path loss, Rx sensitivity) dengan bahasan lain di buku ini untuk dipakai pada bab berikutnya, "Keterkaitan cascade NF dengan bahasan lain di buku ini". Dalam susunan cabang Telekomunikasi, Jaringan, dan Pengolahan Sinyal, subbab ini menempati simpul yang menghubungkan keterkaitan link budget (Tx power, antenna gain, path loss, Rx sensitivity) dengan bahasan lain di buku ini dengan pakem kapasitas Shannon C = B log2(1 + SNR); menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 15: Keterkaitan cascade NF dengan bahasan lain di buku ini</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Link Budget dan Noise Figure: Desain Sistem" (Bidang Kelistrikan, cabang Telekomunikasi, Jaringan, dan Pengolahan Sinyal, kelompok Sistem Komunikasi Analog dan Digital). Isi bab bergerak melalui besaran penentu dan hubungan dasar cascade NF; Penerapan cascade NF pada kasus nyata; Salah tafsir yang lazim mengenai cascade NF; Sejarah singkat pemahaman tentang cascade NF. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan keterkaitan cascade NF dengan bahasan lain di buku ini sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar cascade NF</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan cascade NF secara tepat dalam rangkaian keterkaitan cascade NF dengan bahasan lain di buku ini. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai cascade NF — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam keterkaitan cascade NF dengan bahasan lain di buku ini</li>
    <li>Pokok hubungan dasar cascade NF pada subbab ini</li>
    <li>Kerangka: indeks modulasi mengatur bandwidth FM; kerangka kerja terkait: baud menghitung simbol; bit rate menghitung bit</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti cascade NF sebagaimana dirumuskan pakem kelompok Sistem Komunikasi Analog dan Digital: ASK, FSK, PSK, QAM adalah modulasi digital dasar. Pembaca dikenalkan pada kosakata pokoknya — cascade NF — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di keterkaitan cascade NF dengan bahasan lain di buku ini, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur cascade NF diringkas oleh pakem kelompok berikut: kapasitas Shannon C = B log2(1 + SNR). Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi cascade NF pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus cascade NF dari awal sampai akhir: rumusan soal, penerapan pakem PSK lebih kebal derau daripada ASK pada cascade NF, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data cascade NF yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang cascade NF dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam keterkaitan cascade NF dengan bahasan lain di buku ini. Ruang subbab berikutnya ("Penerapan cascade NF pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, cascade NF meletakkan bekal bagi seluruh rangkaian keterkaitan cascade NF dengan bahasan lain di buku ini. Ke depan, hasilnya diteruskan ke "Penerapan cascade NF pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Telekomunikasi, Jaringan, dan Pengolahan Sinyal ditopang oleh pakem BER memburuk saat derau mendekati sinyal; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil cascade NF sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada cascade NF rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam keterkaitan cascade NF dengan bahasan lain di buku ini. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem kapasitas Shannon C = B log2(1 + SNR), dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>B. Penerapan cascade NF pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan cascade NF secara tepat dalam rangkaian keterkaitan cascade NF dengan bahasan lain di buku ini. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok cascade NF tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan cascade NF pada kasus nyata dalam keterkaitan cascade NF dengan bahasan lain di buku ini</li>
    <li>Kerangka: ASK, FSK, PSK, QAM adalah modulasi digital dasar; dimensi hitung terkait: PSK lebih kebal derau daripada ASK</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: cascade NF dipahami mengikuti pakem kelompok Sistem Komunikasi Analog dan Digital — ASK, FSK, PSK, QAM adalah modulasi digital dasar. Unsur istilah yang menyusunnya (cascade NF) diurai lebih dulu, sebab kekeliruan pada keterkaitan cascade NF dengan bahasan lain di buku ini umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada cascade NF bertumpu pada pakem kelompok ini: baud menghitung simbol; bit rate menghitung bit. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal cascade NF dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi keterkaitan cascade NF dengan bahasan lain di buku ini diambil kasus yang memuat cascade NF, lalu cascade NF dikerjakan mengikuti pakem BER memburuk saat derau mendekati sinyal sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data cascade NF dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga cascade NF harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam keterkaitan cascade NF dengan bahasan lain di buku ini. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar cascade NF") dan subbab berikutnya ("Salah tafsir yang lazim mengenai cascade NF") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar cascade NF" sebagai bekal masuk; tanpa bekal itu, cascade NF kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai cascade NF", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Telekomunikasi, Jaringan, dan Pengolahan Sinyal, subbab ini menempati simpul yang menghubungkan keterkaitan cascade NF dengan bahasan lain di buku ini dengan pakem PSK lebih kebal derau daripada ASK; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada cascade NF, kekeliruan khas pembaca adalah tertukar antara cascade NF dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>C. Salah tafsir yang lazim mengenai cascade NF</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan cascade NF secara tepat dalam rangkaian keterkaitan cascade NF dengan bahasan lain di buku ini. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil cascade NF dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai cascade NF dalam keterkaitan cascade NF dengan bahasan lain di buku ini</li>
    <li>Kerangka: indeks modulasi mengatur bandwidth FM; kerangka kerja terkait: ASK, FSK, PSK, QAM adalah modulasi digital dasar</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti cascade NF sebagaimana dirumuskan pakem kelompok Sistem Komunikasi Analog dan Digital: ASK, FSK, PSK, QAM adalah modulasi digital dasar. Pembaca dikenalkan pada kosakata pokoknya — cascade NF — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di keterkaitan cascade NF dengan bahasan lain di buku ini, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur cascade NF diringkas oleh pakem kelompok berikut: indeks modulasi mengatur bandwidth FM. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi cascade NF pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus cascade NF dari awal sampai akhir: rumusan soal, penerapan pakem BER memburuk saat derau mendekati sinyal pada cascade NF, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data cascade NF yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang cascade NF dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam keterkaitan cascade NF dengan bahasan lain di buku ini. Ruang subbab sebelumnya ("Penerapan cascade NF pada kasus nyata") dan subbab berikutnya ("Sejarah singkat pemahaman tentang cascade NF") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan cascade NF pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, cascade NF kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang cascade NF", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Telekomunikasi, Jaringan, dan Pengolahan Sinyal ditopang oleh pakem kapasitas Shannon C = B log2(1 + SNR); dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil cascade NF sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada cascade NF rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam keterkaitan cascade NF dengan bahasan lain di buku ini. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem indeks modulasi mengatur bandwidth FM, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>D. Sejarah singkat pemahaman tentang cascade NF</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan cascade NF secara tepat dalam rangkaian keterkaitan cascade NF dengan bahasan lain di buku ini. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil cascade NF dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang cascade NF dalam keterkaitan cascade NF dengan bahasan lain di buku ini</li>
    <li>Kerangka: kapasitas Shannon C = B log2(1 + SNR); kerangka kerja terkait: ASK, FSK, PSK, QAM adalah modulasi digital dasar</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: cascade NF dipahami mengikuti pakem kelompok Sistem Komunikasi Analog dan Digital — BER memburuk saat derau mendekati sinyal. Unsur istilah yang menyusunnya (cascade NF) diurai lebih dulu, sebab kekeliruan pada keterkaitan cascade NF dengan bahasan lain di buku ini umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada cascade NF bertumpu pada pakem kelompok ini: indeks modulasi mengatur bandwidth FM. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal cascade NF dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi keterkaitan cascade NF dengan bahasan lain di buku ini diambil kasus yang memuat cascade NF, lalu cascade NF dikerjakan mengikuti pakem PSK lebih kebal derau daripada ASK sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data cascade NF dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga cascade NF harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini keterkaitan cascade NF dengan bahasan lain di buku ini dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai cascade NF") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan cascade NF") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai cascade NF" sebagai bekal masuk; tanpa bekal itu, cascade NF kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan cascade NF", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Telekomunikasi, Jaringan, dan Pengolahan Sinyal, subbab ini menempati simpul yang menghubungkan keterkaitan cascade NF dengan bahasan lain di buku ini dengan pakem baud menghitung simbol; bit rate menghitung bit; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>E. Teknik pengukuran yang terkait dengan cascade NF</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan cascade NF secara tepat dalam rangkaian keterkaitan cascade NF dengan bahasan lain di buku ini. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok cascade NF tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan cascade NF dalam keterkaitan cascade NF dengan bahasan lain di buku ini</li>
    <li>Kerangka: ASK, FSK, PSK, QAM adalah modulasi digital dasar; kerangka kerja terkait: indeks modulasi mengatur bandwidth FM</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti cascade NF sebagaimana dirumuskan pakem kelompok Sistem Komunikasi Analog dan Digital: kapasitas Shannon C = B log2(1 + SNR). Pembaca dikenalkan pada kosakata pokoknya — cascade NF — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di keterkaitan cascade NF dengan bahasan lain di buku ini, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur cascade NF diringkas oleh pakem kelompok berikut: PSK lebih kebal derau daripada ASK. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi cascade NF pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus cascade NF dari awal sampai akhir: rumusan soal, penerapan pakem BER memburuk saat derau mendekati sinyal pada cascade NF, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data cascade NF yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang cascade NF dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini keterkaitan cascade NF dengan bahasan lain di buku ini dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang cascade NF") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang cascade NF" sebagai bekal masuk; tanpa bekal itu, cascade NF kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal keterkaitan cascade NF dengan bahasan lain di buku ini untuk dipakai pada bab berikutnya, "Perbandingan pendekatan dalam memahami noise figure (NF)". Kedudukan subbab ini pada cabang Telekomunikasi, Jaringan, dan Pengolahan Sinyal ditopang oleh pakem ASK, FSK, PSK, QAM adalah modulasi digital dasar; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil cascade NF sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada cascade NF rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam keterkaitan cascade NF dengan bahasan lain di buku ini. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem PSK lebih kebal derau daripada ASK, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

</details>

<details>
<summary><h2>Bab 16: Perbandingan pendekatan dalam memahami noise figure (NF)</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Link Budget dan Noise Figure: Desain Sistem" (Bidang Kelistrikan, cabang Telekomunikasi, Jaringan, dan Pengolahan Sinyal, kelompok Sistem Komunikasi Analog dan Digital). Isi bab bergerak melalui pengertian noise figure (NF) dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar noise figure (NF); Batas keabsahan dan kegagalan model noise figure (NF); Salah tafsir yang lazim mengenai noise figure (NF). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan perbandingan pendekatan dalam memahami noise figure (NF) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian noise figure (NF) dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan noise figure (NF) secara tepat dalam rangkaian perbandingan pendekatan dalam memahami noise figure (NF). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai noise figure (NF) — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian noise figure (NF) dalam perbandingan pendekatan dalam memahami noise figure (NF)</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: indeks modulasi mengatur bandwidth FM; kerangka kerja terkait: PSK lebih kebal derau daripada ASK</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti noise figure (NF) sebagaimana dirumuskan pakem kelompok Sistem Komunikasi Analog dan Digital: indeks modulasi mengatur bandwidth FM. Unsur istilah yang menyusunnya (noise figure (NF)) diurai lebih dulu, sebab kekeliruan pada perbandingan pendekatan dalam memahami noise figure (NF) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur noise figure (NF) diringkas oleh pakem kelompok berikut: PSK lebih kebal derau daripada ASK. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi noise figure (NF) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus noise figure (NF) dari awal sampai akhir: rumusan soal, penerapan pakem ASK, FSK, PSK, QAM adalah modulasi digital dasar pada noise figure (NF), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data noise figure (NF) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang noise figure (NF) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam perbandingan pendekatan dalam memahami noise figure (NF). Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar noise figure (NF)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, noise figure (NF) meletakkan bekal bagi seluruh rangkaian perbandingan pendekatan dalam memahami noise figure (NF). Ke depan, hasilnya diteruskan ke "Besaran penentu dan hubungan dasar noise figure (NF)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Telekomunikasi, Jaringan, dan Pengolahan Sinyal ditopang oleh pakem BER memburuk saat derau mendekati sinyal; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil noise figure (NF) sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar noise figure (NF)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan noise figure (NF) secara tepat dalam rangkaian perbandingan pendekatan dalam memahami noise figure (NF). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil noise figure (NF) dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam perbandingan pendekatan dalam memahami noise figure (NF)</li>
    <li>Pokok hubungan dasar noise figure (NF) pada subbab ini</li>
    <li>Kerangka: PSK lebih kebal derau daripada ASK; dimensi hitung terkait: baud menghitung simbol; bit rate menghitung bit</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti noise figure (NF) sebagaimana dirumuskan pakem kelompok Sistem Komunikasi Analog dan Digital: BER memburuk saat derau mendekati sinyal. Istilah penyusunnya — noise figure (NF) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam perbandingan pendekatan dalam memahami noise figure (NF). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur noise figure (NF) diringkas oleh pakem kelompok berikut: baud menghitung simbol; bit rate menghitung bit. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi noise figure (NF) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus noise figure (NF) dari awal sampai akhir: rumusan soal, penerapan pakem ASK, FSK, PSK, QAM adalah modulasi digital dasar pada noise figure (NF), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data noise figure (NF) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang noise figure (NF) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini perbandingan pendekatan dalam memahami noise figure (NF) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pengertian noise figure (NF) dan kedudukannya dalam bab ini") dan subbab berikutnya ("Batas keabsahan dan kegagalan model noise figure (NF)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian noise figure (NF) dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, noise figure (NF) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model noise figure (NF)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Telekomunikasi, Jaringan, dan Pengolahan Sinyal ditopang oleh pakem kapasitas Shannon C = B log2(1 + SNR); dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil noise figure (NF) sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada noise figure (NF) rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam perbandingan pendekatan dalam memahami noise figure (NF). Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem baud menghitung simbol; bit rate menghitung bit, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>C. Batas keabsahan dan kegagalan model noise figure (NF)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan noise figure (NF) secara tepat dalam rangkaian perbandingan pendekatan dalam memahami noise figure (NF). Pada akhir subbab, pembaca sanggup membedakan noise figure (NF) dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam perbandingan pendekatan dalam memahami noise figure (NF).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam perbandingan pendekatan dalam memahami noise figure (NF)</li>
    <li>Pokok kegagalan model noise figure (NF) pada subbab ini</li>
    <li>Kerangka: PSK lebih kebal derau daripada ASK; kerangka kerja terkait: BER memburuk saat derau mendekati sinyal</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah noise figure (NF), dibaca persis dalam pakem kelompok Sistem Komunikasi Analog dan Digital: BER memburuk saat derau mendekati sinyal. Istilah penyusunnya — noise figure (NF) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam perbandingan pendekatan dalam memahami noise figure (NF). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: PSK lebih kebal derau daripada ASK. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks noise figure (NF).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada noise figure (NF), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang perbandingan pendekatan dalam memahami noise figure (NF) yang memuat noise figure (NF): diketahui dan ditanyakan ditulis lebih dulu, pakem indeks modulasi mengatur bandwidth FM diterapkan pada noise figure (NF) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada noise figure (NF) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada noise figure (NF), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam perbandingan pendekatan dalam memahami noise figure (NF). Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar noise figure (NF)") dan subbab berikutnya ("Salah tafsir yang lazim mengenai noise figure (NF)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar noise figure (NF)" sebagai bekal masuk; tanpa bekal itu, noise figure (NF) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai noise figure (NF)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Telekomunikasi, Jaringan, dan Pengolahan Sinyal, pokok ini bertumpu pada pakem ASK, FSK, PSK, QAM adalah modulasi digital dasar dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>D. Salah tafsir yang lazim mengenai noise figure (NF)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan noise figure (NF) secara tepat dalam rangkaian perbandingan pendekatan dalam memahami noise figure (NF). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil noise figure (NF) dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai noise figure (NF) dalam perbandingan pendekatan dalam memahami noise figure (NF)</li>
    <li>Kerangka: baud menghitung simbol; bit rate menghitung bit; kerangka kerja terkait: indeks modulasi mengatur bandwidth FM</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: noise figure (NF) dipahami mengikuti pakem kelompok Sistem Komunikasi Analog dan Digital — kapasitas Shannon C = B log2(1 + SNR). Istilah penyusunnya — noise figure (NF) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam perbandingan pendekatan dalam memahami noise figure (NF). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada noise figure (NF) bertumpu pada pakem kelompok ini: BER memburuk saat derau mendekati sinyal. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal noise figure (NF) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi perbandingan pendekatan dalam memahami noise figure (NF) diambil kasus yang memuat noise figure (NF), lalu noise figure (NF) dikerjakan mengikuti pakem ASK, FSK, PSK, QAM adalah modulasi digital dasar sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data noise figure (NF) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga noise figure (NF) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini perbandingan pendekatan dalam memahami noise figure (NF) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model noise figure (NF)") dan subbab berikutnya ("Pertanyaan terbuka terkait noise figure (NF)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model noise figure (NF)" sebagai bekal masuk; tanpa bekal itu, noise figure (NF) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait noise figure (NF)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Telekomunikasi, Jaringan, dan Pengolahan Sinyal, subbab ini menempati simpul yang menghubungkan perbandingan pendekatan dalam memahami noise figure (NF) dengan pakem PSK lebih kebal derau daripada ASK; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada noise figure (NF), kekeliruan khas pembaca adalah tertukar antara noise figure (NF) dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>E. Pertanyaan terbuka terkait noise figure (NF)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan noise figure (NF) secara tepat dalam rangkaian perbandingan pendekatan dalam memahami noise figure (NF). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil noise figure (NF) dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait noise figure (NF) dalam perbandingan pendekatan dalam memahami noise figure (NF)</li>
    <li>Kerangka: ASK, FSK, PSK, QAM adalah modulasi digital dasar; kerangka kerja terkait: baud menghitung simbol; bit rate menghitung bit</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah noise figure (NF), dibaca persis dalam pakem kelompok Sistem Komunikasi Analog dan Digital: BER memburuk saat derau mendekati sinyal. Pembaca dikenalkan pada kosakata pokoknya — noise figure (NF) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di perbandingan pendekatan dalam memahami noise figure (NF), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: PSK lebih kebal derau daripada ASK. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks noise figure (NF).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada noise figure (NF), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang perbandingan pendekatan dalam memahami noise figure (NF) yang memuat noise figure (NF): diketahui dan ditanyakan ditulis lebih dulu, pakem kapasitas Shannon C = B log2(1 + SNR) diterapkan pada noise figure (NF) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada noise figure (NF) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada noise figure (NF), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam perbandingan pendekatan dalam memahami noise figure (NF). Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai noise figure (NF)") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan noise figure (NF)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai noise figure (NF)" sebagai bekal masuk; tanpa bekal itu, noise figure (NF) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan noise figure (NF)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Telekomunikasi, Jaringan, dan Pengolahan Sinyal, pokok ini bertumpu pada pakem baud menghitung simbol; bit rate menghitung bit dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>F. Teknik pengukuran yang terkait dengan noise figure (NF)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan noise figure (NF) secara tepat dalam rangkaian perbandingan pendekatan dalam memahami noise figure (NF). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil noise figure (NF) dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan noise figure (NF) dalam perbandingan pendekatan dalam memahami noise figure (NF)</li>
    <li>Kerangka: BER memburuk saat derau mendekati sinyal; kerangka kerja terkait: PSK lebih kebal derau daripada ASK</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti noise figure (NF) sebagaimana dirumuskan pakem kelompok Sistem Komunikasi Analog dan Digital: indeks modulasi mengatur bandwidth FM. Istilah penyusunnya — noise figure (NF) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam perbandingan pendekatan dalam memahami noise figure (NF). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur noise figure (NF) diringkas oleh pakem kelompok berikut: kapasitas Shannon C = B log2(1 + SNR). Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi noise figure (NF) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus noise figure (NF) dari awal sampai akhir: rumusan soal, penerapan pakem ASK, FSK, PSK, QAM adalah modulasi digital dasar pada noise figure (NF), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data noise figure (NF) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang noise figure (NF) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini perbandingan pendekatan dalam memahami noise figure (NF) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait noise figure (NF)") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam noise figure (NF)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait noise figure (NF)" sebagai bekal masuk; tanpa bekal itu, noise figure (NF) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam noise figure (NF)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Telekomunikasi, Jaringan, dan Pengolahan Sinyal ditopang oleh pakem BER memburuk saat derau mendekati sinyal; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil noise figure (NF) sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada noise figure (NF) rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam perbandingan pendekatan dalam memahami noise figure (NF). Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem kapasitas Shannon C = B log2(1 + SNR), dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>G. Perbandingan dengan pendekatan lain dalam noise figure (NF)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan noise figure (NF) secara tepat dalam rangkaian perbandingan pendekatan dalam memahami noise figure (NF). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil noise figure (NF) dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam noise figure (NF) dalam perbandingan pendekatan dalam memahami noise figure (NF)</li>
    <li>Kerangka: PSK lebih kebal derau daripada ASK; kerangka kerja terkait: ASK, FSK, PSK, QAM adalah modulasi digital dasar</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: noise figure (NF) dipahami mengikuti pakem kelompok Sistem Komunikasi Analog dan Digital — PSK lebih kebal derau daripada ASK. Istilah penyusunnya — noise figure (NF) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam perbandingan pendekatan dalam memahami noise figure (NF). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada noise figure (NF) bertumpu pada pakem kelompok ini: indeks modulasi mengatur bandwidth FM. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal noise figure (NF) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi perbandingan pendekatan dalam memahami noise figure (NF) diambil kasus yang memuat noise figure (NF), lalu noise figure (NF) dikerjakan mengikuti pakem kapasitas Shannon C = B log2(1 + SNR) sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data noise figure (NF) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga noise figure (NF) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini perbandingan pendekatan dalam memahami noise figure (NF) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan noise figure (NF)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan noise figure (NF)" sebagai bekal masuk; tanpa bekal itu, noise figure (NF) kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal perbandingan pendekatan dalam memahami noise figure (NF) untuk dipakai pada bab berikutnya, "Sejarah perkembangan pemahaman tentang noise figure (NF)". Dalam susunan cabang Telekomunikasi, Jaringan, dan Pengolahan Sinyal, subbab ini menempati simpul yang menghubungkan perbandingan pendekatan dalam memahami noise figure (NF) dengan pakem BER memburuk saat derau mendekati sinyal; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 17: Sejarah perkembangan pemahaman tentang noise figure (NF)</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Link Budget dan Noise Figure: Desain Sistem" (Bidang Kelistrikan, cabang Telekomunikasi, Jaringan, dan Pengolahan Sinyal, kelompok Sistem Komunikasi Analog dan Digital). Isi bab bergerak melalui besaran penentu dan hubungan dasar noise figure (NF); Bukti, data, dan contoh pendukung noise figure (NF); Batas keabsahan dan kegagalan model noise figure (NF); Pertanyaan terbuka terkait noise figure (NF). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan sejarah perkembangan pemahaman tentang noise figure (NF) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar noise figure (NF)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan noise figure (NF) secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang noise figure (NF). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai noise figure (NF) — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam sejarah perkembangan pemahaman tentang noise figure (NF)</li>
    <li>Pokok hubungan dasar noise figure (NF) pada subbab ini</li>
    <li>Kerangka: BER memburuk saat derau mendekati sinyal; dimensi hitung terkait: indeks modulasi mengatur bandwidth FM</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti noise figure (NF) sebagaimana dirumuskan pakem kelompok Sistem Komunikasi Analog dan Digital: ASK, FSK, PSK, QAM adalah modulasi digital dasar. Istilah penyusunnya — noise figure (NF) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam sejarah perkembangan pemahaman tentang noise figure (NF). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur noise figure (NF) diringkas oleh pakem kelompok berikut: indeks modulasi mengatur bandwidth FM. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi noise figure (NF) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus noise figure (NF) dari awal sampai akhir: rumusan soal, penerapan pakem PSK lebih kebal derau daripada ASK pada noise figure (NF), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data noise figure (NF) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang noise figure (NF) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam sejarah perkembangan pemahaman tentang noise figure (NF). Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung noise figure (NF)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, noise figure (NF) meletakkan bekal bagi seluruh rangkaian sejarah perkembangan pemahaman tentang noise figure (NF). Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung noise figure (NF)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Telekomunikasi, Jaringan, dan Pengolahan Sinyal ditopang oleh pakem BER memburuk saat derau mendekati sinyal; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil noise figure (NF) sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada noise figure (NF) rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam sejarah perkembangan pemahaman tentang noise figure (NF). Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem indeks modulasi mengatur bandwidth FM, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung noise figure (NF)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan noise figure (NF) secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang noise figure (NF). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai noise figure (NF) — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam sejarah perkembangan pemahaman tentang noise figure (NF)</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung noise figure (NF) pada subbab ini</li>
    <li>Kerangka: PSK lebih kebal derau daripada ASK; dimensi hitung terkait: BER memburuk saat derau mendekati sinyal</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: noise figure (NF) dipahami mengikuti pakem kelompok Sistem Komunikasi Analog dan Digital — indeks modulasi mengatur bandwidth FM. Unsur istilah yang menyusunnya (noise figure (NF)) diurai lebih dulu, sebab kekeliruan pada sejarah perkembangan pemahaman tentang noise figure (NF) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada noise figure (NF) bertumpu pada pakem kelompok ini: baud menghitung simbol; bit rate menghitung bit. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal noise figure (NF) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi sejarah perkembangan pemahaman tentang noise figure (NF) diambil kasus yang memuat noise figure (NF), lalu noise figure (NF) dikerjakan mengikuti pakem PSK lebih kebal derau daripada ASK sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data noise figure (NF) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga noise figure (NF) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam sejarah perkembangan pemahaman tentang noise figure (NF). Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar noise figure (NF)") dan subbab berikutnya ("Batas keabsahan dan kegagalan model noise figure (NF)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar noise figure (NF)" sebagai bekal masuk; tanpa bekal itu, noise figure (NF) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model noise figure (NF)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Telekomunikasi, Jaringan, dan Pengolahan Sinyal, subbab ini menempati simpul yang menghubungkan sejarah perkembangan pemahaman tentang noise figure (NF) dengan pakem ASK, FSK, PSK, QAM adalah modulasi digital dasar; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>C. Batas keabsahan dan kegagalan model noise figure (NF)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan noise figure (NF) secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang noise figure (NF). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok noise figure (NF) tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam sejarah perkembangan pemahaman tentang noise figure (NF)</li>
    <li>Pokok kegagalan model noise figure (NF) pada subbab ini</li>
    <li>Kerangka: PSK lebih kebal derau daripada ASK; kerangka kerja terkait: baud menghitung simbol; bit rate menghitung bit</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah noise figure (NF), dibaca persis dalam pakem kelompok Sistem Komunikasi Analog dan Digital: kapasitas Shannon C = B log2(1 + SNR). Istilah penyusunnya — noise figure (NF) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam sejarah perkembangan pemahaman tentang noise figure (NF). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: indeks modulasi mengatur bandwidth FM. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks noise figure (NF).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada noise figure (NF), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang sejarah perkembangan pemahaman tentang noise figure (NF) yang memuat noise figure (NF): diketahui dan ditanyakan ditulis lebih dulu, pakem ASK, FSK, PSK, QAM adalah modulasi digital dasar diterapkan pada noise figure (NF) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada noise figure (NF) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada noise figure (NF), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam sejarah perkembangan pemahaman tentang noise figure (NF). Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung noise figure (NF)") dan subbab berikutnya ("Pertanyaan terbuka terkait noise figure (NF)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung noise figure (NF)" sebagai bekal masuk; tanpa bekal itu, noise figure (NF) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait noise figure (NF)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Telekomunikasi, Jaringan, dan Pengolahan Sinyal, pokok ini bertumpu pada pakem BER memburuk saat derau mendekati sinyal dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>D. Pertanyaan terbuka terkait noise figure (NF)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan noise figure (NF) secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang noise figure (NF). Pada akhir subbab, pembaca sanggup membedakan noise figure (NF) dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam sejarah perkembangan pemahaman tentang noise figure (NF).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait noise figure (NF) dalam sejarah perkembangan pemahaman tentang noise figure (NF)</li>
    <li>Kerangka: indeks modulasi mengatur bandwidth FM; dimensi hitung terkait: BER memburuk saat derau mendekati sinyal</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah noise figure (NF), dibaca persis dalam pakem kelompok Sistem Komunikasi Analog dan Digital: PSK lebih kebal derau daripada ASK. Unsur istilah yang menyusunnya (noise figure (NF)) diurai lebih dulu, sebab kekeliruan pada sejarah perkembangan pemahaman tentang noise figure (NF) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: baud menghitung simbol; bit rate menghitung bit. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks noise figure (NF).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada noise figure (NF), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang sejarah perkembangan pemahaman tentang noise figure (NF) yang memuat noise figure (NF): diketahui dan ditanyakan ditulis lebih dulu, pakem kapasitas Shannon C = B log2(1 + SNR) diterapkan pada noise figure (NF) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada noise figure (NF) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada noise figure (NF), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam sejarah perkembangan pemahaman tentang noise figure (NF). Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model noise figure (NF)") dan subbab berikutnya ("Sejarah singkat pemahaman tentang noise figure (NF)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model noise figure (NF)" sebagai bekal masuk; tanpa bekal itu, noise figure (NF) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang noise figure (NF)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Telekomunikasi, Jaringan, dan Pengolahan Sinyal, pokok ini bertumpu pada pakem ASK, FSK, PSK, QAM adalah modulasi digital dasar dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>E. Sejarah singkat pemahaman tentang noise figure (NF)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan noise figure (NF) secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang noise figure (NF). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai noise figure (NF) — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang noise figure (NF) dalam sejarah perkembangan pemahaman tentang noise figure (NF)</li>
    <li>Kerangka: BER memburuk saat derau mendekati sinyal; dimensi hitung terkait: PSK lebih kebal derau daripada ASK</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: noise figure (NF) dipahami mengikuti pakem kelompok Sistem Komunikasi Analog dan Digital — ASK, FSK, PSK, QAM adalah modulasi digital dasar. Pembaca dikenalkan pada kosakata pokoknya — noise figure (NF) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di sejarah perkembangan pemahaman tentang noise figure (NF), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada noise figure (NF) bertumpu pada pakem kelompok ini: kapasitas Shannon C = B log2(1 + SNR). Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal noise figure (NF) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi sejarah perkembangan pemahaman tentang noise figure (NF) diambil kasus yang memuat noise figure (NF), lalu noise figure (NF) dikerjakan mengikuti pakem baud menghitung simbol; bit rate menghitung bit sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data noise figure (NF) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga noise figure (NF) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini sejarah perkembangan pemahaman tentang noise figure (NF) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait noise figure (NF)") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan noise figure (NF)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait noise figure (NF)" sebagai bekal masuk; tanpa bekal itu, noise figure (NF) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan noise figure (NF)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Telekomunikasi, Jaringan, dan Pengolahan Sinyal, subbab ini menempati simpul yang menghubungkan sejarah perkembangan pemahaman tentang noise figure (NF) dengan pakem indeks modulasi mengatur bandwidth FM; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>F. Teknik pengukuran yang terkait dengan noise figure (NF)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan noise figure (NF) secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang noise figure (NF). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil noise figure (NF) dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan noise figure (NF) dalam sejarah perkembangan pemahaman tentang noise figure (NF)</li>
    <li>Kerangka: PSK lebih kebal derau daripada ASK; dimensi hitung terkait: indeks modulasi mengatur bandwidth FM</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah noise figure (NF), dibaca persis dalam pakem kelompok Sistem Komunikasi Analog dan Digital: indeks modulasi mengatur bandwidth FM. Unsur istilah yang menyusunnya (noise figure (NF)) diurai lebih dulu, sebab kekeliruan pada sejarah perkembangan pemahaman tentang noise figure (NF) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: kapasitas Shannon C = B log2(1 + SNR). Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks noise figure (NF).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada noise figure (NF), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang sejarah perkembangan pemahaman tentang noise figure (NF) yang memuat noise figure (NF): diketahui dan ditanyakan ditulis lebih dulu, pakem ASK, FSK, PSK, QAM adalah modulasi digital dasar diterapkan pada noise figure (NF) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada noise figure (NF) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada noise figure (NF), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam sejarah perkembangan pemahaman tentang noise figure (NF). Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang noise figure (NF)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang noise figure (NF)" sebagai bekal masuk; tanpa bekal itu, noise figure (NF) kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal sejarah perkembangan pemahaman tentang noise figure (NF) untuk dipakai pada bab berikutnya, "Salah tafsir yang lazim tentang friis formula". Pada peta cabang Telekomunikasi, Jaringan, dan Pengolahan Sinyal, pokok ini bertumpu pada pakem PSK lebih kebal derau daripada ASK dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada noise figure (NF) ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (kapasitas Shannon C = B log2(1 + SNR)); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

</details>

<details>
<summary><h2>Bab 18: Salah tafsir yang lazim tentang friis formula</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Link Budget dan Noise Figure: Desain Sistem" (Bidang Kelistrikan, cabang Telekomunikasi, Jaringan, dan Pengolahan Sinyal, kelompok Sistem Komunikasi Analog dan Digital). Isi bab bergerak melalui pengertian friis formula dan kedudukannya dalam bab ini; Bukti, data, dan contoh pendukung friis formula; Penerapan friis formula pada kasus nyata; Batas keabsahan dan kegagalan model friis formula. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan salah tafsir yang lazim tentang friis formula sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian friis formula dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan friis formula secara tepat dalam rangkaian salah tafsir yang lazim tentang friis formula. Pada akhir subbab, pembaca sanggup membedakan friis formula dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam salah tafsir yang lazim tentang friis formula.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian friis formula dalam salah tafsir yang lazim tentang friis formula</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: PSK lebih kebal derau daripada ASK; kerangka kerja terkait: BER memburuk saat derau mendekati sinyal</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: friis formula dipahami mengikuti pakem kelompok Sistem Komunikasi Analog dan Digital — indeks modulasi mengatur bandwidth FM. Unsur istilah yang menyusunnya (friis formula) diurai lebih dulu, sebab kekeliruan pada salah tafsir yang lazim tentang friis formula umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada friis formula bertumpu pada pakem kelompok ini: kapasitas Shannon C = B log2(1 + SNR). Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal friis formula dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi salah tafsir yang lazim tentang friis formula diambil kasus yang memuat friis formula, lalu friis formula dikerjakan mengikuti pakem PSK lebih kebal derau daripada ASK sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data friis formula dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga friis formula harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini salah tafsir yang lazim tentang friis formula dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung friis formula") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, friis formula meletakkan bekal bagi seluruh rangkaian salah tafsir yang lazim tentang friis formula. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung friis formula", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Telekomunikasi, Jaringan, dan Pengolahan Sinyal, subbab ini menempati simpul yang menghubungkan salah tafsir yang lazim tentang friis formula dengan pakem baud menghitung simbol; bit rate menghitung bit; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung friis formula</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan friis formula secara tepat dalam rangkaian salah tafsir yang lazim tentang friis formula. Pada akhir subbab, pembaca sanggup membedakan friis formula dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam salah tafsir yang lazim tentang friis formula.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam salah tafsir yang lazim tentang friis formula</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung friis formula pada subbab ini</li>
    <li>Kerangka: kapasitas Shannon C = B log2(1 + SNR); kerangka kerja terkait: PSK lebih kebal derau daripada ASK</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: friis formula dipahami mengikuti pakem kelompok Sistem Komunikasi Analog dan Digital — PSK lebih kebal derau daripada ASK. Istilah penyusunnya — friis formula — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam salah tafsir yang lazim tentang friis formula. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada friis formula bertumpu pada pakem kelompok ini: BER memburuk saat derau mendekati sinyal. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal friis formula dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi salah tafsir yang lazim tentang friis formula diambil kasus yang memuat friis formula, lalu friis formula dikerjakan mengikuti pakem ASK, FSK, PSK, QAM adalah modulasi digital dasar sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data friis formula dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga friis formula harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam salah tafsir yang lazim tentang friis formula. Ruang subbab sebelumnya ("Pengertian friis formula dan kedudukannya dalam bab ini") dan subbab berikutnya ("Penerapan friis formula pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian friis formula dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, friis formula kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan friis formula pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Telekomunikasi, Jaringan, dan Pengolahan Sinyal, subbab ini menempati simpul yang menghubungkan salah tafsir yang lazim tentang friis formula dengan pakem indeks modulasi mengatur bandwidth FM; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>C. Penerapan friis formula pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan friis formula secara tepat dalam rangkaian salah tafsir yang lazim tentang friis formula. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil friis formula dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan friis formula pada kasus nyata dalam salah tafsir yang lazim tentang friis formula</li>
    <li>Kerangka: PSK lebih kebal derau daripada ASK; kerangka kerja terkait: BER memburuk saat derau mendekati sinyal</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti friis formula sebagaimana dirumuskan pakem kelompok Sistem Komunikasi Analog dan Digital: ASK, FSK, PSK, QAM adalah modulasi digital dasar. Pembaca dikenalkan pada kosakata pokoknya — friis formula — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di salah tafsir yang lazim tentang friis formula, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur friis formula diringkas oleh pakem kelompok berikut: baud menghitung simbol; bit rate menghitung bit. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi friis formula pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus friis formula dari awal sampai akhir: rumusan soal, penerapan pakem kapasitas Shannon C = B log2(1 + SNR) pada friis formula, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data friis formula yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang friis formula dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam salah tafsir yang lazim tentang friis formula. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung friis formula") dan subbab berikutnya ("Batas keabsahan dan kegagalan model friis formula") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung friis formula" sebagai bekal masuk; tanpa bekal itu, friis formula kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model friis formula", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Telekomunikasi, Jaringan, dan Pengolahan Sinyal ditopang oleh pakem PSK lebih kebal derau daripada ASK; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil friis formula sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada friis formula rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam salah tafsir yang lazim tentang friis formula. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem baud menghitung simbol; bit rate menghitung bit, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>D. Batas keabsahan dan kegagalan model friis formula</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan friis formula secara tepat dalam rangkaian salah tafsir yang lazim tentang friis formula. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok friis formula tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam salah tafsir yang lazim tentang friis formula</li>
    <li>Pokok kegagalan model friis formula pada subbab ini</li>
    <li>Kerangka: BER memburuk saat derau mendekati sinyal; kerangka kerja terkait: PSK lebih kebal derau daripada ASK</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah friis formula, dibaca persis dalam pakem kelompok Sistem Komunikasi Analog dan Digital: baud menghitung simbol; bit rate menghitung bit. Istilah penyusunnya — friis formula — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam salah tafsir yang lazim tentang friis formula. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: kapasitas Shannon C = B log2(1 + SNR). Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks friis formula.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada friis formula, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang salah tafsir yang lazim tentang friis formula yang memuat friis formula: diketahui dan ditanyakan ditulis lebih dulu, pakem BER memburuk saat derau mendekati sinyal diterapkan pada friis formula baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada friis formula diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada friis formula, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam salah tafsir yang lazim tentang friis formula. Ruang subbab sebelumnya ("Penerapan friis formula pada kasus nyata") dan subbab berikutnya ("Sejarah singkat pemahaman tentang friis formula") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan friis formula pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, friis formula kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang friis formula", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Telekomunikasi, Jaringan, dan Pengolahan Sinyal, pokok ini bertumpu pada pakem PSK lebih kebal derau daripada ASK dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>E. Sejarah singkat pemahaman tentang friis formula</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan friis formula secara tepat dalam rangkaian salah tafsir yang lazim tentang friis formula. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok friis formula tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang friis formula dalam salah tafsir yang lazim tentang friis formula</li>
    <li>Kerangka: ASK, FSK, PSK, QAM adalah modulasi digital dasar; kerangka kerja terkait: PSK lebih kebal derau daripada ASK</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: friis formula dipahami mengikuti pakem kelompok Sistem Komunikasi Analog dan Digital — kapasitas Shannon C = B log2(1 + SNR). Istilah penyusunnya — friis formula — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam salah tafsir yang lazim tentang friis formula. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada friis formula bertumpu pada pakem kelompok ini: baud menghitung simbol; bit rate menghitung bit. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal friis formula dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi salah tafsir yang lazim tentang friis formula diambil kasus yang memuat friis formula, lalu friis formula dikerjakan mengikuti pakem indeks modulasi mengatur bandwidth FM sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data friis formula dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga friis formula harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini salah tafsir yang lazim tentang friis formula dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model friis formula") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan friis formula") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model friis formula" sebagai bekal masuk; tanpa bekal itu, friis formula kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan friis formula", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Telekomunikasi, Jaringan, dan Pengolahan Sinyal, subbab ini menempati simpul yang menghubungkan salah tafsir yang lazim tentang friis formula dengan pakem PSK lebih kebal derau daripada ASK; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>F. Teknik pengukuran yang terkait dengan friis formula</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan friis formula secara tepat dalam rangkaian salah tafsir yang lazim tentang friis formula. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai friis formula — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan friis formula dalam salah tafsir yang lazim tentang friis formula</li>
    <li>Kerangka: PSK lebih kebal derau daripada ASK; dimensi hitung terkait: BER memburuk saat derau mendekati sinyal</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah friis formula, dibaca persis dalam pakem kelompok Sistem Komunikasi Analog dan Digital: BER memburuk saat derau mendekati sinyal. Unsur istilah yang menyusunnya (friis formula) diurai lebih dulu, sebab kekeliruan pada salah tafsir yang lazim tentang friis formula umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: indeks modulasi mengatur bandwidth FM. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks friis formula.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada friis formula, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang salah tafsir yang lazim tentang friis formula yang memuat friis formula: diketahui dan ditanyakan ditulis lebih dulu, pakem ASK, FSK, PSK, QAM adalah modulasi digital dasar diterapkan pada friis formula baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada friis formula diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada friis formula, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam salah tafsir yang lazim tentang friis formula. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang friis formula") dan subbab berikutnya ("Sintesis sementara mengenai friis formula") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang friis formula" sebagai bekal masuk; tanpa bekal itu, friis formula kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai friis formula", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Telekomunikasi, Jaringan, dan Pengolahan Sinyal, pokok ini bertumpu pada pakem baud menghitung simbol; bit rate menghitung bit dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada friis formula ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (indeks modulasi mengatur bandwidth FM); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>G. Sintesis sementara mengenai friis formula</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan friis formula secara tepat dalam rangkaian salah tafsir yang lazim tentang friis formula. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil friis formula dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai friis formula dalam salah tafsir yang lazim tentang friis formula</li>
    <li>Kerangka: BER memburuk saat derau mendekati sinyal; dimensi hitung terkait: baud menghitung simbol; bit rate menghitung bit</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: friis formula dipahami mengikuti pakem kelompok Sistem Komunikasi Analog dan Digital — indeks modulasi mengatur bandwidth FM. Unsur istilah yang menyusunnya (friis formula) diurai lebih dulu, sebab kekeliruan pada salah tafsir yang lazim tentang friis formula umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada friis formula bertumpu pada pakem kelompok ini: BER memburuk saat derau mendekati sinyal. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal friis formula dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi salah tafsir yang lazim tentang friis formula diambil kasus yang memuat friis formula, lalu friis formula dikerjakan mengikuti pakem kapasitas Shannon C = B log2(1 + SNR) sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data friis formula dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga friis formula harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini salah tafsir yang lazim tentang friis formula dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan friis formula") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan friis formula" sebagai bekal masuk; tanpa bekal itu, friis formula kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal salah tafsir yang lazim tentang friis formula untuk dipakai pada bab berikutnya, "Salah tafsir yang lazim tentang cascade NF". Dalam susunan cabang Telekomunikasi, Jaringan, dan Pengolahan Sinyal, subbab ini menempati simpul yang menghubungkan salah tafsir yang lazim tentang friis formula dengan pakem PSK lebih kebal derau daripada ASK; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 19: Salah tafsir yang lazim tentang cascade NF</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Link Budget dan Noise Figure: Desain Sistem" (Bidang Kelistrikan, cabang Telekomunikasi, Jaringan, dan Pengolahan Sinyal, kelompok Sistem Komunikasi Analog dan Digital). Isi bab bergerak melalui pengertian cascade NF dan kedudukannya dalam bab ini; Penerapan cascade NF pada kasus nyata; Batas keabsahan dan kegagalan model cascade NF; Salah tafsir yang lazim mengenai cascade NF. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan salah tafsir yang lazim tentang cascade NF sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian cascade NF dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan cascade NF secara tepat dalam rangkaian salah tafsir yang lazim tentang cascade NF. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai cascade NF — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian cascade NF dalam salah tafsir yang lazim tentang cascade NF</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: ASK, FSK, PSK, QAM adalah modulasi digital dasar; kerangka kerja terkait: BER memburuk saat derau mendekati sinyal</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti cascade NF sebagaimana dirumuskan pakem kelompok Sistem Komunikasi Analog dan Digital: PSK lebih kebal derau daripada ASK. Unsur istilah yang menyusunnya (cascade NF) diurai lebih dulu, sebab kekeliruan pada salah tafsir yang lazim tentang cascade NF umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur cascade NF diringkas oleh pakem kelompok berikut: indeks modulasi mengatur bandwidth FM. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi cascade NF pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus cascade NF dari awal sampai akhir: rumusan soal, penerapan pakem ASK, FSK, PSK, QAM adalah modulasi digital dasar pada cascade NF, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data cascade NF yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang cascade NF dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam salah tafsir yang lazim tentang cascade NF. Ruang subbab berikutnya ("Penerapan cascade NF pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, cascade NF meletakkan bekal bagi seluruh rangkaian salah tafsir yang lazim tentang cascade NF. Ke depan, hasilnya diteruskan ke "Penerapan cascade NF pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Telekomunikasi, Jaringan, dan Pengolahan Sinyal ditopang oleh pakem baud menghitung simbol; bit rate menghitung bit; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil cascade NF sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>B. Penerapan cascade NF pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan cascade NF secara tepat dalam rangkaian salah tafsir yang lazim tentang cascade NF. Pada akhir subbab, pembaca sanggup membedakan cascade NF dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam salah tafsir yang lazim tentang cascade NF.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan cascade NF pada kasus nyata dalam salah tafsir yang lazim tentang cascade NF</li>
    <li>Kerangka: BER memburuk saat derau mendekati sinyal; kerangka kerja terkait: indeks modulasi mengatur bandwidth FM</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti cascade NF sebagaimana dirumuskan pakem kelompok Sistem Komunikasi Analog dan Digital: BER memburuk saat derau mendekati sinyal. Unsur istilah yang menyusunnya (cascade NF) diurai lebih dulu, sebab kekeliruan pada salah tafsir yang lazim tentang cascade NF umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur cascade NF diringkas oleh pakem kelompok berikut: ASK, FSK, PSK, QAM adalah modulasi digital dasar. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi cascade NF pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus cascade NF dari awal sampai akhir: rumusan soal, penerapan pakem PSK lebih kebal derau daripada ASK pada cascade NF, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data cascade NF yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang cascade NF dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam salah tafsir yang lazim tentang cascade NF. Ruang subbab sebelumnya ("Pengertian cascade NF dan kedudukannya dalam bab ini") dan subbab berikutnya ("Batas keabsahan dan kegagalan model cascade NF") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian cascade NF dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, cascade NF kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model cascade NF", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Telekomunikasi, Jaringan, dan Pengolahan Sinyal ditopang oleh pakem indeks modulasi mengatur bandwidth FM; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil cascade NF sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada cascade NF rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam salah tafsir yang lazim tentang cascade NF. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem ASK, FSK, PSK, QAM adalah modulasi digital dasar, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>C. Batas keabsahan dan kegagalan model cascade NF</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan cascade NF secara tepat dalam rangkaian salah tafsir yang lazim tentang cascade NF. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai cascade NF — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam salah tafsir yang lazim tentang cascade NF</li>
    <li>Pokok kegagalan model cascade NF pada subbab ini</li>
    <li>Kerangka: PSK lebih kebal derau daripada ASK; kerangka kerja terkait: baud menghitung simbol; bit rate menghitung bit</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: cascade NF dipahami mengikuti pakem kelompok Sistem Komunikasi Analog dan Digital — baud menghitung simbol; bit rate menghitung bit. Istilah penyusunnya — cascade NF — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam salah tafsir yang lazim tentang cascade NF. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada cascade NF bertumpu pada pakem kelompok ini: BER memburuk saat derau mendekati sinyal. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal cascade NF dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi salah tafsir yang lazim tentang cascade NF diambil kasus yang memuat cascade NF, lalu cascade NF dikerjakan mengikuti pakem kapasitas Shannon C = B log2(1 + SNR) sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data cascade NF dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga cascade NF harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini salah tafsir yang lazim tentang cascade NF dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Penerapan cascade NF pada kasus nyata") dan subbab berikutnya ("Salah tafsir yang lazim mengenai cascade NF") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan cascade NF pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, cascade NF kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai cascade NF", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Telekomunikasi, Jaringan, dan Pengolahan Sinyal, subbab ini menempati simpul yang menghubungkan salah tafsir yang lazim tentang cascade NF dengan pakem ASK, FSK, PSK, QAM adalah modulasi digital dasar; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>D. Salah tafsir yang lazim mengenai cascade NF</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan cascade NF secara tepat dalam rangkaian salah tafsir yang lazim tentang cascade NF. Pada akhir subbab, pembaca sanggup membedakan cascade NF dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam salah tafsir yang lazim tentang cascade NF.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai cascade NF dalam salah tafsir yang lazim tentang cascade NF</li>
    <li>Kerangka: indeks modulasi mengatur bandwidth FM; dimensi hitung terkait: PSK lebih kebal derau daripada ASK</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: cascade NF dipahami mengikuti pakem kelompok Sistem Komunikasi Analog dan Digital — baud menghitung simbol; bit rate menghitung bit. Pembaca dikenalkan pada kosakata pokoknya — cascade NF — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di salah tafsir yang lazim tentang cascade NF, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada cascade NF bertumpu pada pakem kelompok ini: ASK, FSK, PSK, QAM adalah modulasi digital dasar. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal cascade NF dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi salah tafsir yang lazim tentang cascade NF diambil kasus yang memuat cascade NF, lalu cascade NF dikerjakan mengikuti pakem BER memburuk saat derau mendekati sinyal sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data cascade NF dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga cascade NF harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini salah tafsir yang lazim tentang cascade NF dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model cascade NF") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam cascade NF") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model cascade NF" sebagai bekal masuk; tanpa bekal itu, cascade NF kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam cascade NF", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Telekomunikasi, Jaringan, dan Pengolahan Sinyal, subbab ini menempati simpul yang menghubungkan salah tafsir yang lazim tentang cascade NF dengan pakem kapasitas Shannon C = B log2(1 + SNR); menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada cascade NF, kekeliruan khas pembaca adalah tertukar antara cascade NF dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>E. Perbandingan dengan pendekatan lain dalam cascade NF</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan cascade NF secara tepat dalam rangkaian salah tafsir yang lazim tentang cascade NF. Pada akhir subbab, pembaca sanggup membedakan cascade NF dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam salah tafsir yang lazim tentang cascade NF.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam cascade NF dalam salah tafsir yang lazim tentang cascade NF</li>
    <li>Kerangka: ASK, FSK, PSK, QAM adalah modulasi digital dasar; kerangka kerja terkait: BER memburuk saat derau mendekati sinyal</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah cascade NF, dibaca persis dalam pakem kelompok Sistem Komunikasi Analog dan Digital: indeks modulasi mengatur bandwidth FM. Unsur istilah yang menyusunnya (cascade NF) diurai lebih dulu, sebab kekeliruan pada salah tafsir yang lazim tentang cascade NF umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: PSK lebih kebal derau daripada ASK. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks cascade NF.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada cascade NF, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang salah tafsir yang lazim tentang cascade NF yang memuat cascade NF: diketahui dan ditanyakan ditulis lebih dulu, pakem baud menghitung simbol; bit rate menghitung bit diterapkan pada cascade NF baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada cascade NF diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada cascade NF, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini salah tafsir yang lazim tentang cascade NF dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai cascade NF") dan subbab berikutnya ("Sintesis sementara mengenai cascade NF") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai cascade NF" sebagai bekal masuk; tanpa bekal itu, cascade NF kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai cascade NF", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Telekomunikasi, Jaringan, dan Pengolahan Sinyal, pokok ini bertumpu pada pakem BER memburuk saat derau mendekati sinyal dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>F. Sintesis sementara mengenai cascade NF</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan cascade NF secara tepat dalam rangkaian salah tafsir yang lazim tentang cascade NF. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok cascade NF tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai cascade NF dalam salah tafsir yang lazim tentang cascade NF</li>
    <li>Kerangka: kapasitas Shannon C = B log2(1 + SNR); kerangka kerja terkait: ASK, FSK, PSK, QAM adalah modulasi digital dasar</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: cascade NF dipahami mengikuti pakem kelompok Sistem Komunikasi Analog dan Digital — PSK lebih kebal derau daripada ASK. Unsur istilah yang menyusunnya (cascade NF) diurai lebih dulu, sebab kekeliruan pada salah tafsir yang lazim tentang cascade NF umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada cascade NF bertumpu pada pakem kelompok ini: indeks modulasi mengatur bandwidth FM. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal cascade NF dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi salah tafsir yang lazim tentang cascade NF diambil kasus yang memuat cascade NF, lalu cascade NF dikerjakan mengikuti pakem BER memburuk saat derau mendekati sinyal sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data cascade NF dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga cascade NF harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam salah tafsir yang lazim tentang cascade NF. Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam cascade NF") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Perbandingan dengan pendekatan lain dalam cascade NF" sebagai bekal masuk; tanpa bekal itu, cascade NF kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal salah tafsir yang lazim tentang cascade NF untuk dipakai pada bab berikutnya, "Sintesis dan pertanyaan terbuka: link Budget dan Noise Figure: Desain Sistem". Dalam susunan cabang Telekomunikasi, Jaringan, dan Pengolahan Sinyal, subbab ini menempati simpul yang menghubungkan salah tafsir yang lazim tentang cascade NF dengan pakem baud menghitung simbol; bit rate menghitung bit; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 20: Sintesis dan pertanyaan terbuka: link Budget dan Noise Figure: Desain Sistem</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Link Budget dan Noise Figure: Desain Sistem" (Bidang Kelistrikan, cabang Telekomunikasi, Jaringan, dan Pengolahan Sinyal, kelompok Sistem Komunikasi Analog dan Digital). Isi bab bergerak melalui pengertian sintesis dan pertanyaan terbuka buku ini dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar sintesis dan pertanyaan terbuka buku ini; Mekanisme sintesis dan pertanyaan terbuka buku ini langkah demi langkah; Bukti, data, dan contoh pendukung sintesis dan pertanyaan terbuka buku ini. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan sintesis dan pertanyaan terbuka: link Budget dan Noise Figure: Desain Sistem sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian sintesis dan pertanyaan terbuka buku ini dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: link Budget dan Noise Figure: Desain Sistem. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok sintesis tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian sintesis dalam sintesis dan pertanyaan terbuka: link Budget dan Noise Figure: Desain Sistem</li>
    <li>Pokok pertanyaan terbuka buku ini pada subbab ini</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: PSK lebih kebal derau daripada ASK; kerangka kerja terkait: BER memburuk saat derau mendekati sinyal</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: sintesis dan pertanyaan terbuka buku ini dipahami mengikuti pakem kelompok Sistem Komunikasi Analog dan Digital — indeks modulasi mengatur bandwidth FM. Istilah penyusunnya — sintesis; pertanyaan terbuka buku ini — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam sintesis dan pertanyaan terbuka: link Budget dan Noise Figure: Desain Sistem. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada sintesis dan pertanyaan terbuka buku ini bertumpu pada pakem kelompok ini: kapasitas Shannon C = B log2(1 + SNR). Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal sintesis dan pertanyaan terbuka buku ini dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi sintesis dan pertanyaan terbuka: link Budget dan Noise Figure: Desain Sistem diambil kasus yang memuat sintesis, lalu sintesis dan pertanyaan terbuka buku ini dikerjakan mengikuti pakem ASK, FSK, PSK, QAM adalah modulasi digital dasar sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data sintesis dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga sintesis dan pertanyaan terbuka buku ini harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam sintesis dan pertanyaan terbuka: link Budget dan Noise Figure: Desain Sistem. Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, sintesis dan pertanyaan terbuka buku ini meletakkan bekal bagi seluruh rangkaian sintesis dan pertanyaan terbuka: link Budget dan Noise Figure: Desain Sistem. Ke depan, hasilnya diteruskan ke "Besaran penentu dan hubungan dasar sintesis dan pertanyaan terbuka buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Telekomunikasi, Jaringan, dan Pengolahan Sinyal, subbab ini menempati simpul yang menghubungkan sintesis dan pertanyaan terbuka: link Budget dan Noise Figure: Desain Sistem dengan pakem BER memburuk saat derau mendekati sinyal; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar sintesis dan pertanyaan terbuka buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: link Budget dan Noise Figure: Desain Sistem. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok sintesis tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam sintesis dan pertanyaan terbuka: link Budget dan Noise Figure: Desain Sistem</li>
    <li>Pokok hubungan dasar sintesis pada subbab ini</li>
    <li>Pokok pertanyaan terbuka buku ini pada subbab ini</li>
    <li>Kerangka: indeks modulasi mengatur bandwidth FM; dimensi hitung terkait: kapasitas Shannon C = B log2(1 + SNR)</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah sintesis dan pertanyaan terbuka buku ini, dibaca persis dalam pakem kelompok Sistem Komunikasi Analog dan Digital: ASK, FSK, PSK, QAM adalah modulasi digital dasar. Istilah penyusunnya — sintesis; pertanyaan terbuka buku ini — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam sintesis dan pertanyaan terbuka: link Budget dan Noise Figure: Desain Sistem. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: indeks modulasi mengatur bandwidth FM. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks sintesis dan pertanyaan terbuka buku ini.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada sintesis dan pertanyaan terbuka buku ini, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang sintesis dan pertanyaan terbuka: link Budget dan Noise Figure: Desain Sistem yang memuat sintesis: diketahui dan ditanyakan ditulis lebih dulu, pakem kapasitas Shannon C = B log2(1 + SNR) diterapkan pada sintesis dan pertanyaan terbuka buku ini baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada sintesis diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada sintesis dan pertanyaan terbuka buku ini, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam sintesis dan pertanyaan terbuka: link Budget dan Noise Figure: Desain Sistem. Ruang subbab sebelumnya ("Pengertian sintesis dan pertanyaan terbuka buku ini dan kedudukannya dalam bab ini") dan subbab berikutnya ("Mekanisme sintesis dan pertanyaan terbuka buku ini langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian sintesis dan pertanyaan terbuka buku ini dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, sintesis dan pertanyaan terbuka buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Mekanisme sintesis dan pertanyaan terbuka buku ini langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Telekomunikasi, Jaringan, dan Pengolahan Sinyal, pokok ini bertumpu pada pakem baud menghitung simbol; bit rate menghitung bit dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada sintesis dan pertanyaan terbuka buku ini ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (indeks modulasi mengatur bandwidth FM); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>C. Mekanisme sintesis dan pertanyaan terbuka buku ini langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: link Budget dan Noise Figure: Desain Sistem. Pada akhir subbab, pembaca sanggup membedakan sintesis dari pertanyaan terbuka buku ini dan memilih pendekatan yang tepat untuk masing-masing di dalam sintesis dan pertanyaan terbuka: link Budget dan Noise Figure: Desain Sistem.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme sintesis dalam sintesis dan pertanyaan terbuka: link Budget dan Noise Figure: Desain Sistem</li>
    <li>Pokok pertanyaan terbuka buku ini langkah demi langkah pada subbab ini</li>
    <li>Kerangka: BER memburuk saat derau mendekati sinyal; dimensi hitung terkait: indeks modulasi mengatur bandwidth FM</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti sintesis dan pertanyaan terbuka buku ini sebagaimana dirumuskan pakem kelompok Sistem Komunikasi Analog dan Digital: ASK, FSK, PSK, QAM adalah modulasi digital dasar. Unsur istilah yang menyusunnya (sintesis; pertanyaan terbuka buku ini) diurai lebih dulu, sebab kekeliruan pada sintesis dan pertanyaan terbuka: link Budget dan Noise Figure: Desain Sistem umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur sintesis dan pertanyaan terbuka buku ini diringkas oleh pakem kelompok berikut: BER memburuk saat derau mendekati sinyal. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi sintesis dan pertanyaan terbuka buku ini pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus sintesis dari awal sampai akhir: rumusan soal, penerapan pakem kapasitas Shannon C = B log2(1 + SNR) pada sintesis dan pertanyaan terbuka buku ini, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data sintesis yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang sintesis dan pertanyaan terbuka buku ini dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam sintesis dan pertanyaan terbuka: link Budget dan Noise Figure: Desain Sistem. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar sintesis dan pertanyaan terbuka buku ini") dan subbab berikutnya ("Bukti, data, dan contoh pendukung sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar sintesis dan pertanyaan terbuka buku ini" sebagai bekal masuk; tanpa bekal itu, sintesis dan pertanyaan terbuka buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung sintesis dan pertanyaan terbuka buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Telekomunikasi, Jaringan, dan Pengolahan Sinyal ditopang oleh pakem indeks modulasi mengatur bandwidth FM; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil sintesis dan pertanyaan terbuka buku ini sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada sintesis dan pertanyaan terbuka buku ini rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam sintesis dan pertanyaan terbuka: link Budget dan Noise Figure: Desain Sistem. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem BER memburuk saat derau mendekati sinyal, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>D. Bukti, data, dan contoh pendukung sintesis dan pertanyaan terbuka buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: link Budget dan Noise Figure: Desain Sistem. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok sintesis tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam sintesis dan pertanyaan terbuka: link Budget dan Noise Figure: Desain Sistem</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung sintesis pada subbab ini</li>
    <li>Kerangka: ASK, FSK, PSK, QAM adalah modulasi digital dasar; dimensi hitung terkait: indeks modulasi mengatur bandwidth FM</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: sintesis dan pertanyaan terbuka buku ini dipahami mengikuti pakem kelompok Sistem Komunikasi Analog dan Digital — baud menghitung simbol; bit rate menghitung bit. Istilah penyusunnya — sintesis; pertanyaan terbuka buku ini — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam sintesis dan pertanyaan terbuka: link Budget dan Noise Figure: Desain Sistem. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada sintesis dan pertanyaan terbuka buku ini bertumpu pada pakem kelompok ini: PSK lebih kebal derau daripada ASK. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal sintesis dan pertanyaan terbuka buku ini dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi sintesis dan pertanyaan terbuka: link Budget dan Noise Figure: Desain Sistem diambil kasus yang memuat sintesis, lalu sintesis dan pertanyaan terbuka buku ini dikerjakan mengikuti pakem BER memburuk saat derau mendekati sinyal sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data sintesis dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga sintesis dan pertanyaan terbuka buku ini harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini sintesis dan pertanyaan terbuka: link Budget dan Noise Figure: Desain Sistem dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Mekanisme sintesis dan pertanyaan terbuka buku ini langkah demi langkah") dan subbab berikutnya ("Sejarah singkat pemahaman tentang sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme sintesis dan pertanyaan terbuka buku ini langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, sintesis dan pertanyaan terbuka buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang sintesis dan pertanyaan terbuka buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Telekomunikasi, Jaringan, dan Pengolahan Sinyal, subbab ini menempati simpul yang menghubungkan sintesis dan pertanyaan terbuka: link Budget dan Noise Figure: Desain Sistem dengan pakem kapasitas Shannon C = B log2(1 + SNR); menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>E. Sejarah singkat pemahaman tentang sintesis dan pertanyaan terbuka buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: link Budget dan Noise Figure: Desain Sistem. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil sintesis dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang sintesis dalam sintesis dan pertanyaan terbuka: link Budget dan Noise Figure: Desain Sistem</li>
    <li>Pokok pertanyaan terbuka buku ini pada subbab ini</li>
    <li>Kerangka: baud menghitung simbol; bit rate menghitung bit; dimensi hitung terkait: ASK, FSK, PSK, QAM adalah modulasi digital dasar</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah sintesis dan pertanyaan terbuka buku ini, dibaca persis dalam pakem kelompok Sistem Komunikasi Analog dan Digital: ASK, FSK, PSK, QAM adalah modulasi digital dasar. Istilah penyusunnya — sintesis; pertanyaan terbuka buku ini — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam sintesis dan pertanyaan terbuka: link Budget dan Noise Figure: Desain Sistem. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: PSK lebih kebal derau daripada ASK. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks sintesis dan pertanyaan terbuka buku ini.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada sintesis dan pertanyaan terbuka buku ini, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang sintesis dan pertanyaan terbuka: link Budget dan Noise Figure: Desain Sistem yang memuat sintesis: diketahui dan ditanyakan ditulis lebih dulu, pakem baud menghitung simbol; bit rate menghitung bit diterapkan pada sintesis dan pertanyaan terbuka buku ini baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada sintesis diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada sintesis dan pertanyaan terbuka buku ini, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam sintesis dan pertanyaan terbuka: link Budget dan Noise Figure: Desain Sistem. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung sintesis dan pertanyaan terbuka buku ini" sebagai bekal masuk; tanpa bekal itu, sintesis dan pertanyaan terbuka buku ini kehilangan titik berangkatnya. Sebagai subbab penutup, pokok ini menjadi bekal akhir buku dan jembatan ke buku lain dalam kelompok Sistem Komunikasi Analog dan Digital. Pada peta cabang Telekomunikasi, Jaringan, dan Pengolahan Sinyal, pokok ini bertumpu pada pakem BER memburuk saat derau mendekati sinyal dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>
