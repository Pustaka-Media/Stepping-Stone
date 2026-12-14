<h1>Filter Digital FIR dan IIR: Desain dan Implementasi</h1>

<h2>Daftar Bab Buku 12</h2>

<p><strong>Batas Cakupan:</strong> FIR filter (moving average, window method); IIR filter (Butterworth, Chebyshev, elliptic); bilinear transform; phase response. TIDAK membahas adaptive filter (belum dialokasikan — kandidat buku baru)</p>

<details>
<summary><h2>Bab 1: Peta dan kedudukan bahasan: filter Digital FIR dan IIR: Desain dan Implementasi</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Filter Digital FIR dan IIR: Desain dan Implementasi" (Bidang Kelistrikan, cabang Sistem Kendali dan Instrumentasi, kelompok Kendali Digital, Estimasi, dan Filter Kalman). Isi bab bergerak melalui batas keabsahan dan kegagalan model peta dan kedudukan bahasan buku ini; Salah tafsir yang lazim mengenai peta dan kedudukan bahasan buku ini; Pertanyaan terbuka terkait peta dan kedudukan bahasan buku ini; Sejarah singkat pemahaman tentang peta dan kedudukan bahasan buku ini. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan peta dan kedudukan bahasan: filter Digital FIR dan IIR: Desain dan Implementasi sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Batas keabsahan dan kegagalan model peta dan kedudukan bahasan buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: filter Digital FIR dan IIR: Desain dan Implementasi. Pada akhir subbab, pembaca sanggup membedakan peta dari kedudukan bahasan buku ini dan memilih pendekatan yang tepat untuk masing-masing di dalam peta dan kedudukan bahasan: filter Digital FIR dan IIR: Desain dan Implementasi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam peta dan kedudukan bahasan: filter Digital FIR dan IIR: Desain dan Implementasi</li>
    <li>Pokok kegagalan model peta pada subbab ini</li>
    <li>Pokok kedudukan bahasan buku ini pada subbab ini</li>
    <li>Kerangka: filter Kalman optimal secara statistik untuk derau Gaussian; kerangka kerja terkait: gain Kalman tunak menyederhanakan implementasi</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: peta dan kedudukan bahasan buku ini dipahami mengikuti pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman — gain Kalman tunak menyederhanakan implementasi. Unsur istilah yang menyusunnya (peta; kedudukan bahasan buku ini) diurai lebih dulu, sebab kekeliruan pada peta dan kedudukan bahasan: filter Digital FIR dan IIR: Desain dan Implementasi umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada peta dan kedudukan bahasan buku ini bertumpu pada pakem kelompok ini: filter Kalman optimal secara statistik untuk derau Gaussian. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal peta dan kedudukan bahasan buku ini dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi peta dan kedudukan bahasan: filter Digital FIR dan IIR: Desain dan Implementasi diambil kasus yang memuat peta, lalu peta dan kedudukan bahasan buku ini dikerjakan mengikuti pakem dualitas: desain pengamat cermin desain kendali sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data peta dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga peta dan kedudukan bahasan buku ini harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam peta dan kedudukan bahasan: filter Digital FIR dan IIR: Desain dan Implementasi. Ruang subbab berikutnya ("Salah tafsir yang lazim mengenai peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, peta dan kedudukan bahasan buku ini meletakkan bekal bagi seluruh rangkaian peta dan kedudukan bahasan: filter Digital FIR dan IIR: Desain dan Implementasi. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai peta dan kedudukan bahasan buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Kendali dan Instrumentasi, subbab ini menempati simpul yang menghubungkan peta dan kedudukan bahasan: filter Digital FIR dan IIR: Desain dan Implementasi dengan pakem diskritisasi penahan orde nol (ZOH) menjembatani analog-digital; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>B. Salah tafsir yang lazim mengenai peta dan kedudukan bahasan buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: filter Digital FIR dan IIR: Desain dan Implementasi. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai peta — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai peta dalam peta dan kedudukan bahasan: filter Digital FIR dan IIR: Desain dan Implementasi</li>
    <li>Pokok kedudukan bahasan buku ini pada subbab ini</li>
    <li>Kerangka: gain Kalman tunak menyederhanakan implementasi; dimensi hitung terkait: dualitas: desain pengamat cermin desain kendali</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: peta dan kedudukan bahasan buku ini dipahami mengikuti pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman — gain Kalman tunak menyederhanakan implementasi. Istilah penyusunnya — peta; kedudukan bahasan buku ini — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam peta dan kedudukan bahasan: filter Digital FIR dan IIR: Desain dan Implementasi. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada peta dan kedudukan bahasan buku ini bertumpu pada pakem kelompok ini: filter Kalman optimal secara statistik untuk derau Gaussian. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal peta dan kedudukan bahasan buku ini dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi peta dan kedudukan bahasan: filter Digital FIR dan IIR: Desain dan Implementasi diambil kasus yang memuat peta, lalu peta dan kedudukan bahasan buku ini dikerjakan mengikuti pakem dualitas: desain pengamat cermin desain kendali sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data peta dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga peta dan kedudukan bahasan buku ini harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam peta dan kedudukan bahasan: filter Digital FIR dan IIR: Desain dan Implementasi. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model peta dan kedudukan bahasan buku ini") dan subbab berikutnya ("Pertanyaan terbuka terkait peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model peta dan kedudukan bahasan buku ini" sebagai bekal masuk; tanpa bekal itu, peta dan kedudukan bahasan buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait peta dan kedudukan bahasan buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Kendali dan Instrumentasi, subbab ini menempati simpul yang menghubungkan peta dan kedudukan bahasan: filter Digital FIR dan IIR: Desain dan Implementasi dengan pakem diskritisasi penahan orde nol (ZOH) menjembatani analog-digital; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada peta dan kedudukan bahasan buku ini, kekeliruan khas pembaca adalah tertukar antara peta dan kedudukan bahasan buku ini, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>C. Pertanyaan terbuka terkait peta dan kedudukan bahasan buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: filter Digital FIR dan IIR: Desain dan Implementasi. Pada akhir subbab, pembaca sanggup membedakan peta dari kedudukan bahasan buku ini dan memilih pendekatan yang tepat untuk masing-masing di dalam peta dan kedudukan bahasan: filter Digital FIR dan IIR: Desain dan Implementasi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait peta dalam peta dan kedudukan bahasan: filter Digital FIR dan IIR: Desain dan Implementasi</li>
    <li>Pokok kedudukan bahasan buku ini pada subbab ini</li>
    <li>Kerangka: diskritisasi penahan orde nol (ZOH) menjembatani analog-digital; dimensi hitung terkait: dualitas: desain pengamat cermin desain kendali</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: peta dan kedudukan bahasan buku ini dipahami mengikuti pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman — gain Kalman tunak menyederhanakan implementasi. Pembaca dikenalkan pada kosakata pokoknya — peta; kedudukan bahasan buku ini — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di peta dan kedudukan bahasan: filter Digital FIR dan IIR: Desain dan Implementasi, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada peta dan kedudukan bahasan buku ini bertumpu pada pakem kelompok ini: filter Kalman optimal secara statistik untuk derau Gaussian. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal peta dan kedudukan bahasan buku ini dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi peta dan kedudukan bahasan: filter Digital FIR dan IIR: Desain dan Implementasi diambil kasus yang memuat peta, lalu peta dan kedudukan bahasan buku ini dikerjakan mengikuti pakem dualitas: desain pengamat cermin desain kendali sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data peta dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga peta dan kedudukan bahasan buku ini harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini peta dan kedudukan bahasan: filter Digital FIR dan IIR: Desain dan Implementasi dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai peta dan kedudukan bahasan buku ini") dan subbab berikutnya ("Sejarah singkat pemahaman tentang peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai peta dan kedudukan bahasan buku ini" sebagai bekal masuk; tanpa bekal itu, peta dan kedudukan bahasan buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang peta dan kedudukan bahasan buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Kendali dan Instrumentasi, subbab ini menempati simpul yang menghubungkan peta dan kedudukan bahasan: filter Digital FIR dan IIR: Desain dan Implementasi dengan pakem diskritisasi penahan orde nol (ZOH) menjembatani analog-digital; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>D. Sejarah singkat pemahaman tentang peta dan kedudukan bahasan buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: filter Digital FIR dan IIR: Desain dan Implementasi. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok peta tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang peta dalam peta dan kedudukan bahasan: filter Digital FIR dan IIR: Desain dan Implementasi</li>
    <li>Pokok kedudukan bahasan buku ini pada subbab ini</li>
    <li>Kerangka: pengamat Luenberger menempatkan kutub estimasi; kerangka kerja terkait: dualitas: desain pengamat cermin desain kendali</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti peta dan kedudukan bahasan buku ini sebagaimana dirumuskan pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman: dualitas: desain pengamat cermin desain kendali. Pembaca dikenalkan pada kosakata pokoknya — peta; kedudukan bahasan buku ini — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di peta dan kedudukan bahasan: filter Digital FIR dan IIR: Desain dan Implementasi, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur peta dan kedudukan bahasan buku ini diringkas oleh pakem kelompok berikut: filter Kalman optimal secara statistik untuk derau Gaussian. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi peta dan kedudukan bahasan buku ini pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus peta dari awal sampai akhir: rumusan soal, penerapan pakem gain Kalman tunak menyederhanakan implementasi pada peta dan kedudukan bahasan buku ini, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data peta yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang peta dan kedudukan bahasan buku ini dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam peta dan kedudukan bahasan: filter Digital FIR dan IIR: Desain dan Implementasi. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait peta dan kedudukan bahasan buku ini") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait peta dan kedudukan bahasan buku ini" sebagai bekal masuk; tanpa bekal itu, peta dan kedudukan bahasan buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan peta dan kedudukan bahasan buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Kendali dan Instrumentasi ditopang oleh pakem pengamat Luenberger menempatkan kutub estimasi; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil peta dan kedudukan bahasan buku ini sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>E. Teknik pengukuran yang terkait dengan peta dan kedudukan bahasan buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: filter Digital FIR dan IIR: Desain dan Implementasi. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai peta — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan peta dalam peta dan kedudukan bahasan: filter Digital FIR dan IIR: Desain dan Implementasi</li>
    <li>Pokok kedudukan bahasan buku ini pada subbab ini</li>
    <li>Kerangka: pengamat Luenberger menempatkan kutub estimasi; dimensi hitung terkait: diskritisasi penahan orde nol (ZOH) menjembatani analog-digital</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah peta dan kedudukan bahasan buku ini, dibaca persis dalam pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman: dualitas: desain pengamat cermin desain kendali. Pembaca dikenalkan pada kosakata pokoknya — peta; kedudukan bahasan buku ini — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di peta dan kedudukan bahasan: filter Digital FIR dan IIR: Desain dan Implementasi, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: gain Kalman tunak menyederhanakan implementasi. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks peta dan kedudukan bahasan buku ini.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada peta dan kedudukan bahasan buku ini, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang peta dan kedudukan bahasan: filter Digital FIR dan IIR: Desain dan Implementasi yang memuat peta: diketahui dan ditanyakan ditulis lebih dulu, pakem filter Kalman optimal secara statistik untuk derau Gaussian diterapkan pada peta dan kedudukan bahasan buku ini baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada peta diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada peta dan kedudukan bahasan buku ini, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam peta dan kedudukan bahasan: filter Digital FIR dan IIR: Desain dan Implementasi. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang peta dan kedudukan bahasan buku ini" sebagai bekal masuk; tanpa bekal itu, peta dan kedudukan bahasan buku ini kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal peta dan kedudukan bahasan: filter Digital FIR dan IIR: Desain dan Implementasi untuk dipakai pada bab berikutnya, "Perbandingan pendekatan dalam memahami FIR filter (moving average, window method)". Pada peta cabang Sistem Kendali dan Instrumentasi, pokok ini bertumpu pada pakem pengamat Luenberger menempatkan kutub estimasi dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada peta dan kedudukan bahasan buku ini ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (gain Kalman tunak menyederhanakan implementasi); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

</details>

<details>
<summary><h2>Bab 2: Perbandingan pendekatan dalam memahami FIR filter (moving average, window method)</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Filter Digital FIR dan IIR: Desain dan Implementasi" (Bidang Kelistrikan, cabang Sistem Kendali dan Instrumentasi, kelompok Kendali Digital, Estimasi, dan Filter Kalman). Isi bab bergerak melalui besaran penentu dan hubungan dasar FIR filter (moving average, window method); Mekanisme FIR filter (moving average, window method) langkah demi langkah; Bukti, data, dan contoh pendukung FIR filter (moving average, window method); Penerapan FIR filter (moving average, window method) pada kasus nyata. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan perbandingan pendekatan dalam memahami FIR filter (moving average, window method) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar FIR filter (moving average, window method)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan FIR filter (moving average, window method) secara tepat dalam rangkaian perbandingan pendekatan dalam memahami FIR filter (moving average, window method). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil FIR filter (moving average dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam perbandingan pendekatan dalam memahami FIR filter (moving average, window method)</li>
    <li>Pokok hubungan dasar FIR filter (moving average pada subbab ini</li>
    <li>Pokok window method) pada subbab ini</li>
    <li>Kerangka: diskritisasi penahan orde nol (ZOH) menjembatani analog-digital; dimensi hitung terkait: pengamat Luenberger menempatkan kutub estimasi</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti FIR filter (moving average, window method) sebagaimana dirumuskan pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman: filter Kalman optimal secara statistik untuk derau Gaussian. Istilah penyusunnya — FIR filter (moving average; window method) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam perbandingan pendekatan dalam memahami FIR filter (moving average, window method). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur FIR filter (moving average, window method) diringkas oleh pakem kelompok berikut: kutub diskrit stabil di dalam lingkaran satuan bidang-z. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi FIR filter (moving average, window method) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus FIR filter (moving average dari awal sampai akhir: rumusan soal, penerapan pakem diskritisasi penahan orde nol (ZOH) menjembatani analog-digital pada FIR filter (moving average, window method), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data FIR filter (moving average yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang FIR filter (moving average, window method) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam perbandingan pendekatan dalam memahami FIR filter (moving average, window method). Ruang subbab berikutnya ("Mekanisme FIR filter (moving average, window method) langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, FIR filter (moving average, window method) meletakkan bekal bagi seluruh rangkaian perbandingan pendekatan dalam memahami FIR filter (moving average, window method). Ke depan, hasilnya diteruskan ke "Mekanisme FIR filter (moving average, window method) langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Kendali dan Instrumentasi ditopang oleh pakem pengamat Luenberger menempatkan kutub estimasi; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil FIR filter (moving average, window method) sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada FIR filter (moving average, window method) rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam perbandingan pendekatan dalam memahami FIR filter (moving average, window method). Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem kutub diskrit stabil di dalam lingkaran satuan bidang-z, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>B. Mekanisme FIR filter (moving average, window method) langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan FIR filter (moving average, window method) secara tepat dalam rangkaian perbandingan pendekatan dalam memahami FIR filter (moving average, window method). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil FIR filter (moving average dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme FIR filter (moving average dalam perbandingan pendekatan dalam memahami FIR filter (moving average, window method)</li>
    <li>Pokok window method) langkah demi langkah pada subbab ini</li>
    <li>Kerangka: gain Kalman tunak menyederhanakan implementasi; dimensi hitung terkait: pengamat Luenberger menempatkan kutub estimasi</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: FIR filter (moving average, window method) dipahami mengikuti pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman — filter Kalman optimal secara statistik untuk derau Gaussian. Pembaca dikenalkan pada kosakata pokoknya — FIR filter (moving average; window method) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di perbandingan pendekatan dalam memahami FIR filter (moving average, window method), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada FIR filter (moving average, window method) bertumpu pada pakem kelompok ini: kutub diskrit stabil di dalam lingkaran satuan bidang-z. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal FIR filter (moving average, window method) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi perbandingan pendekatan dalam memahami FIR filter (moving average, window method) diambil kasus yang memuat FIR filter (moving average, lalu FIR filter (moving average, window method) dikerjakan mengikuti pakem gain Kalman tunak menyederhanakan implementasi sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data FIR filter (moving average dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga FIR filter (moving average, window method) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam perbandingan pendekatan dalam memahami FIR filter (moving average, window method). Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar FIR filter (moving average, window method)") dan subbab berikutnya ("Bukti, data, dan contoh pendukung FIR filter (moving average, window method)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar FIR filter (moving average, window method)" sebagai bekal masuk; tanpa bekal itu, FIR filter (moving average, window method) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung FIR filter (moving average, window method)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Kendali dan Instrumentasi, subbab ini menempati simpul yang menghubungkan perbandingan pendekatan dalam memahami FIR filter (moving average, window method) dengan pakem dualitas: desain pengamat cermin desain kendali; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada FIR filter (moving average, window method), kekeliruan khas pembaca adalah tertukar antara FIR filter (moving average dan window method), serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>C. Bukti, data, dan contoh pendukung FIR filter (moving average, window method)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan FIR filter (moving average, window method) secara tepat dalam rangkaian perbandingan pendekatan dalam memahami FIR filter (moving average, window method). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok FIR filter (moving average tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam perbandingan pendekatan dalam memahami FIR filter (moving average, window method)</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung FIR filter (moving average pada subbab ini</li>
    <li>Kerangka: diskritisasi penahan orde nol (ZOH) menjembatani analog-digital; dimensi hitung terkait: kutub diskrit stabil di dalam lingkaran satuan bidang-z</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti FIR filter (moving average, window method) sebagaimana dirumuskan pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman: filter Kalman optimal secara statistik untuk derau Gaussian. Istilah penyusunnya — FIR filter (moving average; window method) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam perbandingan pendekatan dalam memahami FIR filter (moving average, window method). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur FIR filter (moving average, window method) diringkas oleh pakem kelompok berikut: diskritisasi penahan orde nol (ZOH) menjembatani analog-digital. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi FIR filter (moving average, window method) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus FIR filter (moving average dari awal sampai akhir: rumusan soal, penerapan pakem dualitas: desain pengamat cermin desain kendali pada FIR filter (moving average, window method), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data FIR filter (moving average yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang FIR filter (moving average, window method) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam perbandingan pendekatan dalam memahami FIR filter (moving average, window method). Ruang subbab sebelumnya ("Mekanisme FIR filter (moving average, window method) langkah demi langkah") dan subbab berikutnya ("Penerapan FIR filter (moving average, window method) pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme FIR filter (moving average, window method) langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, FIR filter (moving average, window method) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan FIR filter (moving average, window method) pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Kendali dan Instrumentasi ditopang oleh pakem kutub diskrit stabil di dalam lingkaran satuan bidang-z; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil FIR filter (moving average, window method) sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>D. Penerapan FIR filter (moving average, window method) pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan FIR filter (moving average, window method) secara tepat dalam rangkaian perbandingan pendekatan dalam memahami FIR filter (moving average, window method). Pada akhir subbab, pembaca sanggup membedakan FIR filter (moving average dari window method) dan memilih pendekatan yang tepat untuk masing-masing di dalam perbandingan pendekatan dalam memahami FIR filter (moving average, window method).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan FIR filter (moving average dalam perbandingan pendekatan dalam memahami FIR filter (moving average, window method)</li>
    <li>Pokok window method) pada kasus nyata pada subbab ini</li>
    <li>Kerangka: kutub diskrit stabil di dalam lingkaran satuan bidang-z; kerangka kerja terkait: filter Kalman optimal secara statistik untuk derau Gaussian</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: FIR filter (moving average, window method) dipahami mengikuti pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman — filter Kalman optimal secara statistik untuk derau Gaussian. Pembaca dikenalkan pada kosakata pokoknya — FIR filter (moving average; window method) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di perbandingan pendekatan dalam memahami FIR filter (moving average, window method), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada FIR filter (moving average, window method) bertumpu pada pakem kelompok ini: dualitas: desain pengamat cermin desain kendali. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal FIR filter (moving average, window method) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi perbandingan pendekatan dalam memahami FIR filter (moving average, window method) diambil kasus yang memuat FIR filter (moving average, lalu FIR filter (moving average, window method) dikerjakan mengikuti pakem pengamat Luenberger menempatkan kutub estimasi sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data FIR filter (moving average dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga FIR filter (moving average, window method) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam perbandingan pendekatan dalam memahami FIR filter (moving average, window method). Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung FIR filter (moving average, window method)") dan subbab berikutnya ("Salah tafsir yang lazim mengenai FIR filter (moving average, window method)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung FIR filter (moving average, window method)" sebagai bekal masuk; tanpa bekal itu, FIR filter (moving average, window method) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai FIR filter (moving average, window method)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Kendali dan Instrumentasi, subbab ini menempati simpul yang menghubungkan perbandingan pendekatan dalam memahami FIR filter (moving average, window method) dengan pakem kutub diskrit stabil di dalam lingkaran satuan bidang-z; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada FIR filter (moving average, window method), kekeliruan khas pembaca adalah tertukar antara FIR filter (moving average dan window method), serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>E. Salah tafsir yang lazim mengenai FIR filter (moving average, window method)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan FIR filter (moving average, window method) secara tepat dalam rangkaian perbandingan pendekatan dalam memahami FIR filter (moving average, window method). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai FIR filter (moving average — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai FIR filter (moving average dalam perbandingan pendekatan dalam memahami FIR filter (moving average, window method)</li>
    <li>Pokok window method) pada subbab ini</li>
    <li>Kerangka: kutub diskrit stabil di dalam lingkaran satuan bidang-z; dimensi hitung terkait: filter Kalman optimal secara statistik untuk derau Gaussian</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah FIR filter (moving average, window method), dibaca persis dalam pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman: filter Kalman optimal secara statistik untuk derau Gaussian. Istilah penyusunnya — FIR filter (moving average; window method) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam perbandingan pendekatan dalam memahami FIR filter (moving average, window method). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: pengamat Luenberger menempatkan kutub estimasi. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks FIR filter (moving average, window method).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada FIR filter (moving average, window method), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang perbandingan pendekatan dalam memahami FIR filter (moving average, window method) yang memuat FIR filter (moving average: diketahui dan ditanyakan ditulis lebih dulu, pakem kutub diskrit stabil di dalam lingkaran satuan bidang-z diterapkan pada FIR filter (moving average, window method) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada FIR filter (moving average diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada FIR filter (moving average, window method), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam perbandingan pendekatan dalam memahami FIR filter (moving average, window method). Ruang subbab sebelumnya ("Penerapan FIR filter (moving average, window method) pada kasus nyata") dan subbab berikutnya ("Sejarah singkat pemahaman tentang FIR filter (moving average, window method)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan FIR filter (moving average, window method) pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, FIR filter (moving average, window method) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang FIR filter (moving average, window method)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Kendali dan Instrumentasi, pokok ini bertumpu pada pakem dualitas: desain pengamat cermin desain kendali dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada FIR filter (moving average, window method) ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (pengamat Luenberger menempatkan kutub estimasi); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>F. Sejarah singkat pemahaman tentang FIR filter (moving average, window method)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan FIR filter (moving average, window method) secara tepat dalam rangkaian perbandingan pendekatan dalam memahami FIR filter (moving average, window method). Pada akhir subbab, pembaca sanggup membedakan FIR filter (moving average dari window method) dan memilih pendekatan yang tepat untuk masing-masing di dalam perbandingan pendekatan dalam memahami FIR filter (moving average, window method).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang FIR filter (moving average dalam perbandingan pendekatan dalam memahami FIR filter (moving average, window method)</li>
    <li>Pokok window method) pada subbab ini</li>
    <li>Kerangka: filter Kalman optimal secara statistik untuk derau Gaussian; dimensi hitung terkait: dualitas: desain pengamat cermin desain kendali</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: FIR filter (moving average, window method) dipahami mengikuti pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman — filter Kalman optimal secara statistik untuk derau Gaussian. Unsur istilah yang menyusunnya (FIR filter (moving average; window method)) diurai lebih dulu, sebab kekeliruan pada perbandingan pendekatan dalam memahami FIR filter (moving average, window method) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada FIR filter (moving average, window method) bertumpu pada pakem kelompok ini: kutub diskrit stabil di dalam lingkaran satuan bidang-z. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal FIR filter (moving average, window method) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi perbandingan pendekatan dalam memahami FIR filter (moving average, window method) diambil kasus yang memuat FIR filter (moving average, lalu FIR filter (moving average, window method) dikerjakan mengikuti pakem diskritisasi penahan orde nol (ZOH) menjembatani analog-digital sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data FIR filter (moving average dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga FIR filter (moving average, window method) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam perbandingan pendekatan dalam memahami FIR filter (moving average, window method). Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai FIR filter (moving average, window method)") dan subbab berikutnya ("Sintesis sementara mengenai FIR filter (moving average, window method)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai FIR filter (moving average, window method)" sebagai bekal masuk; tanpa bekal itu, FIR filter (moving average, window method) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai FIR filter (moving average, window method)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Kendali dan Instrumentasi, subbab ini menempati simpul yang menghubungkan perbandingan pendekatan dalam memahami FIR filter (moving average, window method) dengan pakem dualitas: desain pengamat cermin desain kendali; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>G. Sintesis sementara mengenai FIR filter (moving average, window method)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan FIR filter (moving average, window method) secara tepat dalam rangkaian perbandingan pendekatan dalam memahami FIR filter (moving average, window method). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai FIR filter (moving average — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai FIR filter (moving average dalam perbandingan pendekatan dalam memahami FIR filter (moving average, window method)</li>
    <li>Pokok window method) pada subbab ini</li>
    <li>Kerangka: dualitas: desain pengamat cermin desain kendali; kerangka kerja terkait: kutub diskrit stabil di dalam lingkaran satuan bidang-z</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah FIR filter (moving average, window method), dibaca persis dalam pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman: filter Kalman optimal secara statistik untuk derau Gaussian. Pembaca dikenalkan pada kosakata pokoknya — FIR filter (moving average; window method) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di perbandingan pendekatan dalam memahami FIR filter (moving average, window method), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: gain Kalman tunak menyederhanakan implementasi. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks FIR filter (moving average, window method).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada FIR filter (moving average, window method), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang perbandingan pendekatan dalam memahami FIR filter (moving average, window method) yang memuat FIR filter (moving average: diketahui dan ditanyakan ditulis lebih dulu, pakem diskritisasi penahan orde nol (ZOH) menjembatani analog-digital diterapkan pada FIR filter (moving average, window method) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada FIR filter (moving average diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada FIR filter (moving average, window method), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini perbandingan pendekatan dalam memahami FIR filter (moving average, window method) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang FIR filter (moving average, window method)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang FIR filter (moving average, window method)" sebagai bekal masuk; tanpa bekal itu, FIR filter (moving average, window method) kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal perbandingan pendekatan dalam memahami FIR filter (moving average, window method) untuk dipakai pada bab berikutnya, "Parameter penentu dan sensitivitasnya pada IIR filter (Butterworth, Chebyshev, elliptic)". Pada peta cabang Sistem Kendali dan Instrumentasi, pokok ini bertumpu pada pakem dualitas: desain pengamat cermin desain kendali dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 3: Parameter penentu dan sensitivitasnya pada IIR filter (Butterworth, Chebyshev, elliptic)</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Filter Digital FIR dan IIR: Desain dan Implementasi" (Bidang Kelistrikan, cabang Sistem Kendali dan Instrumentasi, kelompok Kendali Digital, Estimasi, dan Filter Kalman). Isi bab bergerak melalui besaran penentu dan hubungan dasar IIR filter (Butterworth, Chebyshev, elliptic); Mekanisme IIR filter (Butterworth, Chebyshev, elliptic) langkah demi langkah; Salah tafsir yang lazim mengenai IIR filter (Butterworth, Chebyshev, elliptic); Pertanyaan terbuka terkait IIR filter (Butterworth, Chebyshev, elliptic). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan parameter penentu dan sensitivitasnya pada IIR filter (Butterworth, Chebyshev, elliptic) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar IIR filter (Butterworth, Chebyshev, elliptic)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan IIR filter (Butterworth, Chebyshev, elliptic) secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada IIR filter (Butterworth, Chebyshev, elliptic). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok IIR filter (Butterworth tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam parameter penentu dan sensitivitasnya pada IIR filter (Butterworth, Chebyshev, elliptic)</li>
    <li>Pokok hubungan dasar IIR filter (Butterworth pada subbab ini</li>
    <li>Pokok chebyshev pada subbab ini</li>
    <li>Kerangka: filter Kalman optimal secara statistik untuk derau Gaussian; kerangka kerja terkait: kutub diskrit stabil di dalam lingkaran satuan bidang-z</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti IIR filter (Butterworth, Chebyshev, elliptic) sebagaimana dirumuskan pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman: filter Kalman optimal secara statistik untuk derau Gaussian. Istilah penyusunnya — IIR filter (Butterworth; chebyshev; elliptic) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam parameter penentu dan sensitivitasnya pada IIR filter (Butterworth, Chebyshev, elliptic). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur IIR filter (Butterworth, Chebyshev, elliptic) diringkas oleh pakem kelompok berikut: gain Kalman tunak menyederhanakan implementasi. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi IIR filter (Butterworth, Chebyshev, elliptic) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus IIR filter (Butterworth dari awal sampai akhir: rumusan soal, penerapan pakem dualitas: desain pengamat cermin desain kendali pada IIR filter (Butterworth, Chebyshev, elliptic), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data IIR filter (Butterworth yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang IIR filter (Butterworth, Chebyshev, elliptic) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini parameter penentu dan sensitivitasnya pada IIR filter (Butterworth, Chebyshev, elliptic) dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Mekanisme IIR filter (Butterworth, Chebyshev, elliptic) langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, IIR filter (Butterworth, Chebyshev, elliptic) meletakkan bekal bagi seluruh rangkaian parameter penentu dan sensitivitasnya pada IIR filter (Butterworth, Chebyshev, elliptic). Ke depan, hasilnya diteruskan ke "Mekanisme IIR filter (Butterworth, Chebyshev, elliptic) langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Kendali dan Instrumentasi ditopang oleh pakem pengamat Luenberger menempatkan kutub estimasi; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil IIR filter (Butterworth, Chebyshev, elliptic) sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada IIR filter (Butterworth, Chebyshev, elliptic) rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam parameter penentu dan sensitivitasnya pada IIR filter (Butterworth, Chebyshev, elliptic). Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem gain Kalman tunak menyederhanakan implementasi, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>B. Mekanisme IIR filter (Butterworth, Chebyshev, elliptic) langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan IIR filter (Butterworth, Chebyshev, elliptic) secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada IIR filter (Butterworth, Chebyshev, elliptic). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil IIR filter (Butterworth dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme IIR filter (Butterworth dalam parameter penentu dan sensitivitasnya pada IIR filter (Butterworth, Chebyshev, elliptic)</li>
    <li>Pokok chebyshev pada subbab ini</li>
    <li>Pokok elliptic) langkah demi langkah pada subbab ini</li>
    <li>Kerangka: kutub diskrit stabil di dalam lingkaran satuan bidang-z; kerangka kerja terkait: dualitas: desain pengamat cermin desain kendali</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah IIR filter (Butterworth, Chebyshev, elliptic), dibaca persis dalam pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman: filter Kalman optimal secara statistik untuk derau Gaussian. Unsur istilah yang menyusunnya (IIR filter (Butterworth; chebyshev; elliptic)) diurai lebih dulu, sebab kekeliruan pada parameter penentu dan sensitivitasnya pada IIR filter (Butterworth, Chebyshev, elliptic) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: dualitas: desain pengamat cermin desain kendali. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks IIR filter (Butterworth, Chebyshev, elliptic).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada IIR filter (Butterworth, Chebyshev, elliptic), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang parameter penentu dan sensitivitasnya pada IIR filter (Butterworth, Chebyshev, elliptic) yang memuat IIR filter (Butterworth: diketahui dan ditanyakan ditulis lebih dulu, pakem pengamat Luenberger menempatkan kutub estimasi diterapkan pada IIR filter (Butterworth, Chebyshev, elliptic) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada IIR filter (Butterworth diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada IIR filter (Butterworth, Chebyshev, elliptic), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini parameter penentu dan sensitivitasnya pada IIR filter (Butterworth, Chebyshev, elliptic) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar IIR filter (Butterworth, Chebyshev, elliptic)") dan subbab berikutnya ("Salah tafsir yang lazim mengenai IIR filter (Butterworth, Chebyshev, elliptic)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar IIR filter (Butterworth, Chebyshev, elliptic)" sebagai bekal masuk; tanpa bekal itu, IIR filter (Butterworth, Chebyshev, elliptic) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai IIR filter (Butterworth, Chebyshev, elliptic)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Kendali dan Instrumentasi, pokok ini bertumpu pada pakem diskritisasi penahan orde nol (ZOH) menjembatani analog-digital dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada IIR filter (Butterworth, Chebyshev, elliptic) ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (dualitas: desain pengamat cermin desain kendali); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>C. Salah tafsir yang lazim mengenai IIR filter (Butterworth, Chebyshev, elliptic)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan IIR filter (Butterworth, Chebyshev, elliptic) secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada IIR filter (Butterworth, Chebyshev, elliptic). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok IIR filter (Butterworth tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai IIR filter (Butterworth dalam parameter penentu dan sensitivitasnya pada IIR filter (Butterworth, Chebyshev, elliptic)</li>
    <li>Pokok chebyshev pada subbab ini</li>
    <li>Pokok elliptic) pada subbab ini</li>
    <li>Kerangka: dualitas: desain pengamat cermin desain kendali; kerangka kerja terkait: kutub diskrit stabil di dalam lingkaran satuan bidang-z</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah IIR filter (Butterworth, Chebyshev, elliptic), dibaca persis dalam pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman: filter Kalman optimal secara statistik untuk derau Gaussian. Istilah penyusunnya — IIR filter (Butterworth; chebyshev; elliptic) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam parameter penentu dan sensitivitasnya pada IIR filter (Butterworth, Chebyshev, elliptic). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: kutub diskrit stabil di dalam lingkaran satuan bidang-z. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks IIR filter (Butterworth, Chebyshev, elliptic).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada IIR filter (Butterworth, Chebyshev, elliptic), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang parameter penentu dan sensitivitasnya pada IIR filter (Butterworth, Chebyshev, elliptic) yang memuat IIR filter (Butterworth: diketahui dan ditanyakan ditulis lebih dulu, pakem gain Kalman tunak menyederhanakan implementasi diterapkan pada IIR filter (Butterworth, Chebyshev, elliptic) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada IIR filter (Butterworth diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada IIR filter (Butterworth, Chebyshev, elliptic), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam parameter penentu dan sensitivitasnya pada IIR filter (Butterworth, Chebyshev, elliptic). Ruang subbab sebelumnya ("Mekanisme IIR filter (Butterworth, Chebyshev, elliptic) langkah demi langkah") dan subbab berikutnya ("Pertanyaan terbuka terkait IIR filter (Butterworth, Chebyshev, elliptic)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme IIR filter (Butterworth, Chebyshev, elliptic) langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, IIR filter (Butterworth, Chebyshev, elliptic) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait IIR filter (Butterworth, Chebyshev, elliptic)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Kendali dan Instrumentasi, pokok ini bertumpu pada pakem dualitas: desain pengamat cermin desain kendali dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada IIR filter (Butterworth, Chebyshev, elliptic) ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (kutub diskrit stabil di dalam lingkaran satuan bidang-z); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>D. Pertanyaan terbuka terkait IIR filter (Butterworth, Chebyshev, elliptic)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan IIR filter (Butterworth, Chebyshev, elliptic) secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada IIR filter (Butterworth, Chebyshev, elliptic). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai IIR filter (Butterworth — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait IIR filter (Butterworth dalam parameter penentu dan sensitivitasnya pada IIR filter (Butterworth, Chebyshev, elliptic)</li>
    <li>Pokok chebyshev pada subbab ini</li>
    <li>Pokok elliptic) pada subbab ini</li>
    <li>Kerangka: dualitas: desain pengamat cermin desain kendali; dimensi hitung terkait: filter Kalman optimal secara statistik untuk derau Gaussian</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti IIR filter (Butterworth, Chebyshev, elliptic) sebagaimana dirumuskan pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman: filter Kalman optimal secara statistik untuk derau Gaussian. Pembaca dikenalkan pada kosakata pokoknya — IIR filter (Butterworth; chebyshev; elliptic) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di parameter penentu dan sensitivitasnya pada IIR filter (Butterworth, Chebyshev, elliptic), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur IIR filter (Butterworth, Chebyshev, elliptic) diringkas oleh pakem kelompok berikut: gain Kalman tunak menyederhanakan implementasi. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi IIR filter (Butterworth, Chebyshev, elliptic) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus IIR filter (Butterworth dari awal sampai akhir: rumusan soal, penerapan pakem pengamat Luenberger menempatkan kutub estimasi pada IIR filter (Butterworth, Chebyshev, elliptic), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data IIR filter (Butterworth yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang IIR filter (Butterworth, Chebyshev, elliptic) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam parameter penentu dan sensitivitasnya pada IIR filter (Butterworth, Chebyshev, elliptic). Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai IIR filter (Butterworth, Chebyshev, elliptic)") dan subbab berikutnya ("Sejarah singkat pemahaman tentang IIR filter (Butterworth, Chebyshev, elliptic)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai IIR filter (Butterworth, Chebyshev, elliptic)" sebagai bekal masuk; tanpa bekal itu, IIR filter (Butterworth, Chebyshev, elliptic) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang IIR filter (Butterworth, Chebyshev, elliptic)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Kendali dan Instrumentasi ditopang oleh pakem dualitas: desain pengamat cermin desain kendali; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil IIR filter (Butterworth, Chebyshev, elliptic) sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>E. Sejarah singkat pemahaman tentang IIR filter (Butterworth, Chebyshev, elliptic)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan IIR filter (Butterworth, Chebyshev, elliptic) secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada IIR filter (Butterworth, Chebyshev, elliptic). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok IIR filter (Butterworth tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang IIR filter (Butterworth dalam parameter penentu dan sensitivitasnya pada IIR filter (Butterworth, Chebyshev, elliptic)</li>
    <li>Pokok chebyshev pada subbab ini</li>
    <li>Pokok elliptic) pada subbab ini</li>
    <li>Kerangka: pengamat Luenberger menempatkan kutub estimasi; dimensi hitung terkait: gain Kalman tunak menyederhanakan implementasi</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah IIR filter (Butterworth, Chebyshev, elliptic), dibaca persis dalam pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman: filter Kalman optimal secara statistik untuk derau Gaussian. Unsur istilah yang menyusunnya (IIR filter (Butterworth; chebyshev; elliptic)) diurai lebih dulu, sebab kekeliruan pada parameter penentu dan sensitivitasnya pada IIR filter (Butterworth, Chebyshev, elliptic) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: diskritisasi penahan orde nol (ZOH) menjembatani analog-digital. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks IIR filter (Butterworth, Chebyshev, elliptic).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada IIR filter (Butterworth, Chebyshev, elliptic), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang parameter penentu dan sensitivitasnya pada IIR filter (Butterworth, Chebyshev, elliptic) yang memuat IIR filter (Butterworth: diketahui dan ditanyakan ditulis lebih dulu, pakem pengamat Luenberger menempatkan kutub estimasi diterapkan pada IIR filter (Butterworth, Chebyshev, elliptic) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada IIR filter (Butterworth diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada IIR filter (Butterworth, Chebyshev, elliptic), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini parameter penentu dan sensitivitasnya pada IIR filter (Butterworth, Chebyshev, elliptic) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait IIR filter (Butterworth, Chebyshev, elliptic)") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam IIR filter (Butterworth, Chebyshev, elliptic)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait IIR filter (Butterworth, Chebyshev, elliptic)" sebagai bekal masuk; tanpa bekal itu, IIR filter (Butterworth, Chebyshev, elliptic) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam IIR filter (Butterworth, Chebyshev, elliptic)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Kendali dan Instrumentasi, pokok ini bertumpu pada pakem dualitas: desain pengamat cermin desain kendali dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>F. Perbandingan dengan pendekatan lain dalam IIR filter (Butterworth, Chebyshev, elliptic)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan IIR filter (Butterworth, Chebyshev, elliptic) secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada IIR filter (Butterworth, Chebyshev, elliptic). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai IIR filter (Butterworth — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam IIR filter (Butterworth dalam parameter penentu dan sensitivitasnya pada IIR filter (Butterworth, Chebyshev, elliptic)</li>
    <li>Pokok chebyshev pada subbab ini</li>
    <li>Pokok elliptic) pada subbab ini</li>
    <li>Kerangka: dualitas: desain pengamat cermin desain kendali; dimensi hitung terkait: diskritisasi penahan orde nol (ZOH) menjembatani analog-digital</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: IIR filter (Butterworth, Chebyshev, elliptic) dipahami mengikuti pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman — filter Kalman optimal secara statistik untuk derau Gaussian. Pembaca dikenalkan pada kosakata pokoknya — IIR filter (Butterworth; chebyshev; elliptic) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di parameter penentu dan sensitivitasnya pada IIR filter (Butterworth, Chebyshev, elliptic), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada IIR filter (Butterworth, Chebyshev, elliptic) bertumpu pada pakem kelompok ini: pengamat Luenberger menempatkan kutub estimasi. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal IIR filter (Butterworth, Chebyshev, elliptic) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi parameter penentu dan sensitivitasnya pada IIR filter (Butterworth, Chebyshev, elliptic) diambil kasus yang memuat IIR filter (Butterworth, lalu IIR filter (Butterworth, Chebyshev, elliptic) dikerjakan mengikuti pakem kutub diskrit stabil di dalam lingkaran satuan bidang-z sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data IIR filter (Butterworth dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga IIR filter (Butterworth, Chebyshev, elliptic) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam parameter penentu dan sensitivitasnya pada IIR filter (Butterworth, Chebyshev, elliptic). Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang IIR filter (Butterworth, Chebyshev, elliptic)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang IIR filter (Butterworth, Chebyshev, elliptic)" sebagai bekal masuk; tanpa bekal itu, IIR filter (Butterworth, Chebyshev, elliptic) kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal parameter penentu dan sensitivitasnya pada IIR filter (Butterworth, Chebyshev, elliptic) untuk dipakai pada bab berikutnya, "Parameter penentu dan sensitivitasnya pada FIR filter (moving average, window method)". Dalam susunan cabang Sistem Kendali dan Instrumentasi, subbab ini menempati simpul yang menghubungkan parameter penentu dan sensitivitasnya pada IIR filter (Butterworth, Chebyshev, elliptic) dengan pakem dualitas: desain pengamat cermin desain kendali; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 4: Parameter penentu dan sensitivitasnya pada FIR filter (moving average, window method)</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Filter Digital FIR dan IIR: Desain dan Implementasi" (Bidang Kelistrikan, cabang Sistem Kendali dan Instrumentasi, kelompok Kendali Digital, Estimasi, dan Filter Kalman). Isi bab bergerak melalui besaran penentu dan hubungan dasar FIR filter (moving average, window method); Penerapan FIR filter (moving average, window method) pada kasus nyata; Salah tafsir yang lazim mengenai FIR filter (moving average, window method); Pertanyaan terbuka terkait FIR filter (moving average, window method). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan parameter penentu dan sensitivitasnya pada FIR filter (moving average, window method) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar FIR filter (moving average, window method)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan FIR filter (moving average, window method) secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada FIR filter (moving average, window method). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok FIR filter (moving average tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam parameter penentu dan sensitivitasnya pada FIR filter (moving average, window method)</li>
    <li>Pokok hubungan dasar FIR filter (moving average pada subbab ini</li>
    <li>Pokok window method) pada subbab ini</li>
    <li>Kerangka: pengamat Luenberger menempatkan kutub estimasi; dimensi hitung terkait: gain Kalman tunak menyederhanakan implementasi</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti FIR filter (moving average, window method) sebagaimana dirumuskan pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman: filter Kalman optimal secara statistik untuk derau Gaussian. Pembaca dikenalkan pada kosakata pokoknya — FIR filter (moving average; window method) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di parameter penentu dan sensitivitasnya pada FIR filter (moving average, window method), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur FIR filter (moving average, window method) diringkas oleh pakem kelompok berikut: pengamat Luenberger menempatkan kutub estimasi. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi FIR filter (moving average, window method) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus FIR filter (moving average dari awal sampai akhir: rumusan soal, penerapan pakem diskritisasi penahan orde nol (ZOH) menjembatani analog-digital pada FIR filter (moving average, window method), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data FIR filter (moving average yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang FIR filter (moving average, window method) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam parameter penentu dan sensitivitasnya pada FIR filter (moving average, window method). Ruang subbab berikutnya ("Penerapan FIR filter (moving average, window method) pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, FIR filter (moving average, window method) meletakkan bekal bagi seluruh rangkaian parameter penentu dan sensitivitasnya pada FIR filter (moving average, window method). Ke depan, hasilnya diteruskan ke "Penerapan FIR filter (moving average, window method) pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Kendali dan Instrumentasi ditopang oleh pakem gain Kalman tunak menyederhanakan implementasi; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil FIR filter (moving average, window method) sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada FIR filter (moving average, window method) rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam parameter penentu dan sensitivitasnya pada FIR filter (moving average, window method). Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem pengamat Luenberger menempatkan kutub estimasi, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>B. Penerapan FIR filter (moving average, window method) pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan FIR filter (moving average, window method) secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada FIR filter (moving average, window method). Pada akhir subbab, pembaca sanggup membedakan FIR filter (moving average dari window method) dan memilih pendekatan yang tepat untuk masing-masing di dalam parameter penentu dan sensitivitasnya pada FIR filter (moving average, window method).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan FIR filter (moving average dalam parameter penentu dan sensitivitasnya pada FIR filter (moving average, window method)</li>
    <li>Pokok window method) pada kasus nyata pada subbab ini</li>
    <li>Kerangka: pengamat Luenberger menempatkan kutub estimasi; kerangka kerja terkait: filter Kalman optimal secara statistik untuk derau Gaussian</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah FIR filter (moving average, window method), dibaca persis dalam pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman: filter Kalman optimal secara statistik untuk derau Gaussian. Pembaca dikenalkan pada kosakata pokoknya — FIR filter (moving average; window method) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di parameter penentu dan sensitivitasnya pada FIR filter (moving average, window method), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: kutub diskrit stabil di dalam lingkaran satuan bidang-z. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks FIR filter (moving average, window method).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada FIR filter (moving average, window method), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang parameter penentu dan sensitivitasnya pada FIR filter (moving average, window method) yang memuat FIR filter (moving average: diketahui dan ditanyakan ditulis lebih dulu, pakem gain Kalman tunak menyederhanakan implementasi diterapkan pada FIR filter (moving average, window method) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada FIR filter (moving average diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada FIR filter (moving average, window method), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam parameter penentu dan sensitivitasnya pada FIR filter (moving average, window method). Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar FIR filter (moving average, window method)") dan subbab berikutnya ("Salah tafsir yang lazim mengenai FIR filter (moving average, window method)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar FIR filter (moving average, window method)" sebagai bekal masuk; tanpa bekal itu, FIR filter (moving average, window method) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai FIR filter (moving average, window method)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Kendali dan Instrumentasi, pokok ini bertumpu pada pakem dualitas: desain pengamat cermin desain kendali dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada FIR filter (moving average, window method) ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (kutub diskrit stabil di dalam lingkaran satuan bidang-z); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>C. Salah tafsir yang lazim mengenai FIR filter (moving average, window method)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan FIR filter (moving average, window method) secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada FIR filter (moving average, window method). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok FIR filter (moving average tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai FIR filter (moving average dalam parameter penentu dan sensitivitasnya pada FIR filter (moving average, window method)</li>
    <li>Pokok window method) pada subbab ini</li>
    <li>Kerangka: gain Kalman tunak menyederhanakan implementasi; kerangka kerja terkait: diskritisasi penahan orde nol (ZOH) menjembatani analog-digital</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah FIR filter (moving average, window method), dibaca persis dalam pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman: filter Kalman optimal secara statistik untuk derau Gaussian. Unsur istilah yang menyusunnya (FIR filter (moving average; window method)) diurai lebih dulu, sebab kekeliruan pada parameter penentu dan sensitivitasnya pada FIR filter (moving average, window method) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: dualitas: desain pengamat cermin desain kendali. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks FIR filter (moving average, window method).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada FIR filter (moving average, window method), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang parameter penentu dan sensitivitasnya pada FIR filter (moving average, window method) yang memuat FIR filter (moving average: diketahui dan ditanyakan ditulis lebih dulu, pakem diskritisasi penahan orde nol (ZOH) menjembatani analog-digital diterapkan pada FIR filter (moving average, window method) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada FIR filter (moving average diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada FIR filter (moving average, window method), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini parameter penentu dan sensitivitasnya pada FIR filter (moving average, window method) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Penerapan FIR filter (moving average, window method) pada kasus nyata") dan subbab berikutnya ("Pertanyaan terbuka terkait FIR filter (moving average, window method)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan FIR filter (moving average, window method) pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, FIR filter (moving average, window method) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait FIR filter (moving average, window method)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Kendali dan Instrumentasi, pokok ini bertumpu pada pakem pengamat Luenberger menempatkan kutub estimasi dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada FIR filter (moving average, window method) ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (dualitas: desain pengamat cermin desain kendali); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>D. Pertanyaan terbuka terkait FIR filter (moving average, window method)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan FIR filter (moving average, window method) secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada FIR filter (moving average, window method). Pada akhir subbab, pembaca sanggup membedakan FIR filter (moving average dari window method) dan memilih pendekatan yang tepat untuk masing-masing di dalam parameter penentu dan sensitivitasnya pada FIR filter (moving average, window method).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait FIR filter (moving average dalam parameter penentu dan sensitivitasnya pada FIR filter (moving average, window method)</li>
    <li>Pokok window method) pada subbab ini</li>
    <li>Kerangka: diskritisasi penahan orde nol (ZOH) menjembatani analog-digital; kerangka kerja terkait: dualitas: desain pengamat cermin desain kendali</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: FIR filter (moving average, window method) dipahami mengikuti pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman — filter Kalman optimal secara statistik untuk derau Gaussian. Pembaca dikenalkan pada kosakata pokoknya — FIR filter (moving average; window method) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di parameter penentu dan sensitivitasnya pada FIR filter (moving average, window method), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada FIR filter (moving average, window method) bertumpu pada pakem kelompok ini: gain Kalman tunak menyederhanakan implementasi. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal FIR filter (moving average, window method) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi parameter penentu dan sensitivitasnya pada FIR filter (moving average, window method) diambil kasus yang memuat FIR filter (moving average, lalu FIR filter (moving average, window method) dikerjakan mengikuti pakem pengamat Luenberger menempatkan kutub estimasi sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data FIR filter (moving average dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga FIR filter (moving average, window method) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam parameter penentu dan sensitivitasnya pada FIR filter (moving average, window method). Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai FIR filter (moving average, window method)") dan subbab berikutnya ("Sejarah singkat pemahaman tentang FIR filter (moving average, window method)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai FIR filter (moving average, window method)" sebagai bekal masuk; tanpa bekal itu, FIR filter (moving average, window method) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang FIR filter (moving average, window method)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Kendali dan Instrumentasi, subbab ini menempati simpul yang menghubungkan parameter penentu dan sensitivitasnya pada FIR filter (moving average, window method) dengan pakem diskritisasi penahan orde nol (ZOH) menjembatani analog-digital; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>E. Sejarah singkat pemahaman tentang FIR filter (moving average, window method)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan FIR filter (moving average, window method) secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada FIR filter (moving average, window method). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil FIR filter (moving average dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang FIR filter (moving average dalam parameter penentu dan sensitivitasnya pada FIR filter (moving average, window method)</li>
    <li>Pokok window method) pada subbab ini</li>
    <li>Kerangka: diskritisasi penahan orde nol (ZOH) menjembatani analog-digital; dimensi hitung terkait: gain Kalman tunak menyederhanakan implementasi</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah FIR filter (moving average, window method), dibaca persis dalam pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman: filter Kalman optimal secara statistik untuk derau Gaussian. Istilah penyusunnya — FIR filter (moving average; window method) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam parameter penentu dan sensitivitasnya pada FIR filter (moving average, window method). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: kutub diskrit stabil di dalam lingkaran satuan bidang-z. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks FIR filter (moving average, window method).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada FIR filter (moving average, window method), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang parameter penentu dan sensitivitasnya pada FIR filter (moving average, window method) yang memuat FIR filter (moving average: diketahui dan ditanyakan ditulis lebih dulu, pakem pengamat Luenberger menempatkan kutub estimasi diterapkan pada FIR filter (moving average, window method) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada FIR filter (moving average diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada FIR filter (moving average, window method), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam parameter penentu dan sensitivitasnya pada FIR filter (moving average, window method). Ruang subbab sebelumnya ("Pertanyaan terbuka terkait FIR filter (moving average, window method)") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam FIR filter (moving average, window method)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait FIR filter (moving average, window method)" sebagai bekal masuk; tanpa bekal itu, FIR filter (moving average, window method) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam FIR filter (moving average, window method)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Kendali dan Instrumentasi, pokok ini bertumpu pada pakem gain Kalman tunak menyederhanakan implementasi dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>F. Perbandingan dengan pendekatan lain dalam FIR filter (moving average, window method)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan FIR filter (moving average, window method) secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada FIR filter (moving average, window method). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok FIR filter (moving average tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam FIR filter (moving average dalam parameter penentu dan sensitivitasnya pada FIR filter (moving average, window method)</li>
    <li>Pokok window method) pada subbab ini</li>
    <li>Kerangka: dualitas: desain pengamat cermin desain kendali; dimensi hitung terkait: kutub diskrit stabil di dalam lingkaran satuan bidang-z</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah FIR filter (moving average, window method), dibaca persis dalam pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman: filter Kalman optimal secara statistik untuk derau Gaussian. Pembaca dikenalkan pada kosakata pokoknya — FIR filter (moving average; window method) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di parameter penentu dan sensitivitasnya pada FIR filter (moving average, window method), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: diskritisasi penahan orde nol (ZOH) menjembatani analog-digital. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks FIR filter (moving average, window method).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada FIR filter (moving average, window method), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang parameter penentu dan sensitivitasnya pada FIR filter (moving average, window method) yang memuat FIR filter (moving average: diketahui dan ditanyakan ditulis lebih dulu, pakem dualitas: desain pengamat cermin desain kendali diterapkan pada FIR filter (moving average, window method) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada FIR filter (moving average diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada FIR filter (moving average, window method), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam parameter penentu dan sensitivitasnya pada FIR filter (moving average, window method). Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang FIR filter (moving average, window method)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang FIR filter (moving average, window method)" sebagai bekal masuk; tanpa bekal itu, FIR filter (moving average, window method) kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal parameter penentu dan sensitivitasnya pada FIR filter (moving average, window method) untuk dipakai pada bab berikutnya, "Pertanyaan terbuka seputar IIR filter (Butterworth, Chebyshev, elliptic)". Pada peta cabang Sistem Kendali dan Instrumentasi, pokok ini bertumpu pada pakem pengamat Luenberger menempatkan kutub estimasi dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 5: Pertanyaan terbuka seputar IIR filter (Butterworth, Chebyshev, elliptic)</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Filter Digital FIR dan IIR: Desain dan Implementasi" (Bidang Kelistrikan, cabang Sistem Kendali dan Instrumentasi, kelompok Kendali Digital, Estimasi, dan Filter Kalman). Isi bab bergerak melalui mekanisme IIR filter (Butterworth, Chebyshev, elliptic) langkah demi langkah; Bukti, data, dan contoh pendukung IIR filter (Butterworth, Chebyshev, elliptic); Batas keabsahan dan kegagalan model IIR filter (Butterworth, Chebyshev, elliptic); Perbandingan dengan pendekatan lain dalam IIR filter (Butterworth, Chebyshev, elliptic). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan pertanyaan terbuka seputar IIR filter (Butterworth, Chebyshev, elliptic) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Mekanisme IIR filter (Butterworth, Chebyshev, elliptic) langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan IIR filter (Butterworth, Chebyshev, elliptic) secara tepat dalam rangkaian pertanyaan terbuka seputar IIR filter (Butterworth, Chebyshev, elliptic). Pada akhir subbab, pembaca sanggup membedakan IIR filter (Butterworth dari chebyshev dan memilih pendekatan yang tepat untuk masing-masing di dalam pertanyaan terbuka seputar IIR filter (Butterworth, Chebyshev, elliptic).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme IIR filter (Butterworth dalam pertanyaan terbuka seputar IIR filter (Butterworth, Chebyshev, elliptic)</li>
    <li>Pokok chebyshev pada subbab ini</li>
    <li>Pokok elliptic) langkah demi langkah pada subbab ini</li>
    <li>Kerangka: filter Kalman optimal secara statistik untuk derau Gaussian; kerangka kerja terkait: pengamat Luenberger menempatkan kutub estimasi</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti IIR filter (Butterworth, Chebyshev, elliptic) sebagaimana dirumuskan pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman: filter Kalman optimal secara statistik untuk derau Gaussian. Istilah penyusunnya — IIR filter (Butterworth; chebyshev; elliptic) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam pertanyaan terbuka seputar IIR filter (Butterworth, Chebyshev, elliptic). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur IIR filter (Butterworth, Chebyshev, elliptic) diringkas oleh pakem kelompok berikut: kutub diskrit stabil di dalam lingkaran satuan bidang-z. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi IIR filter (Butterworth, Chebyshev, elliptic) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus IIR filter (Butterworth dari awal sampai akhir: rumusan soal, penerapan pakem diskritisasi penahan orde nol (ZOH) menjembatani analog-digital pada IIR filter (Butterworth, Chebyshev, elliptic), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data IIR filter (Butterworth yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang IIR filter (Butterworth, Chebyshev, elliptic) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pertanyaan terbuka seputar IIR filter (Butterworth, Chebyshev, elliptic). Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung IIR filter (Butterworth, Chebyshev, elliptic)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, IIR filter (Butterworth, Chebyshev, elliptic) meletakkan bekal bagi seluruh rangkaian pertanyaan terbuka seputar IIR filter (Butterworth, Chebyshev, elliptic). Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung IIR filter (Butterworth, Chebyshev, elliptic)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Kendali dan Instrumentasi ditopang oleh pakem gain Kalman tunak menyederhanakan implementasi; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil IIR filter (Butterworth, Chebyshev, elliptic) sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada IIR filter (Butterworth, Chebyshev, elliptic) rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam pertanyaan terbuka seputar IIR filter (Butterworth, Chebyshev, elliptic). Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem kutub diskrit stabil di dalam lingkaran satuan bidang-z, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung IIR filter (Butterworth, Chebyshev, elliptic)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan IIR filter (Butterworth, Chebyshev, elliptic) secara tepat dalam rangkaian pertanyaan terbuka seputar IIR filter (Butterworth, Chebyshev, elliptic). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil IIR filter (Butterworth dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam pertanyaan terbuka seputar IIR filter (Butterworth, Chebyshev, elliptic)</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung IIR filter (Butterworth pada subbab ini</li>
    <li>Kerangka: filter Kalman optimal secara statistik untuk derau Gaussian; dimensi hitung terkait: kutub diskrit stabil di dalam lingkaran satuan bidang-z</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti IIR filter (Butterworth, Chebyshev, elliptic) sebagaimana dirumuskan pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman: filter Kalman optimal secara statistik untuk derau Gaussian. Istilah penyusunnya — IIR filter (Butterworth; chebyshev; elliptic) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam pertanyaan terbuka seputar IIR filter (Butterworth, Chebyshev, elliptic). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur IIR filter (Butterworth, Chebyshev, elliptic) diringkas oleh pakem kelompok berikut: dualitas: desain pengamat cermin desain kendali. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi IIR filter (Butterworth, Chebyshev, elliptic) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus IIR filter (Butterworth dari awal sampai akhir: rumusan soal, penerapan pakem diskritisasi penahan orde nol (ZOH) menjembatani analog-digital pada IIR filter (Butterworth, Chebyshev, elliptic), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data IIR filter (Butterworth yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang IIR filter (Butterworth, Chebyshev, elliptic) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pertanyaan terbuka seputar IIR filter (Butterworth, Chebyshev, elliptic). Ruang subbab sebelumnya ("Mekanisme IIR filter (Butterworth, Chebyshev, elliptic) langkah demi langkah") dan subbab berikutnya ("Batas keabsahan dan kegagalan model IIR filter (Butterworth, Chebyshev, elliptic)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme IIR filter (Butterworth, Chebyshev, elliptic) langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, IIR filter (Butterworth, Chebyshev, elliptic) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model IIR filter (Butterworth, Chebyshev, elliptic)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Kendali dan Instrumentasi ditopang oleh pakem kutub diskrit stabil di dalam lingkaran satuan bidang-z; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil IIR filter (Butterworth, Chebyshev, elliptic) sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>C. Batas keabsahan dan kegagalan model IIR filter (Butterworth, Chebyshev, elliptic)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan IIR filter (Butterworth, Chebyshev, elliptic) secara tepat dalam rangkaian pertanyaan terbuka seputar IIR filter (Butterworth, Chebyshev, elliptic). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai IIR filter (Butterworth — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam pertanyaan terbuka seputar IIR filter (Butterworth, Chebyshev, elliptic)</li>
    <li>Pokok kegagalan model IIR filter (Butterworth pada subbab ini</li>
    <li>Pokok chebyshev pada subbab ini</li>
    <li>Kerangka: pengamat Luenberger menempatkan kutub estimasi; dimensi hitung terkait: kutub diskrit stabil di dalam lingkaran satuan bidang-z</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: IIR filter (Butterworth, Chebyshev, elliptic) dipahami mengikuti pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman — filter Kalman optimal secara statistik untuk derau Gaussian. Istilah penyusunnya — IIR filter (Butterworth; chebyshev; elliptic) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam pertanyaan terbuka seputar IIR filter (Butterworth, Chebyshev, elliptic). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada IIR filter (Butterworth, Chebyshev, elliptic) bertumpu pada pakem kelompok ini: gain Kalman tunak menyederhanakan implementasi. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal IIR filter (Butterworth, Chebyshev, elliptic) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi pertanyaan terbuka seputar IIR filter (Butterworth, Chebyshev, elliptic) diambil kasus yang memuat IIR filter (Butterworth, lalu IIR filter (Butterworth, Chebyshev, elliptic) dikerjakan mengikuti pakem diskritisasi penahan orde nol (ZOH) menjembatani analog-digital sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data IIR filter (Butterworth dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga IIR filter (Butterworth, Chebyshev, elliptic) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pertanyaan terbuka seputar IIR filter (Butterworth, Chebyshev, elliptic). Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung IIR filter (Butterworth, Chebyshev, elliptic)") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam IIR filter (Butterworth, Chebyshev, elliptic)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung IIR filter (Butterworth, Chebyshev, elliptic)" sebagai bekal masuk; tanpa bekal itu, IIR filter (Butterworth, Chebyshev, elliptic) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam IIR filter (Butterworth, Chebyshev, elliptic)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Kendali dan Instrumentasi, subbab ini menempati simpul yang menghubungkan pertanyaan terbuka seputar IIR filter (Butterworth, Chebyshev, elliptic) dengan pakem dualitas: desain pengamat cermin desain kendali; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>D. Perbandingan dengan pendekatan lain dalam IIR filter (Butterworth, Chebyshev, elliptic)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan IIR filter (Butterworth, Chebyshev, elliptic) secara tepat dalam rangkaian pertanyaan terbuka seputar IIR filter (Butterworth, Chebyshev, elliptic). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok IIR filter (Butterworth tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam IIR filter (Butterworth dalam pertanyaan terbuka seputar IIR filter (Butterworth, Chebyshev, elliptic)</li>
    <li>Pokok chebyshev pada subbab ini</li>
    <li>Pokok elliptic) pada subbab ini</li>
    <li>Kerangka: pengamat Luenberger menempatkan kutub estimasi; kerangka kerja terkait: gain Kalman tunak menyederhanakan implementasi</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah IIR filter (Butterworth, Chebyshev, elliptic), dibaca persis dalam pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman: filter Kalman optimal secara statistik untuk derau Gaussian. Unsur istilah yang menyusunnya (IIR filter (Butterworth; chebyshev; elliptic)) diurai lebih dulu, sebab kekeliruan pada pertanyaan terbuka seputar IIR filter (Butterworth, Chebyshev, elliptic) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: diskritisasi penahan orde nol (ZOH) menjembatani analog-digital. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks IIR filter (Butterworth, Chebyshev, elliptic).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada IIR filter (Butterworth, Chebyshev, elliptic), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang pertanyaan terbuka seputar IIR filter (Butterworth, Chebyshev, elliptic) yang memuat IIR filter (Butterworth: diketahui dan ditanyakan ditulis lebih dulu, pakem kutub diskrit stabil di dalam lingkaran satuan bidang-z diterapkan pada IIR filter (Butterworth, Chebyshev, elliptic) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada IIR filter (Butterworth diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada IIR filter (Butterworth, Chebyshev, elliptic), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini pertanyaan terbuka seputar IIR filter (Butterworth, Chebyshev, elliptic) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model IIR filter (Butterworth, Chebyshev, elliptic)") dan subbab berikutnya ("Sintesis sementara mengenai IIR filter (Butterworth, Chebyshev, elliptic)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model IIR filter (Butterworth, Chebyshev, elliptic)" sebagai bekal masuk; tanpa bekal itu, IIR filter (Butterworth, Chebyshev, elliptic) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai IIR filter (Butterworth, Chebyshev, elliptic)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Kendali dan Instrumentasi, pokok ini bertumpu pada pakem gain Kalman tunak menyederhanakan implementasi dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>E. Sintesis sementara mengenai IIR filter (Butterworth, Chebyshev, elliptic)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan IIR filter (Butterworth, Chebyshev, elliptic) secara tepat dalam rangkaian pertanyaan terbuka seputar IIR filter (Butterworth, Chebyshev, elliptic). Pada akhir subbab, pembaca sanggup membedakan IIR filter (Butterworth dari chebyshev dan memilih pendekatan yang tepat untuk masing-masing di dalam pertanyaan terbuka seputar IIR filter (Butterworth, Chebyshev, elliptic).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai IIR filter (Butterworth dalam pertanyaan terbuka seputar IIR filter (Butterworth, Chebyshev, elliptic)</li>
    <li>Pokok chebyshev pada subbab ini</li>
    <li>Pokok elliptic) pada subbab ini</li>
    <li>Kerangka: pengamat Luenberger menempatkan kutub estimasi; dimensi hitung terkait: gain Kalman tunak menyederhanakan implementasi</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: IIR filter (Butterworth, Chebyshev, elliptic) dipahami mengikuti pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman — filter Kalman optimal secara statistik untuk derau Gaussian. Istilah penyusunnya — IIR filter (Butterworth; chebyshev; elliptic) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam pertanyaan terbuka seputar IIR filter (Butterworth, Chebyshev, elliptic). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada IIR filter (Butterworth, Chebyshev, elliptic) bertumpu pada pakem kelompok ini: dualitas: desain pengamat cermin desain kendali. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal IIR filter (Butterworth, Chebyshev, elliptic) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi pertanyaan terbuka seputar IIR filter (Butterworth, Chebyshev, elliptic) diambil kasus yang memuat IIR filter (Butterworth, lalu IIR filter (Butterworth, Chebyshev, elliptic) dikerjakan mengikuti pakem diskritisasi penahan orde nol (ZOH) menjembatani analog-digital sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data IIR filter (Butterworth dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga IIR filter (Butterworth, Chebyshev, elliptic) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pertanyaan terbuka seputar IIR filter (Butterworth, Chebyshev, elliptic). Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam IIR filter (Butterworth, Chebyshev, elliptic)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Perbandingan dengan pendekatan lain dalam IIR filter (Butterworth, Chebyshev, elliptic)" sebagai bekal masuk; tanpa bekal itu, IIR filter (Butterworth, Chebyshev, elliptic) kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal pertanyaan terbuka seputar IIR filter (Butterworth, Chebyshev, elliptic) untuk dipakai pada bab berikutnya, "Model teoretis untuk bilinear transform". Dalam susunan cabang Sistem Kendali dan Instrumentasi, subbab ini menempati simpul yang menghubungkan pertanyaan terbuka seputar IIR filter (Butterworth, Chebyshev, elliptic) dengan pakem gain Kalman tunak menyederhanakan implementasi; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 6: Model teoretis untuk bilinear transform</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Filter Digital FIR dan IIR: Desain dan Implementasi" (Bidang Kelistrikan, cabang Sistem Kendali dan Instrumentasi, kelompok Kendali Digital, Estimasi, dan Filter Kalman). Isi bab bergerak melalui pengertian bilinear transform dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar bilinear transform; Penerapan bilinear transform pada kasus nyata; Salah tafsir yang lazim mengenai bilinear transform. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan model teoretis untuk bilinear transform sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian bilinear transform dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan bilinear transform secara tepat dalam rangkaian model teoretis untuk bilinear transform. Pada akhir subbab, pembaca sanggup membedakan bilinear transform dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam model teoretis untuk bilinear transform.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian bilinear transform dalam model teoretis untuk bilinear transform</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: diskritisasi penahan orde nol (ZOH) menjembatani analog-digital; dimensi hitung terkait: filter Kalman optimal secara statistik untuk derau Gaussian</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti bilinear transform sebagaimana dirumuskan pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman: dualitas: desain pengamat cermin desain kendali. Unsur istilah yang menyusunnya (bilinear transform) diurai lebih dulu, sebab kekeliruan pada model teoretis untuk bilinear transform umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur bilinear transform diringkas oleh pakem kelompok berikut: filter Kalman optimal secara statistik untuk derau Gaussian. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi bilinear transform pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus bilinear transform dari awal sampai akhir: rumusan soal, penerapan pakem pengamat Luenberger menempatkan kutub estimasi pada bilinear transform, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data bilinear transform yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang bilinear transform dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini model teoretis untuk bilinear transform dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar bilinear transform") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, bilinear transform meletakkan bekal bagi seluruh rangkaian model teoretis untuk bilinear transform. Ke depan, hasilnya diteruskan ke "Besaran penentu dan hubungan dasar bilinear transform", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Kendali dan Instrumentasi ditopang oleh pakem diskritisasi penahan orde nol (ZOH) menjembatani analog-digital; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil bilinear transform sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar bilinear transform</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan bilinear transform secara tepat dalam rangkaian model teoretis untuk bilinear transform. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai bilinear transform — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam model teoretis untuk bilinear transform</li>
    <li>Pokok hubungan dasar bilinear transform pada subbab ini</li>
    <li>Kerangka: kutub diskrit stabil di dalam lingkaran satuan bidang-z; kerangka kerja terkait: gain Kalman tunak menyederhanakan implementasi</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: bilinear transform dipahami mengikuti pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman — pengamat Luenberger menempatkan kutub estimasi. Pembaca dikenalkan pada kosakata pokoknya — bilinear transform — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di model teoretis untuk bilinear transform, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada bilinear transform bertumpu pada pakem kelompok ini: kutub diskrit stabil di dalam lingkaran satuan bidang-z. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal bilinear transform dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi model teoretis untuk bilinear transform diambil kasus yang memuat bilinear transform, lalu bilinear transform dikerjakan mengikuti pakem diskritisasi penahan orde nol (ZOH) menjembatani analog-digital sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data bilinear transform dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga bilinear transform harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam model teoretis untuk bilinear transform. Ruang subbab sebelumnya ("Pengertian bilinear transform dan kedudukannya dalam bab ini") dan subbab berikutnya ("Penerapan bilinear transform pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian bilinear transform dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, bilinear transform kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan bilinear transform pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Kendali dan Instrumentasi, subbab ini menempati simpul yang menghubungkan model teoretis untuk bilinear transform dengan pakem filter Kalman optimal secara statistik untuk derau Gaussian; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada bilinear transform, kekeliruan khas pembaca adalah tertukar antara bilinear transform dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>C. Penerapan bilinear transform pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan bilinear transform secara tepat dalam rangkaian model teoretis untuk bilinear transform. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok bilinear transform tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan bilinear transform pada kasus nyata dalam model teoretis untuk bilinear transform</li>
    <li>Kerangka: diskritisasi penahan orde nol (ZOH) menjembatani analog-digital; dimensi hitung terkait: filter Kalman optimal secara statistik untuk derau Gaussian</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah bilinear transform, dibaca persis dalam pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman: pengamat Luenberger menempatkan kutub estimasi. Unsur istilah yang menyusunnya (bilinear transform) diurai lebih dulu, sebab kekeliruan pada model teoretis untuk bilinear transform umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: kutub diskrit stabil di dalam lingkaran satuan bidang-z. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks bilinear transform.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada bilinear transform, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang model teoretis untuk bilinear transform yang memuat bilinear transform: diketahui dan ditanyakan ditulis lebih dulu, pakem gain Kalman tunak menyederhanakan implementasi diterapkan pada bilinear transform baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada bilinear transform diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada bilinear transform, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini model teoretis untuk bilinear transform dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar bilinear transform") dan subbab berikutnya ("Salah tafsir yang lazim mengenai bilinear transform") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar bilinear transform" sebagai bekal masuk; tanpa bekal itu, bilinear transform kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai bilinear transform", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Kendali dan Instrumentasi, pokok ini bertumpu pada pakem filter Kalman optimal secara statistik untuk derau Gaussian dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada bilinear transform ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (kutub diskrit stabil di dalam lingkaran satuan bidang-z); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>D. Salah tafsir yang lazim mengenai bilinear transform</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan bilinear transform secara tepat dalam rangkaian model teoretis untuk bilinear transform. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok bilinear transform tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai bilinear transform dalam model teoretis untuk bilinear transform</li>
    <li>Kerangka: diskritisasi penahan orde nol (ZOH) menjembatani analog-digital; kerangka kerja terkait: gain Kalman tunak menyederhanakan implementasi</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: bilinear transform dipahami mengikuti pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman — diskritisasi penahan orde nol (ZOH) menjembatani analog-digital. Pembaca dikenalkan pada kosakata pokoknya — bilinear transform — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di model teoretis untuk bilinear transform, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada bilinear transform bertumpu pada pakem kelompok ini: gain Kalman tunak menyederhanakan implementasi. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal bilinear transform dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi model teoretis untuk bilinear transform diambil kasus yang memuat bilinear transform, lalu bilinear transform dikerjakan mengikuti pakem dualitas: desain pengamat cermin desain kendali sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data bilinear transform dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga bilinear transform harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini model teoretis untuk bilinear transform dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Penerapan bilinear transform pada kasus nyata") dan subbab berikutnya ("Sejarah singkat pemahaman tentang bilinear transform") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan bilinear transform pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, bilinear transform kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang bilinear transform", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Kendali dan Instrumentasi, subbab ini menempati simpul yang menghubungkan model teoretis untuk bilinear transform dengan pakem pengamat Luenberger menempatkan kutub estimasi; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada bilinear transform, kekeliruan khas pembaca adalah tertukar antara bilinear transform dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>E. Sejarah singkat pemahaman tentang bilinear transform</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan bilinear transform secara tepat dalam rangkaian model teoretis untuk bilinear transform. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai bilinear transform — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang bilinear transform dalam model teoretis untuk bilinear transform</li>
    <li>Kerangka: pengamat Luenberger menempatkan kutub estimasi; dimensi hitung terkait: filter Kalman optimal secara statistik untuk derau Gaussian</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: bilinear transform dipahami mengikuti pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman — pengamat Luenberger menempatkan kutub estimasi. Pembaca dikenalkan pada kosakata pokoknya — bilinear transform — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di model teoretis untuk bilinear transform, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada bilinear transform bertumpu pada pakem kelompok ini: diskritisasi penahan orde nol (ZOH) menjembatani analog-digital. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal bilinear transform dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi model teoretis untuk bilinear transform diambil kasus yang memuat bilinear transform, lalu bilinear transform dikerjakan mengikuti pakem dualitas: desain pengamat cermin desain kendali sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data bilinear transform dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga bilinear transform harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini model teoretis untuk bilinear transform dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai bilinear transform") dan subbab berikutnya ("Sintesis sementara mengenai bilinear transform") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai bilinear transform" sebagai bekal masuk; tanpa bekal itu, bilinear transform kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai bilinear transform", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Kendali dan Instrumentasi, subbab ini menempati simpul yang menghubungkan model teoretis untuk bilinear transform dengan pakem gain Kalman tunak menyederhanakan implementasi; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>F. Sintesis sementara mengenai bilinear transform</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan bilinear transform secara tepat dalam rangkaian model teoretis untuk bilinear transform. Pada akhir subbab, pembaca sanggup membedakan bilinear transform dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam model teoretis untuk bilinear transform.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai bilinear transform dalam model teoretis untuk bilinear transform</li>
    <li>Kerangka: diskritisasi penahan orde nol (ZOH) menjembatani analog-digital; kerangka kerja terkait: gain Kalman tunak menyederhanakan implementasi</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: bilinear transform dipahami mengikuti pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman — pengamat Luenberger menempatkan kutub estimasi. Unsur istilah yang menyusunnya (bilinear transform) diurai lebih dulu, sebab kekeliruan pada model teoretis untuk bilinear transform umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada bilinear transform bertumpu pada pakem kelompok ini: dualitas: desain pengamat cermin desain kendali. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal bilinear transform dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi model teoretis untuk bilinear transform diambil kasus yang memuat bilinear transform, lalu bilinear transform dikerjakan mengikuti pakem kutub diskrit stabil di dalam lingkaran satuan bidang-z sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data bilinear transform dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga bilinear transform harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam model teoretis untuk bilinear transform. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang bilinear transform") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang bilinear transform" sebagai bekal masuk; tanpa bekal itu, bilinear transform kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal model teoretis untuk bilinear transform untuk dipakai pada bab berikutnya, "Contoh penerapan gagasan bilinear transform". Dalam susunan cabang Sistem Kendali dan Instrumentasi, subbab ini menempati simpul yang menghubungkan model teoretis untuk bilinear transform dengan pakem filter Kalman optimal secara statistik untuk derau Gaussian; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 7: Contoh penerapan gagasan bilinear transform</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Filter Digital FIR dan IIR: Desain dan Implementasi" (Bidang Kelistrikan, cabang Sistem Kendali dan Instrumentasi, kelompok Kendali Digital, Estimasi, dan Filter Kalman). Isi bab bergerak melalui pengertian bilinear transform dan kedudukannya dalam bab ini; Mekanisme bilinear transform langkah demi langkah; Penerapan bilinear transform pada kasus nyata; Batas keabsahan dan kegagalan model bilinear transform. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan contoh penerapan gagasan bilinear transform sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian bilinear transform dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan bilinear transform secara tepat dalam rangkaian contoh penerapan gagasan bilinear transform. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok bilinear transform tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian bilinear transform dalam contoh penerapan gagasan bilinear transform</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: kutub diskrit stabil di dalam lingkaran satuan bidang-z; dimensi hitung terkait: dualitas: desain pengamat cermin desain kendali</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti bilinear transform sebagaimana dirumuskan pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman: pengamat Luenberger menempatkan kutub estimasi. Unsur istilah yang menyusunnya (bilinear transform) diurai lebih dulu, sebab kekeliruan pada contoh penerapan gagasan bilinear transform umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur bilinear transform diringkas oleh pakem kelompok berikut: kutub diskrit stabil di dalam lingkaran satuan bidang-z. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi bilinear transform pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus bilinear transform dari awal sampai akhir: rumusan soal, penerapan pakem gain Kalman tunak menyederhanakan implementasi pada bilinear transform, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data bilinear transform yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang bilinear transform dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam contoh penerapan gagasan bilinear transform. Ruang subbab berikutnya ("Mekanisme bilinear transform langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, bilinear transform meletakkan bekal bagi seluruh rangkaian contoh penerapan gagasan bilinear transform. Ke depan, hasilnya diteruskan ke "Mekanisme bilinear transform langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Kendali dan Instrumentasi ditopang oleh pakem dualitas: desain pengamat cermin desain kendali; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil bilinear transform sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>B. Mekanisme bilinear transform langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan bilinear transform secara tepat dalam rangkaian contoh penerapan gagasan bilinear transform. Pada akhir subbab, pembaca sanggup membedakan bilinear transform dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam contoh penerapan gagasan bilinear transform.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme bilinear transform langkah demi langkah dalam contoh penerapan gagasan bilinear transform</li>
    <li>Kerangka: gain Kalman tunak menyederhanakan implementasi; dimensi hitung terkait: diskritisasi penahan orde nol (ZOH) menjembatani analog-digital</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti bilinear transform sebagaimana dirumuskan pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman: filter Kalman optimal secara statistik untuk derau Gaussian. Unsur istilah yang menyusunnya (bilinear transform) diurai lebih dulu, sebab kekeliruan pada contoh penerapan gagasan bilinear transform umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur bilinear transform diringkas oleh pakem kelompok berikut: gain Kalman tunak menyederhanakan implementasi. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi bilinear transform pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus bilinear transform dari awal sampai akhir: rumusan soal, penerapan pakem pengamat Luenberger menempatkan kutub estimasi pada bilinear transform, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data bilinear transform yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang bilinear transform dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam contoh penerapan gagasan bilinear transform. Ruang subbab sebelumnya ("Pengertian bilinear transform dan kedudukannya dalam bab ini") dan subbab berikutnya ("Penerapan bilinear transform pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian bilinear transform dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, bilinear transform kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan bilinear transform pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Kendali dan Instrumentasi ditopang oleh pakem diskritisasi penahan orde nol (ZOH) menjembatani analog-digital; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil bilinear transform sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada bilinear transform rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam contoh penerapan gagasan bilinear transform. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem gain Kalman tunak menyederhanakan implementasi, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>C. Penerapan bilinear transform pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan bilinear transform secara tepat dalam rangkaian contoh penerapan gagasan bilinear transform. Pada akhir subbab, pembaca sanggup membedakan bilinear transform dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam contoh penerapan gagasan bilinear transform.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan bilinear transform pada kasus nyata dalam contoh penerapan gagasan bilinear transform</li>
    <li>Kerangka: kutub diskrit stabil di dalam lingkaran satuan bidang-z; dimensi hitung terkait: dualitas: desain pengamat cermin desain kendali</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah bilinear transform, dibaca persis dalam pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman: gain Kalman tunak menyederhanakan implementasi. Pembaca dikenalkan pada kosakata pokoknya — bilinear transform — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di contoh penerapan gagasan bilinear transform, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: diskritisasi penahan orde nol (ZOH) menjembatani analog-digital. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks bilinear transform.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada bilinear transform, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang contoh penerapan gagasan bilinear transform yang memuat bilinear transform: diketahui dan ditanyakan ditulis lebih dulu, pakem pengamat Luenberger menempatkan kutub estimasi diterapkan pada bilinear transform baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada bilinear transform diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada bilinear transform, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini contoh penerapan gagasan bilinear transform dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Mekanisme bilinear transform langkah demi langkah") dan subbab berikutnya ("Batas keabsahan dan kegagalan model bilinear transform") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme bilinear transform langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, bilinear transform kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model bilinear transform", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Kendali dan Instrumentasi, pokok ini bertumpu pada pakem kutub diskrit stabil di dalam lingkaran satuan bidang-z dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada bilinear transform ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (diskritisasi penahan orde nol (ZOH) menjembatani analog-digital); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>D. Batas keabsahan dan kegagalan model bilinear transform</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan bilinear transform secara tepat dalam rangkaian contoh penerapan gagasan bilinear transform. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok bilinear transform tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam contoh penerapan gagasan bilinear transform</li>
    <li>Pokok kegagalan model bilinear transform pada subbab ini</li>
    <li>Kerangka: pengamat Luenberger menempatkan kutub estimasi; kerangka kerja terkait: gain Kalman tunak menyederhanakan implementasi</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti bilinear transform sebagaimana dirumuskan pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman: kutub diskrit stabil di dalam lingkaran satuan bidang-z. Unsur istilah yang menyusunnya (bilinear transform) diurai lebih dulu, sebab kekeliruan pada contoh penerapan gagasan bilinear transform umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur bilinear transform diringkas oleh pakem kelompok berikut: gain Kalman tunak menyederhanakan implementasi. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi bilinear transform pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus bilinear transform dari awal sampai akhir: rumusan soal, penerapan pakem pengamat Luenberger menempatkan kutub estimasi pada bilinear transform, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data bilinear transform yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang bilinear transform dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini contoh penerapan gagasan bilinear transform dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Penerapan bilinear transform pada kasus nyata") dan subbab berikutnya ("Salah tafsir yang lazim mengenai bilinear transform") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan bilinear transform pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, bilinear transform kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai bilinear transform", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Kendali dan Instrumentasi ditopang oleh pakem diskritisasi penahan orde nol (ZOH) menjembatani analog-digital; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil bilinear transform sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>E. Salah tafsir yang lazim mengenai bilinear transform</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan bilinear transform secara tepat dalam rangkaian contoh penerapan gagasan bilinear transform. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil bilinear transform dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai bilinear transform dalam contoh penerapan gagasan bilinear transform</li>
    <li>Kerangka: dualitas: desain pengamat cermin desain kendali; kerangka kerja terkait: kutub diskrit stabil di dalam lingkaran satuan bidang-z</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: bilinear transform dipahami mengikuti pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman — diskritisasi penahan orde nol (ZOH) menjembatani analog-digital. Pembaca dikenalkan pada kosakata pokoknya — bilinear transform — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di contoh penerapan gagasan bilinear transform, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada bilinear transform bertumpu pada pakem kelompok ini: kutub diskrit stabil di dalam lingkaran satuan bidang-z. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal bilinear transform dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi contoh penerapan gagasan bilinear transform diambil kasus yang memuat bilinear transform, lalu bilinear transform dikerjakan mengikuti pakem dualitas: desain pengamat cermin desain kendali sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data bilinear transform dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga bilinear transform harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam contoh penerapan gagasan bilinear transform. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model bilinear transform") dan subbab berikutnya ("Sintesis sementara mengenai bilinear transform") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model bilinear transform" sebagai bekal masuk; tanpa bekal itu, bilinear transform kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai bilinear transform", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Kendali dan Instrumentasi, subbab ini menempati simpul yang menghubungkan contoh penerapan gagasan bilinear transform dengan pakem filter Kalman optimal secara statistik untuk derau Gaussian; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada bilinear transform, kekeliruan khas pembaca adalah tertukar antara bilinear transform dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>F. Sintesis sementara mengenai bilinear transform</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan bilinear transform secara tepat dalam rangkaian contoh penerapan gagasan bilinear transform. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil bilinear transform dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai bilinear transform dalam contoh penerapan gagasan bilinear transform</li>
    <li>Kerangka: gain Kalman tunak menyederhanakan implementasi; dimensi hitung terkait: kutub diskrit stabil di dalam lingkaran satuan bidang-z</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah bilinear transform, dibaca persis dalam pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman: kutub diskrit stabil di dalam lingkaran satuan bidang-z. Unsur istilah yang menyusunnya (bilinear transform) diurai lebih dulu, sebab kekeliruan pada contoh penerapan gagasan bilinear transform umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: gain Kalman tunak menyederhanakan implementasi. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks bilinear transform.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada bilinear transform, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang contoh penerapan gagasan bilinear transform yang memuat bilinear transform: diketahui dan ditanyakan ditulis lebih dulu, pakem dualitas: desain pengamat cermin desain kendali diterapkan pada bilinear transform baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada bilinear transform diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada bilinear transform, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam contoh penerapan gagasan bilinear transform. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai bilinear transform") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai bilinear transform" sebagai bekal masuk; tanpa bekal itu, bilinear transform kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal contoh penerapan gagasan bilinear transform untuk dipakai pada bab berikutnya, "Sejarah perkembangan pemahaman tentang bilinear transform". Pada peta cabang Sistem Kendali dan Instrumentasi, pokok ini bertumpu pada pakem filter Kalman optimal secara statistik untuk derau Gaussian dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 8: Sejarah perkembangan pemahaman tentang bilinear transform</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Filter Digital FIR dan IIR: Desain dan Implementasi" (Bidang Kelistrikan, cabang Sistem Kendali dan Instrumentasi, kelompok Kendali Digital, Estimasi, dan Filter Kalman). Isi bab bergerak melalui penerapan bilinear transform pada kasus nyata; Batas keabsahan dan kegagalan model bilinear transform; Pertanyaan terbuka terkait bilinear transform; Sejarah singkat pemahaman tentang bilinear transform. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan sejarah perkembangan pemahaman tentang bilinear transform sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Penerapan bilinear transform pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan bilinear transform secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang bilinear transform. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai bilinear transform — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan bilinear transform pada kasus nyata dalam sejarah perkembangan pemahaman tentang bilinear transform</li>
    <li>Kerangka: kutub diskrit stabil di dalam lingkaran satuan bidang-z; dimensi hitung terkait: dualitas: desain pengamat cermin desain kendali</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti bilinear transform sebagaimana dirumuskan pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman: gain Kalman tunak menyederhanakan implementasi. Istilah penyusunnya — bilinear transform — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam sejarah perkembangan pemahaman tentang bilinear transform. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur bilinear transform diringkas oleh pakem kelompok berikut: filter Kalman optimal secara statistik untuk derau Gaussian. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi bilinear transform pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus bilinear transform dari awal sampai akhir: rumusan soal, penerapan pakem dualitas: desain pengamat cermin desain kendali pada bilinear transform, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data bilinear transform yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang bilinear transform dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini sejarah perkembangan pemahaman tentang bilinear transform dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Batas keabsahan dan kegagalan model bilinear transform") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, bilinear transform meletakkan bekal bagi seluruh rangkaian sejarah perkembangan pemahaman tentang bilinear transform. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model bilinear transform", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Kendali dan Instrumentasi ditopang oleh pakem pengamat Luenberger menempatkan kutub estimasi; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil bilinear transform sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada bilinear transform rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam sejarah perkembangan pemahaman tentang bilinear transform. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem filter Kalman optimal secara statistik untuk derau Gaussian, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>B. Batas keabsahan dan kegagalan model bilinear transform</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan bilinear transform secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang bilinear transform. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok bilinear transform tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam sejarah perkembangan pemahaman tentang bilinear transform</li>
    <li>Pokok kegagalan model bilinear transform pada subbab ini</li>
    <li>Kerangka: pengamat Luenberger menempatkan kutub estimasi; kerangka kerja terkait: filter Kalman optimal secara statistik untuk derau Gaussian</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah bilinear transform, dibaca persis dalam pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman: gain Kalman tunak menyederhanakan implementasi. Pembaca dikenalkan pada kosakata pokoknya — bilinear transform — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di sejarah perkembangan pemahaman tentang bilinear transform, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: pengamat Luenberger menempatkan kutub estimasi. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks bilinear transform.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada bilinear transform, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang sejarah perkembangan pemahaman tentang bilinear transform yang memuat bilinear transform: diketahui dan ditanyakan ditulis lebih dulu, pakem filter Kalman optimal secara statistik untuk derau Gaussian diterapkan pada bilinear transform baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada bilinear transform diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada bilinear transform, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini sejarah perkembangan pemahaman tentang bilinear transform dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Penerapan bilinear transform pada kasus nyata") dan subbab berikutnya ("Pertanyaan terbuka terkait bilinear transform") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan bilinear transform pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, bilinear transform kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait bilinear transform", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Kendali dan Instrumentasi, pokok ini bertumpu pada pakem diskritisasi penahan orde nol (ZOH) menjembatani analog-digital dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>C. Pertanyaan terbuka terkait bilinear transform</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan bilinear transform secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang bilinear transform. Pada akhir subbab, pembaca sanggup membedakan bilinear transform dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam sejarah perkembangan pemahaman tentang bilinear transform.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait bilinear transform dalam sejarah perkembangan pemahaman tentang bilinear transform</li>
    <li>Kerangka: filter Kalman optimal secara statistik untuk derau Gaussian; kerangka kerja terkait: dualitas: desain pengamat cermin desain kendali</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti bilinear transform sebagaimana dirumuskan pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman: diskritisasi penahan orde nol (ZOH) menjembatani analog-digital. Unsur istilah yang menyusunnya (bilinear transform) diurai lebih dulu, sebab kekeliruan pada sejarah perkembangan pemahaman tentang bilinear transform umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur bilinear transform diringkas oleh pakem kelompok berikut: kutub diskrit stabil di dalam lingkaran satuan bidang-z. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi bilinear transform pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus bilinear transform dari awal sampai akhir: rumusan soal, penerapan pakem dualitas: desain pengamat cermin desain kendali pada bilinear transform, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data bilinear transform yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang bilinear transform dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini sejarah perkembangan pemahaman tentang bilinear transform dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model bilinear transform") dan subbab berikutnya ("Sejarah singkat pemahaman tentang bilinear transform") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model bilinear transform" sebagai bekal masuk; tanpa bekal itu, bilinear transform kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang bilinear transform", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Kendali dan Instrumentasi ditopang oleh pakem pengamat Luenberger menempatkan kutub estimasi; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil bilinear transform sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>D. Sejarah singkat pemahaman tentang bilinear transform</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan bilinear transform secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang bilinear transform. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil bilinear transform dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang bilinear transform dalam sejarah perkembangan pemahaman tentang bilinear transform</li>
    <li>Kerangka: gain Kalman tunak menyederhanakan implementasi; dimensi hitung terkait: diskritisasi penahan orde nol (ZOH) menjembatani analog-digital</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah bilinear transform, dibaca persis dalam pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman: pengamat Luenberger menempatkan kutub estimasi. Istilah penyusunnya — bilinear transform — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam sejarah perkembangan pemahaman tentang bilinear transform. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: kutub diskrit stabil di dalam lingkaran satuan bidang-z. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks bilinear transform.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada bilinear transform, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang sejarah perkembangan pemahaman tentang bilinear transform yang memuat bilinear transform: diketahui dan ditanyakan ditulis lebih dulu, pakem filter Kalman optimal secara statistik untuk derau Gaussian diterapkan pada bilinear transform baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada bilinear transform diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada bilinear transform, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam sejarah perkembangan pemahaman tentang bilinear transform. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait bilinear transform") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam bilinear transform") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait bilinear transform" sebagai bekal masuk; tanpa bekal itu, bilinear transform kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam bilinear transform", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Kendali dan Instrumentasi, pokok ini bertumpu pada pakem dualitas: desain pengamat cermin desain kendali dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>E. Perbandingan dengan pendekatan lain dalam bilinear transform</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan bilinear transform secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang bilinear transform. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil bilinear transform dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam bilinear transform dalam sejarah perkembangan pemahaman tentang bilinear transform</li>
    <li>Kerangka: dualitas: desain pengamat cermin desain kendali; kerangka kerja terkait: pengamat Luenberger menempatkan kutub estimasi</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah bilinear transform, dibaca persis dalam pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman: diskritisasi penahan orde nol (ZOH) menjembatani analog-digital. Pembaca dikenalkan pada kosakata pokoknya — bilinear transform — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di sejarah perkembangan pemahaman tentang bilinear transform, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: pengamat Luenberger menempatkan kutub estimasi. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks bilinear transform.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada bilinear transform, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang sejarah perkembangan pemahaman tentang bilinear transform yang memuat bilinear transform: diketahui dan ditanyakan ditulis lebih dulu, pakem dualitas: desain pengamat cermin desain kendali diterapkan pada bilinear transform baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada bilinear transform diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada bilinear transform, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam sejarah perkembangan pemahaman tentang bilinear transform. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang bilinear transform") dan subbab berikutnya ("Sintesis sementara mengenai bilinear transform") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang bilinear transform" sebagai bekal masuk; tanpa bekal itu, bilinear transform kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai bilinear transform", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Kendali dan Instrumentasi, pokok ini bertumpu pada pakem kutub diskrit stabil di dalam lingkaran satuan bidang-z dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>F. Sintesis sementara mengenai bilinear transform</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan bilinear transform secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang bilinear transform. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok bilinear transform tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai bilinear transform dalam sejarah perkembangan pemahaman tentang bilinear transform</li>
    <li>Kerangka: diskritisasi penahan orde nol (ZOH) menjembatani analog-digital; kerangka kerja terkait: kutub diskrit stabil di dalam lingkaran satuan bidang-z</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: bilinear transform dipahami mengikuti pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman — pengamat Luenberger menempatkan kutub estimasi. Pembaca dikenalkan pada kosakata pokoknya — bilinear transform — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di sejarah perkembangan pemahaman tentang bilinear transform, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada bilinear transform bertumpu pada pakem kelompok ini: kutub diskrit stabil di dalam lingkaran satuan bidang-z. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal bilinear transform dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi sejarah perkembangan pemahaman tentang bilinear transform diambil kasus yang memuat bilinear transform, lalu bilinear transform dikerjakan mengikuti pakem gain Kalman tunak menyederhanakan implementasi sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data bilinear transform dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga bilinear transform harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini sejarah perkembangan pemahaman tentang bilinear transform dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam bilinear transform") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Perbandingan dengan pendekatan lain dalam bilinear transform" sebagai bekal masuk; tanpa bekal itu, bilinear transform kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal sejarah perkembangan pemahaman tentang bilinear transform untuk dipakai pada bab berikutnya, "Pendalaman: FIR filter (moving average, window method)". Dalam susunan cabang Sistem Kendali dan Instrumentasi, subbab ini menempati simpul yang menghubungkan sejarah perkembangan pemahaman tentang bilinear transform dengan pakem diskritisasi penahan orde nol (ZOH) menjembatani analog-digital; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 9: Pendalaman: FIR filter (moving average, window method)</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Filter Digital FIR dan IIR: Desain dan Implementasi" (Bidang Kelistrikan, cabang Sistem Kendali dan Instrumentasi, kelompok Kendali Digital, Estimasi, dan Filter Kalman). Isi bab bergerak melalui mekanisme FIR filter (moving average, window method) langkah demi langkah; Bukti, data, dan contoh pendukung FIR filter (moving average, window method); Batas keabsahan dan kegagalan model FIR filter (moving average, window method); Pertanyaan terbuka terkait FIR filter (moving average, window method). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan pendalaman: FIR filter (moving average, window method) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Mekanisme FIR filter (moving average, window method) langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan FIR filter (moving average, window method) secara tepat dalam rangkaian pendalaman: FIR filter (moving average, window method). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai FIR filter (moving average — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme FIR filter (moving average dalam pendalaman: FIR filter (moving average, window method)</li>
    <li>Pokok window method) langkah demi langkah pada subbab ini</li>
    <li>Kerangka: kutub diskrit stabil di dalam lingkaran satuan bidang-z; dimensi hitung terkait: pengamat Luenberger menempatkan kutub estimasi</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: FIR filter (moving average, window method) dipahami mengikuti pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman — filter Kalman optimal secara statistik untuk derau Gaussian. Pembaca dikenalkan pada kosakata pokoknya — FIR filter (moving average; window method) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di pendalaman: FIR filter (moving average, window method), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada FIR filter (moving average, window method) bertumpu pada pakem kelompok ini: kutub diskrit stabil di dalam lingkaran satuan bidang-z. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal FIR filter (moving average, window method) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi pendalaman: FIR filter (moving average, window method) diambil kasus yang memuat FIR filter (moving average, lalu FIR filter (moving average, window method) dikerjakan mengikuti pakem pengamat Luenberger menempatkan kutub estimasi sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data FIR filter (moving average dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga FIR filter (moving average, window method) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini pendalaman: FIR filter (moving average, window method) dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung FIR filter (moving average, window method)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, FIR filter (moving average, window method) meletakkan bekal bagi seluruh rangkaian pendalaman: FIR filter (moving average, window method). Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung FIR filter (moving average, window method)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Kendali dan Instrumentasi, subbab ini menempati simpul yang menghubungkan pendalaman: FIR filter (moving average, window method) dengan pakem diskritisasi penahan orde nol (ZOH) menjembatani analog-digital; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada FIR filter (moving average, window method), kekeliruan khas pembaca adalah tertukar antara FIR filter (moving average dan window method), serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung FIR filter (moving average, window method)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan FIR filter (moving average, window method) secara tepat dalam rangkaian pendalaman: FIR filter (moving average, window method). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai FIR filter (moving average — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam pendalaman: FIR filter (moving average, window method)</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung FIR filter (moving average pada subbab ini</li>
    <li>Kerangka: pengamat Luenberger menempatkan kutub estimasi; kerangka kerja terkait: dualitas: desain pengamat cermin desain kendali</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: FIR filter (moving average, window method) dipahami mengikuti pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman — filter Kalman optimal secara statistik untuk derau Gaussian. Istilah penyusunnya — FIR filter (moving average; window method) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam pendalaman: FIR filter (moving average, window method). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada FIR filter (moving average, window method) bertumpu pada pakem kelompok ini: gain Kalman tunak menyederhanakan implementasi. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal FIR filter (moving average, window method) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi pendalaman: FIR filter (moving average, window method) diambil kasus yang memuat FIR filter (moving average, lalu FIR filter (moving average, window method) dikerjakan mengikuti pakem dualitas: desain pengamat cermin desain kendali sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data FIR filter (moving average dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga FIR filter (moving average, window method) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pendalaman: FIR filter (moving average, window method). Ruang subbab sebelumnya ("Mekanisme FIR filter (moving average, window method) langkah demi langkah") dan subbab berikutnya ("Batas keabsahan dan kegagalan model FIR filter (moving average, window method)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme FIR filter (moving average, window method) langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, FIR filter (moving average, window method) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model FIR filter (moving average, window method)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Kendali dan Instrumentasi, subbab ini menempati simpul yang menghubungkan pendalaman: FIR filter (moving average, window method) dengan pakem pengamat Luenberger menempatkan kutub estimasi; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>C. Batas keabsahan dan kegagalan model FIR filter (moving average, window method)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan FIR filter (moving average, window method) secara tepat dalam rangkaian pendalaman: FIR filter (moving average, window method). Pada akhir subbab, pembaca sanggup membedakan FIR filter (moving average dari window method) dan memilih pendekatan yang tepat untuk masing-masing di dalam pendalaman: FIR filter (moving average, window method).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam pendalaman: FIR filter (moving average, window method)</li>
    <li>Pokok kegagalan model FIR filter (moving average pada subbab ini</li>
    <li>Pokok window method) pada subbab ini</li>
    <li>Kerangka: diskritisasi penahan orde nol (ZOH) menjembatani analog-digital; dimensi hitung terkait: gain Kalman tunak menyederhanakan implementasi</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: FIR filter (moving average, window method) dipahami mengikuti pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman — filter Kalman optimal secara statistik untuk derau Gaussian. Pembaca dikenalkan pada kosakata pokoknya — FIR filter (moving average; window method) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di pendalaman: FIR filter (moving average, window method), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada FIR filter (moving average, window method) bertumpu pada pakem kelompok ini: gain Kalman tunak menyederhanakan implementasi. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal FIR filter (moving average, window method) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi pendalaman: FIR filter (moving average, window method) diambil kasus yang memuat FIR filter (moving average, lalu FIR filter (moving average, window method) dikerjakan mengikuti pakem diskritisasi penahan orde nol (ZOH) menjembatani analog-digital sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data FIR filter (moving average dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga FIR filter (moving average, window method) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pendalaman: FIR filter (moving average, window method). Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung FIR filter (moving average, window method)") dan subbab berikutnya ("Pertanyaan terbuka terkait FIR filter (moving average, window method)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung FIR filter (moving average, window method)" sebagai bekal masuk; tanpa bekal itu, FIR filter (moving average, window method) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait FIR filter (moving average, window method)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Kendali dan Instrumentasi, subbab ini menempati simpul yang menghubungkan pendalaman: FIR filter (moving average, window method) dengan pakem kutub diskrit stabil di dalam lingkaran satuan bidang-z; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>D. Pertanyaan terbuka terkait FIR filter (moving average, window method)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan FIR filter (moving average, window method) secara tepat dalam rangkaian pendalaman: FIR filter (moving average, window method). Pada akhir subbab, pembaca sanggup membedakan FIR filter (moving average dari window method) dan memilih pendekatan yang tepat untuk masing-masing di dalam pendalaman: FIR filter (moving average, window method).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait FIR filter (moving average dalam pendalaman: FIR filter (moving average, window method)</li>
    <li>Pokok window method) pada subbab ini</li>
    <li>Kerangka: pengamat Luenberger menempatkan kutub estimasi; kerangka kerja terkait: kutub diskrit stabil di dalam lingkaran satuan bidang-z</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah FIR filter (moving average, window method), dibaca persis dalam pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman: filter Kalman optimal secara statistik untuk derau Gaussian. Istilah penyusunnya — FIR filter (moving average; window method) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam pendalaman: FIR filter (moving average, window method). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: diskritisasi penahan orde nol (ZOH) menjembatani analog-digital. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks FIR filter (moving average, window method).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada FIR filter (moving average, window method), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang pendalaman: FIR filter (moving average, window method) yang memuat FIR filter (moving average: diketahui dan ditanyakan ditulis lebih dulu, pakem dualitas: desain pengamat cermin desain kendali diterapkan pada FIR filter (moving average, window method) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada FIR filter (moving average diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada FIR filter (moving average, window method), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini pendalaman: FIR filter (moving average, window method) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model FIR filter (moving average, window method)") dan subbab berikutnya ("Sejarah singkat pemahaman tentang FIR filter (moving average, window method)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model FIR filter (moving average, window method)" sebagai bekal masuk; tanpa bekal itu, FIR filter (moving average, window method) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang FIR filter (moving average, window method)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Kendali dan Instrumentasi, pokok ini bertumpu pada pakem kutub diskrit stabil di dalam lingkaran satuan bidang-z dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>E. Sejarah singkat pemahaman tentang FIR filter (moving average, window method)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan FIR filter (moving average, window method) secara tepat dalam rangkaian pendalaman: FIR filter (moving average, window method). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil FIR filter (moving average dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang FIR filter (moving average dalam pendalaman: FIR filter (moving average, window method)</li>
    <li>Pokok window method) pada subbab ini</li>
    <li>Kerangka: gain Kalman tunak menyederhanakan implementasi; kerangka kerja terkait: filter Kalman optimal secara statistik untuk derau Gaussian</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah FIR filter (moving average, window method), dibaca persis dalam pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman: filter Kalman optimal secara statistik untuk derau Gaussian. Pembaca dikenalkan pada kosakata pokoknya — FIR filter (moving average; window method) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di pendalaman: FIR filter (moving average, window method), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: dualitas: desain pengamat cermin desain kendali. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks FIR filter (moving average, window method).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada FIR filter (moving average, window method), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang pendalaman: FIR filter (moving average, window method) yang memuat FIR filter (moving average: diketahui dan ditanyakan ditulis lebih dulu, pakem gain Kalman tunak menyederhanakan implementasi diterapkan pada FIR filter (moving average, window method) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada FIR filter (moving average diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada FIR filter (moving average, window method), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pendalaman: FIR filter (moving average, window method). Ruang subbab sebelumnya ("Pertanyaan terbuka terkait FIR filter (moving average, window method)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait FIR filter (moving average, window method)" sebagai bekal masuk; tanpa bekal itu, FIR filter (moving average, window method) kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal pendalaman: FIR filter (moving average, window method) untuk dipakai pada bab berikutnya, "Mekanisme di balik FIR filter (moving average, window method)". Pada peta cabang Sistem Kendali dan Instrumentasi, pokok ini bertumpu pada pakem diskritisasi penahan orde nol (ZOH) menjembatani analog-digital dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 10: Mekanisme di balik FIR filter (moving average, window method)</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Filter Digital FIR dan IIR: Desain dan Implementasi" (Bidang Kelistrikan, cabang Sistem Kendali dan Instrumentasi, kelompok Kendali Digital, Estimasi, dan Filter Kalman). Isi bab bergerak melalui pengertian FIR filter (moving average, window method) dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar FIR filter (moving average, window method); Mekanisme FIR filter (moving average, window method) langkah demi langkah; Penerapan FIR filter (moving average, window method) pada kasus nyata. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan mekanisme di balik FIR filter (moving average, window method) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian FIR filter (moving average, window method) dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan FIR filter (moving average, window method) secara tepat dalam rangkaian mekanisme di balik FIR filter (moving average, window method). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai FIR filter (moving average — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian FIR filter (moving average dalam mekanisme di balik FIR filter (moving average, window method)</li>
    <li>Pokok window method) pada subbab ini</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: diskritisasi penahan orde nol (ZOH) menjembatani analog-digital; dimensi hitung terkait: gain Kalman tunak menyederhanakan implementasi</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: FIR filter (moving average, window method) dipahami mengikuti pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman — filter Kalman optimal secara statistik untuk derau Gaussian. Istilah penyusunnya — FIR filter (moving average; window method) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam mekanisme di balik FIR filter (moving average, window method). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada FIR filter (moving average, window method) bertumpu pada pakem kelompok ini: kutub diskrit stabil di dalam lingkaran satuan bidang-z. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal FIR filter (moving average, window method) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi mekanisme di balik FIR filter (moving average, window method) diambil kasus yang memuat FIR filter (moving average, lalu FIR filter (moving average, window method) dikerjakan mengikuti pakem pengamat Luenberger menempatkan kutub estimasi sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data FIR filter (moving average dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga FIR filter (moving average, window method) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam mekanisme di balik FIR filter (moving average, window method). Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar FIR filter (moving average, window method)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, FIR filter (moving average, window method) meletakkan bekal bagi seluruh rangkaian mekanisme di balik FIR filter (moving average, window method). Ke depan, hasilnya diteruskan ke "Besaran penentu dan hubungan dasar FIR filter (moving average, window method)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Kendali dan Instrumentasi, subbab ini menempati simpul yang menghubungkan mekanisme di balik FIR filter (moving average, window method) dengan pakem diskritisasi penahan orde nol (ZOH) menjembatani analog-digital; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar FIR filter (moving average, window method)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan FIR filter (moving average, window method) secara tepat dalam rangkaian mekanisme di balik FIR filter (moving average, window method). Pada akhir subbab, pembaca sanggup membedakan FIR filter (moving average dari window method) dan memilih pendekatan yang tepat untuk masing-masing di dalam mekanisme di balik FIR filter (moving average, window method).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam mekanisme di balik FIR filter (moving average, window method)</li>
    <li>Pokok hubungan dasar FIR filter (moving average pada subbab ini</li>
    <li>Pokok window method) pada subbab ini</li>
    <li>Kerangka: dualitas: desain pengamat cermin desain kendali; dimensi hitung terkait: diskritisasi penahan orde nol (ZOH) menjembatani analog-digital</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti FIR filter (moving average, window method) sebagaimana dirumuskan pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman: filter Kalman optimal secara statistik untuk derau Gaussian. Pembaca dikenalkan pada kosakata pokoknya — FIR filter (moving average; window method) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di mekanisme di balik FIR filter (moving average, window method), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur FIR filter (moving average, window method) diringkas oleh pakem kelompok berikut: gain Kalman tunak menyederhanakan implementasi. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi FIR filter (moving average, window method) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus FIR filter (moving average dari awal sampai akhir: rumusan soal, penerapan pakem pengamat Luenberger menempatkan kutub estimasi pada FIR filter (moving average, window method), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data FIR filter (moving average yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang FIR filter (moving average, window method) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam mekanisme di balik FIR filter (moving average, window method). Ruang subbab sebelumnya ("Pengertian FIR filter (moving average, window method) dan kedudukannya dalam bab ini") dan subbab berikutnya ("Mekanisme FIR filter (moving average, window method) langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian FIR filter (moving average, window method) dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, FIR filter (moving average, window method) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Mekanisme FIR filter (moving average, window method) langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Kendali dan Instrumentasi ditopang oleh pakem diskritisasi penahan orde nol (ZOH) menjembatani analog-digital; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil FIR filter (moving average, window method) sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada FIR filter (moving average, window method) rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam mekanisme di balik FIR filter (moving average, window method). Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem gain Kalman tunak menyederhanakan implementasi, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>C. Mekanisme FIR filter (moving average, window method) langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan FIR filter (moving average, window method) secara tepat dalam rangkaian mekanisme di balik FIR filter (moving average, window method). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil FIR filter (moving average dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme FIR filter (moving average dalam mekanisme di balik FIR filter (moving average, window method)</li>
    <li>Pokok window method) langkah demi langkah pada subbab ini</li>
    <li>Kerangka: filter Kalman optimal secara statistik untuk derau Gaussian; kerangka kerja terkait: kutub diskrit stabil di dalam lingkaran satuan bidang-z</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti FIR filter (moving average, window method) sebagaimana dirumuskan pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman: filter Kalman optimal secara statistik untuk derau Gaussian. Istilah penyusunnya — FIR filter (moving average; window method) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam mekanisme di balik FIR filter (moving average, window method). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur FIR filter (moving average, window method) diringkas oleh pakem kelompok berikut: pengamat Luenberger menempatkan kutub estimasi. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi FIR filter (moving average, window method) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus FIR filter (moving average dari awal sampai akhir: rumusan soal, penerapan pakem diskritisasi penahan orde nol (ZOH) menjembatani analog-digital pada FIR filter (moving average, window method), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data FIR filter (moving average yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang FIR filter (moving average, window method) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam mekanisme di balik FIR filter (moving average, window method). Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar FIR filter (moving average, window method)") dan subbab berikutnya ("Penerapan FIR filter (moving average, window method) pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar FIR filter (moving average, window method)" sebagai bekal masuk; tanpa bekal itu, FIR filter (moving average, window method) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan FIR filter (moving average, window method) pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Kendali dan Instrumentasi ditopang oleh pakem kutub diskrit stabil di dalam lingkaran satuan bidang-z; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil FIR filter (moving average, window method) sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada FIR filter (moving average, window method) rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam mekanisme di balik FIR filter (moving average, window method). Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem pengamat Luenberger menempatkan kutub estimasi, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>D. Penerapan FIR filter (moving average, window method) pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan FIR filter (moving average, window method) secara tepat dalam rangkaian mekanisme di balik FIR filter (moving average, window method). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai FIR filter (moving average — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan FIR filter (moving average dalam mekanisme di balik FIR filter (moving average, window method)</li>
    <li>Pokok window method) pada kasus nyata pada subbab ini</li>
    <li>Kerangka: pengamat Luenberger menempatkan kutub estimasi; kerangka kerja terkait: kutub diskrit stabil di dalam lingkaran satuan bidang-z</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti FIR filter (moving average, window method) sebagaimana dirumuskan pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman: filter Kalman optimal secara statistik untuk derau Gaussian. Pembaca dikenalkan pada kosakata pokoknya — FIR filter (moving average; window method) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di mekanisme di balik FIR filter (moving average, window method), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur FIR filter (moving average, window method) diringkas oleh pakem kelompok berikut: dualitas: desain pengamat cermin desain kendali. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi FIR filter (moving average, window method) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus FIR filter (moving average dari awal sampai akhir: rumusan soal, penerapan pakem pengamat Luenberger menempatkan kutub estimasi pada FIR filter (moving average, window method), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data FIR filter (moving average yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang FIR filter (moving average, window method) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam mekanisme di balik FIR filter (moving average, window method). Ruang subbab sebelumnya ("Mekanisme FIR filter (moving average, window method) langkah demi langkah") dan subbab berikutnya ("Salah tafsir yang lazim mengenai FIR filter (moving average, window method)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme FIR filter (moving average, window method) langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, FIR filter (moving average, window method) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai FIR filter (moving average, window method)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Kendali dan Instrumentasi ditopang oleh pakem kutub diskrit stabil di dalam lingkaran satuan bidang-z; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil FIR filter (moving average, window method) sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada FIR filter (moving average, window method) rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam mekanisme di balik FIR filter (moving average, window method). Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem dualitas: desain pengamat cermin desain kendali, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>E. Salah tafsir yang lazim mengenai FIR filter (moving average, window method)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan FIR filter (moving average, window method) secara tepat dalam rangkaian mekanisme di balik FIR filter (moving average, window method). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok FIR filter (moving average tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai FIR filter (moving average dalam mekanisme di balik FIR filter (moving average, window method)</li>
    <li>Pokok window method) pada subbab ini</li>
    <li>Kerangka: gain Kalman tunak menyederhanakan implementasi; kerangka kerja terkait: diskritisasi penahan orde nol (ZOH) menjembatani analog-digital</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah FIR filter (moving average, window method), dibaca persis dalam pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman: filter Kalman optimal secara statistik untuk derau Gaussian. Istilah penyusunnya — FIR filter (moving average; window method) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam mekanisme di balik FIR filter (moving average, window method). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: kutub diskrit stabil di dalam lingkaran satuan bidang-z. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks FIR filter (moving average, window method).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada FIR filter (moving average, window method), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang mekanisme di balik FIR filter (moving average, window method) yang memuat FIR filter (moving average: diketahui dan ditanyakan ditulis lebih dulu, pakem pengamat Luenberger menempatkan kutub estimasi diterapkan pada FIR filter (moving average, window method) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada FIR filter (moving average diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada FIR filter (moving average, window method), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam mekanisme di balik FIR filter (moving average, window method). Ruang subbab sebelumnya ("Penerapan FIR filter (moving average, window method) pada kasus nyata") dan subbab berikutnya ("Sejarah singkat pemahaman tentang FIR filter (moving average, window method)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan FIR filter (moving average, window method) pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, FIR filter (moving average, window method) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang FIR filter (moving average, window method)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Kendali dan Instrumentasi, pokok ini bertumpu pada pakem dualitas: desain pengamat cermin desain kendali dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada FIR filter (moving average, window method) ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (kutub diskrit stabil di dalam lingkaran satuan bidang-z); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>F. Sejarah singkat pemahaman tentang FIR filter (moving average, window method)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan FIR filter (moving average, window method) secara tepat dalam rangkaian mekanisme di balik FIR filter (moving average, window method). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil FIR filter (moving average dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang FIR filter (moving average dalam mekanisme di balik FIR filter (moving average, window method)</li>
    <li>Pokok window method) pada subbab ini</li>
    <li>Kerangka: gain Kalman tunak menyederhanakan implementasi; dimensi hitung terkait: pengamat Luenberger menempatkan kutub estimasi</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: FIR filter (moving average, window method) dipahami mengikuti pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman — filter Kalman optimal secara statistik untuk derau Gaussian. Istilah penyusunnya — FIR filter (moving average; window method) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam mekanisme di balik FIR filter (moving average, window method). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada FIR filter (moving average, window method) bertumpu pada pakem kelompok ini: kutub diskrit stabil di dalam lingkaran satuan bidang-z. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal FIR filter (moving average, window method) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi mekanisme di balik FIR filter (moving average, window method) diambil kasus yang memuat FIR filter (moving average, lalu FIR filter (moving average, window method) dikerjakan mengikuti pakem diskritisasi penahan orde nol (ZOH) menjembatani analog-digital sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data FIR filter (moving average dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga FIR filter (moving average, window method) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam mekanisme di balik FIR filter (moving average, window method). Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai FIR filter (moving average, window method)") dan subbab berikutnya ("Sintesis sementara mengenai FIR filter (moving average, window method)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai FIR filter (moving average, window method)" sebagai bekal masuk; tanpa bekal itu, FIR filter (moving average, window method) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai FIR filter (moving average, window method)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Kendali dan Instrumentasi, subbab ini menempati simpul yang menghubungkan mekanisme di balik FIR filter (moving average, window method) dengan pakem gain Kalman tunak menyederhanakan implementasi; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>G. Sintesis sementara mengenai FIR filter (moving average, window method)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan FIR filter (moving average, window method) secara tepat dalam rangkaian mekanisme di balik FIR filter (moving average, window method). Pada akhir subbab, pembaca sanggup membedakan FIR filter (moving average dari window method) dan memilih pendekatan yang tepat untuk masing-masing di dalam mekanisme di balik FIR filter (moving average, window method).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai FIR filter (moving average dalam mekanisme di balik FIR filter (moving average, window method)</li>
    <li>Pokok window method) pada subbab ini</li>
    <li>Kerangka: dualitas: desain pengamat cermin desain kendali; kerangka kerja terkait: pengamat Luenberger menempatkan kutub estimasi</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: FIR filter (moving average, window method) dipahami mengikuti pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman — filter Kalman optimal secara statistik untuk derau Gaussian. Pembaca dikenalkan pada kosakata pokoknya — FIR filter (moving average; window method) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di mekanisme di balik FIR filter (moving average, window method), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada FIR filter (moving average, window method) bertumpu pada pakem kelompok ini: kutub diskrit stabil di dalam lingkaran satuan bidang-z. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal FIR filter (moving average, window method) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi mekanisme di balik FIR filter (moving average, window method) diambil kasus yang memuat FIR filter (moving average, lalu FIR filter (moving average, window method) dikerjakan mengikuti pakem dualitas: desain pengamat cermin desain kendali sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data FIR filter (moving average dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga FIR filter (moving average, window method) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini mekanisme di balik FIR filter (moving average, window method) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang FIR filter (moving average, window method)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang FIR filter (moving average, window method)" sebagai bekal masuk; tanpa bekal itu, FIR filter (moving average, window method) kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal mekanisme di balik FIR filter (moving average, window method) untuk dipakai pada bab berikutnya, "Bukti dan data mengenai FIR filter (moving average, window method)". Dalam susunan cabang Sistem Kendali dan Instrumentasi, subbab ini menempati simpul yang menghubungkan mekanisme di balik FIR filter (moving average, window method) dengan pakem diskritisasi penahan orde nol (ZOH) menjembatani analog-digital; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 11: Bukti dan data mengenai FIR filter (moving average, window method)</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Filter Digital FIR dan IIR: Desain dan Implementasi" (Bidang Kelistrikan, cabang Sistem Kendali dan Instrumentasi, kelompok Kendali Digital, Estimasi, dan Filter Kalman). Isi bab bergerak melalui besaran penentu dan hubungan dasar FIR filter (moving average, window method); Mekanisme FIR filter (moving average, window method) langkah demi langkah; Bukti, data, dan contoh pendukung FIR filter (moving average, window method); Batas keabsahan dan kegagalan model FIR filter (moving average, window method). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan bukti dan data mengenai FIR filter (moving average, window method) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar FIR filter (moving average, window method)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan FIR filter (moving average, window method) secara tepat dalam rangkaian bukti dan data mengenai FIR filter (moving average, window method). Pada akhir subbab, pembaca sanggup membedakan FIR filter (moving average dari window method) dan memilih pendekatan yang tepat untuk masing-masing di dalam bukti dan data mengenai FIR filter (moving average, window method).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam bukti dan data mengenai FIR filter (moving average, window method)</li>
    <li>Pokok hubungan dasar FIR filter (moving average pada subbab ini</li>
    <li>Pokok window method) pada subbab ini</li>
    <li>Kerangka: dualitas: desain pengamat cermin desain kendali; kerangka kerja terkait: kutub diskrit stabil di dalam lingkaran satuan bidang-z</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: FIR filter (moving average, window method) dipahami mengikuti pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman — filter Kalman optimal secara statistik untuk derau Gaussian. Istilah penyusunnya — FIR filter (moving average; window method) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam bukti dan data mengenai FIR filter (moving average, window method). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada FIR filter (moving average, window method) bertumpu pada pakem kelompok ini: diskritisasi penahan orde nol (ZOH) menjembatani analog-digital. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal FIR filter (moving average, window method) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi bukti dan data mengenai FIR filter (moving average, window method) diambil kasus yang memuat FIR filter (moving average, lalu FIR filter (moving average, window method) dikerjakan mengikuti pakem dualitas: desain pengamat cermin desain kendali sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data FIR filter (moving average dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga FIR filter (moving average, window method) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam bukti dan data mengenai FIR filter (moving average, window method). Ruang subbab berikutnya ("Mekanisme FIR filter (moving average, window method) langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, FIR filter (moving average, window method) meletakkan bekal bagi seluruh rangkaian bukti dan data mengenai FIR filter (moving average, window method). Ke depan, hasilnya diteruskan ke "Mekanisme FIR filter (moving average, window method) langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Kendali dan Instrumentasi, subbab ini menempati simpul yang menghubungkan bukti dan data mengenai FIR filter (moving average, window method) dengan pakem kutub diskrit stabil di dalam lingkaran satuan bidang-z; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada FIR filter (moving average, window method), kekeliruan khas pembaca adalah tertukar antara FIR filter (moving average dan window method), serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>B. Mekanisme FIR filter (moving average, window method) langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan FIR filter (moving average, window method) secara tepat dalam rangkaian bukti dan data mengenai FIR filter (moving average, window method). Pada akhir subbab, pembaca sanggup membedakan FIR filter (moving average dari window method) dan memilih pendekatan yang tepat untuk masing-masing di dalam bukti dan data mengenai FIR filter (moving average, window method).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme FIR filter (moving average dalam bukti dan data mengenai FIR filter (moving average, window method)</li>
    <li>Pokok window method) langkah demi langkah pada subbab ini</li>
    <li>Kerangka: kutub diskrit stabil di dalam lingkaran satuan bidang-z; kerangka kerja terkait: gain Kalman tunak menyederhanakan implementasi</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: FIR filter (moving average, window method) dipahami mengikuti pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman — filter Kalman optimal secara statistik untuk derau Gaussian. Unsur istilah yang menyusunnya (FIR filter (moving average; window method)) diurai lebih dulu, sebab kekeliruan pada bukti dan data mengenai FIR filter (moving average, window method) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada FIR filter (moving average, window method) bertumpu pada pakem kelompok ini: pengamat Luenberger menempatkan kutub estimasi. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal FIR filter (moving average, window method) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi bukti dan data mengenai FIR filter (moving average, window method) diambil kasus yang memuat FIR filter (moving average, lalu FIR filter (moving average, window method) dikerjakan mengikuti pakem diskritisasi penahan orde nol (ZOH) menjembatani analog-digital sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data FIR filter (moving average dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga FIR filter (moving average, window method) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam bukti dan data mengenai FIR filter (moving average, window method). Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar FIR filter (moving average, window method)") dan subbab berikutnya ("Bukti, data, dan contoh pendukung FIR filter (moving average, window method)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar FIR filter (moving average, window method)" sebagai bekal masuk; tanpa bekal itu, FIR filter (moving average, window method) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung FIR filter (moving average, window method)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Kendali dan Instrumentasi, subbab ini menempati simpul yang menghubungkan bukti dan data mengenai FIR filter (moving average, window method) dengan pakem kutub diskrit stabil di dalam lingkaran satuan bidang-z; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada FIR filter (moving average, window method), kekeliruan khas pembaca adalah tertukar antara FIR filter (moving average dan window method), serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>C. Bukti, data, dan contoh pendukung FIR filter (moving average, window method)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan FIR filter (moving average, window method) secara tepat dalam rangkaian bukti dan data mengenai FIR filter (moving average, window method). Pada akhir subbab, pembaca sanggup membedakan FIR filter (moving average dari window method) dan memilih pendekatan yang tepat untuk masing-masing di dalam bukti dan data mengenai FIR filter (moving average, window method).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam bukti dan data mengenai FIR filter (moving average, window method)</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung FIR filter (moving average pada subbab ini</li>
    <li>Kerangka: dualitas: desain pengamat cermin desain kendali; kerangka kerja terkait: filter Kalman optimal secara statistik untuk derau Gaussian</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah FIR filter (moving average, window method), dibaca persis dalam pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman: filter Kalman optimal secara statistik untuk derau Gaussian. Pembaca dikenalkan pada kosakata pokoknya — FIR filter (moving average; window method) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di bukti dan data mengenai FIR filter (moving average, window method), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: diskritisasi penahan orde nol (ZOH) menjembatani analog-digital. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks FIR filter (moving average, window method).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada FIR filter (moving average, window method), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang bukti dan data mengenai FIR filter (moving average, window method) yang memuat FIR filter (moving average: diketahui dan ditanyakan ditulis lebih dulu, pakem pengamat Luenberger menempatkan kutub estimasi diterapkan pada FIR filter (moving average, window method) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada FIR filter (moving average diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada FIR filter (moving average, window method), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam bukti dan data mengenai FIR filter (moving average, window method). Ruang subbab sebelumnya ("Mekanisme FIR filter (moving average, window method) langkah demi langkah") dan subbab berikutnya ("Batas keabsahan dan kegagalan model FIR filter (moving average, window method)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme FIR filter (moving average, window method) langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, FIR filter (moving average, window method) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model FIR filter (moving average, window method)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Kendali dan Instrumentasi, pokok ini bertumpu pada pakem kutub diskrit stabil di dalam lingkaran satuan bidang-z dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>D. Batas keabsahan dan kegagalan model FIR filter (moving average, window method)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan FIR filter (moving average, window method) secara tepat dalam rangkaian bukti dan data mengenai FIR filter (moving average, window method). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok FIR filter (moving average tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam bukti dan data mengenai FIR filter (moving average, window method)</li>
    <li>Pokok kegagalan model FIR filter (moving average pada subbab ini</li>
    <li>Pokok window method) pada subbab ini</li>
    <li>Kerangka: pengamat Luenberger menempatkan kutub estimasi; kerangka kerja terkait: dualitas: desain pengamat cermin desain kendali</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti FIR filter (moving average, window method) sebagaimana dirumuskan pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman: filter Kalman optimal secara statistik untuk derau Gaussian. Istilah penyusunnya — FIR filter (moving average; window method) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam bukti dan data mengenai FIR filter (moving average, window method). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur FIR filter (moving average, window method) diringkas oleh pakem kelompok berikut: gain Kalman tunak menyederhanakan implementasi. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi FIR filter (moving average, window method) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus FIR filter (moving average dari awal sampai akhir: rumusan soal, penerapan pakem dualitas: desain pengamat cermin desain kendali pada FIR filter (moving average, window method), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data FIR filter (moving average yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang FIR filter (moving average, window method) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam bukti dan data mengenai FIR filter (moving average, window method). Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung FIR filter (moving average, window method)") dan subbab berikutnya ("Salah tafsir yang lazim mengenai FIR filter (moving average, window method)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung FIR filter (moving average, window method)" sebagai bekal masuk; tanpa bekal itu, FIR filter (moving average, window method) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai FIR filter (moving average, window method)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Kendali dan Instrumentasi ditopang oleh pakem diskritisasi penahan orde nol (ZOH) menjembatani analog-digital; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil FIR filter (moving average, window method) sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>E. Salah tafsir yang lazim mengenai FIR filter (moving average, window method)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan FIR filter (moving average, window method) secara tepat dalam rangkaian bukti dan data mengenai FIR filter (moving average, window method). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai FIR filter (moving average — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai FIR filter (moving average dalam bukti dan data mengenai FIR filter (moving average, window method)</li>
    <li>Pokok window method) pada subbab ini</li>
    <li>Kerangka: dualitas: desain pengamat cermin desain kendali; kerangka kerja terkait: kutub diskrit stabil di dalam lingkaran satuan bidang-z</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti FIR filter (moving average, window method) sebagaimana dirumuskan pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman: filter Kalman optimal secara statistik untuk derau Gaussian. Istilah penyusunnya — FIR filter (moving average; window method) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam bukti dan data mengenai FIR filter (moving average, window method). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur FIR filter (moving average, window method) diringkas oleh pakem kelompok berikut: diskritisasi penahan orde nol (ZOH) menjembatani analog-digital. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi FIR filter (moving average, window method) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus FIR filter (moving average dari awal sampai akhir: rumusan soal, penerapan pakem pengamat Luenberger menempatkan kutub estimasi pada FIR filter (moving average, window method), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data FIR filter (moving average yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang FIR filter (moving average, window method) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini bukti dan data mengenai FIR filter (moving average, window method) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model FIR filter (moving average, window method)") dan subbab berikutnya ("Pertanyaan terbuka terkait FIR filter (moving average, window method)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model FIR filter (moving average, window method)" sebagai bekal masuk; tanpa bekal itu, FIR filter (moving average, window method) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait FIR filter (moving average, window method)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Kendali dan Instrumentasi ditopang oleh pakem gain Kalman tunak menyederhanakan implementasi; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil FIR filter (moving average, window method) sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada FIR filter (moving average, window method) rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam bukti dan data mengenai FIR filter (moving average, window method). Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem diskritisasi penahan orde nol (ZOH) menjembatani analog-digital, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>F. Pertanyaan terbuka terkait FIR filter (moving average, window method)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan FIR filter (moving average, window method) secara tepat dalam rangkaian bukti dan data mengenai FIR filter (moving average, window method). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok FIR filter (moving average tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait FIR filter (moving average dalam bukti dan data mengenai FIR filter (moving average, window method)</li>
    <li>Pokok window method) pada subbab ini</li>
    <li>Kerangka: filter Kalman optimal secara statistik untuk derau Gaussian; dimensi hitung terkait: gain Kalman tunak menyederhanakan implementasi</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah FIR filter (moving average, window method), dibaca persis dalam pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman: filter Kalman optimal secara statistik untuk derau Gaussian. Pembaca dikenalkan pada kosakata pokoknya — FIR filter (moving average; window method) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di bukti dan data mengenai FIR filter (moving average, window method), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: dualitas: desain pengamat cermin desain kendali. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks FIR filter (moving average, window method).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada FIR filter (moving average, window method), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang bukti dan data mengenai FIR filter (moving average, window method) yang memuat FIR filter (moving average: diketahui dan ditanyakan ditulis lebih dulu, pakem gain Kalman tunak menyederhanakan implementasi diterapkan pada FIR filter (moving average, window method) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada FIR filter (moving average diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada FIR filter (moving average, window method), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini bukti dan data mengenai FIR filter (moving average, window method) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai FIR filter (moving average, window method)") dan subbab berikutnya ("Sejarah singkat pemahaman tentang FIR filter (moving average, window method)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai FIR filter (moving average, window method)" sebagai bekal masuk; tanpa bekal itu, FIR filter (moving average, window method) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang FIR filter (moving average, window method)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Kendali dan Instrumentasi, pokok ini bertumpu pada pakem diskritisasi penahan orde nol (ZOH) menjembatani analog-digital dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>G. Sejarah singkat pemahaman tentang FIR filter (moving average, window method)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan FIR filter (moving average, window method) secara tepat dalam rangkaian bukti dan data mengenai FIR filter (moving average, window method). Pada akhir subbab, pembaca sanggup membedakan FIR filter (moving average dari window method) dan memilih pendekatan yang tepat untuk masing-masing di dalam bukti dan data mengenai FIR filter (moving average, window method).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang FIR filter (moving average dalam bukti dan data mengenai FIR filter (moving average, window method)</li>
    <li>Pokok window method) pada subbab ini</li>
    <li>Kerangka: gain Kalman tunak menyederhanakan implementasi; kerangka kerja terkait: diskritisasi penahan orde nol (ZOH) menjembatani analog-digital</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: FIR filter (moving average, window method) dipahami mengikuti pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman — filter Kalman optimal secara statistik untuk derau Gaussian. Pembaca dikenalkan pada kosakata pokoknya — FIR filter (moving average; window method) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di bukti dan data mengenai FIR filter (moving average, window method), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada FIR filter (moving average, window method) bertumpu pada pakem kelompok ini: gain Kalman tunak menyederhanakan implementasi. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal FIR filter (moving average, window method) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi bukti dan data mengenai FIR filter (moving average, window method) diambil kasus yang memuat FIR filter (moving average, lalu FIR filter (moving average, window method) dikerjakan mengikuti pakem pengamat Luenberger menempatkan kutub estimasi sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data FIR filter (moving average dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga FIR filter (moving average, window method) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini bukti dan data mengenai FIR filter (moving average, window method) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait FIR filter (moving average, window method)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait FIR filter (moving average, window method)" sebagai bekal masuk; tanpa bekal itu, FIR filter (moving average, window method) kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal bukti dan data mengenai FIR filter (moving average, window method) untuk dipakai pada bab berikutnya, "Mekanisme di balik phase response". Dalam susunan cabang Sistem Kendali dan Instrumentasi, subbab ini menempati simpul yang menghubungkan bukti dan data mengenai FIR filter (moving average, window method) dengan pakem dualitas: desain pengamat cermin desain kendali; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 12: Mekanisme di balik phase response</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Filter Digital FIR dan IIR: Desain dan Implementasi" (Bidang Kelistrikan, cabang Sistem Kendali dan Instrumentasi, kelompok Kendali Digital, Estimasi, dan Filter Kalman). Isi bab bergerak melalui besaran penentu dan hubungan dasar phase response; Mekanisme phase response langkah demi langkah; Batas keabsahan dan kegagalan model phase response; Salah tafsir yang lazim mengenai phase response. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan mekanisme di balik phase response sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar phase response</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan phase response secara tepat dalam rangkaian mekanisme di balik phase response. Pada akhir subbab, pembaca sanggup membedakan phase response dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam mekanisme di balik phase response.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam mekanisme di balik phase response</li>
    <li>Pokok hubungan dasar phase response pada subbab ini</li>
    <li>Kerangka: pengamat Luenberger menempatkan kutub estimasi; dimensi hitung terkait: filter Kalman optimal secara statistik untuk derau Gaussian</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: phase response dipahami mengikuti pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman — pengamat Luenberger menempatkan kutub estimasi. Pembaca dikenalkan pada kosakata pokoknya — phase response — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di mekanisme di balik phase response, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada phase response bertumpu pada pakem kelompok ini: diskritisasi penahan orde nol (ZOH) menjembatani analog-digital. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal phase response dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi mekanisme di balik phase response diambil kasus yang memuat phase response, lalu phase response dikerjakan mengikuti pakem gain Kalman tunak menyederhanakan implementasi sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data phase response dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga phase response harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam mekanisme di balik phase response. Ruang subbab berikutnya ("Mekanisme phase response langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, phase response meletakkan bekal bagi seluruh rangkaian mekanisme di balik phase response. Ke depan, hasilnya diteruskan ke "Mekanisme phase response langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Kendali dan Instrumentasi, subbab ini menempati simpul yang menghubungkan mekanisme di balik phase response dengan pakem kutub diskrit stabil di dalam lingkaran satuan bidang-z; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada phase response, kekeliruan khas pembaca adalah tertukar antara phase response dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>B. Mekanisme phase response langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan phase response secara tepat dalam rangkaian mekanisme di balik phase response. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai phase response — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme phase response langkah demi langkah dalam mekanisme di balik phase response</li>
    <li>Kerangka: kutub diskrit stabil di dalam lingkaran satuan bidang-z; kerangka kerja terkait: dualitas: desain pengamat cermin desain kendali</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: phase response dipahami mengikuti pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman — pengamat Luenberger menempatkan kutub estimasi. Pembaca dikenalkan pada kosakata pokoknya — phase response — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di mekanisme di balik phase response, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada phase response bertumpu pada pakem kelompok ini: dualitas: desain pengamat cermin desain kendali. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal phase response dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi mekanisme di balik phase response diambil kasus yang memuat phase response, lalu phase response dikerjakan mengikuti pakem diskritisasi penahan orde nol (ZOH) menjembatani analog-digital sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data phase response dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga phase response harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam mekanisme di balik phase response. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar phase response") dan subbab berikutnya ("Batas keabsahan dan kegagalan model phase response") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar phase response" sebagai bekal masuk; tanpa bekal itu, phase response kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model phase response", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Kendali dan Instrumentasi, subbab ini menempati simpul yang menghubungkan mekanisme di balik phase response dengan pakem filter Kalman optimal secara statistik untuk derau Gaussian; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada phase response, kekeliruan khas pembaca adalah tertukar antara phase response dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>C. Batas keabsahan dan kegagalan model phase response</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan phase response secara tepat dalam rangkaian mekanisme di balik phase response. Pada akhir subbab, pembaca sanggup membedakan phase response dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam mekanisme di balik phase response.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam mekanisme di balik phase response</li>
    <li>Pokok kegagalan model phase response pada subbab ini</li>
    <li>Kerangka: filter Kalman optimal secara statistik untuk derau Gaussian; kerangka kerja terkait: kutub diskrit stabil di dalam lingkaran satuan bidang-z</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: phase response dipahami mengikuti pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman — diskritisasi penahan orde nol (ZOH) menjembatani analog-digital. Pembaca dikenalkan pada kosakata pokoknya — phase response — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di mekanisme di balik phase response, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada phase response bertumpu pada pakem kelompok ini: gain Kalman tunak menyederhanakan implementasi. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal phase response dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi mekanisme di balik phase response diambil kasus yang memuat phase response, lalu phase response dikerjakan mengikuti pakem pengamat Luenberger menempatkan kutub estimasi sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data phase response dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga phase response harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini mekanisme di balik phase response dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Mekanisme phase response langkah demi langkah") dan subbab berikutnya ("Salah tafsir yang lazim mengenai phase response") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme phase response langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, phase response kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai phase response", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Kendali dan Instrumentasi, subbab ini menempati simpul yang menghubungkan mekanisme di balik phase response dengan pakem filter Kalman optimal secara statistik untuk derau Gaussian; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>D. Salah tafsir yang lazim mengenai phase response</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan phase response secara tepat dalam rangkaian mekanisme di balik phase response. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok phase response tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai phase response dalam mekanisme di balik phase response</li>
    <li>Kerangka: gain Kalman tunak menyederhanakan implementasi; dimensi hitung terkait: diskritisasi penahan orde nol (ZOH) menjembatani analog-digital</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti phase response sebagaimana dirumuskan pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman: filter Kalman optimal secara statistik untuk derau Gaussian. Unsur istilah yang menyusunnya (phase response) diurai lebih dulu, sebab kekeliruan pada mekanisme di balik phase response umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur phase response diringkas oleh pakem kelompok berikut: gain Kalman tunak menyederhanakan implementasi. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi phase response pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus phase response dari awal sampai akhir: rumusan soal, penerapan pakem kutub diskrit stabil di dalam lingkaran satuan bidang-z pada phase response, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data phase response yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang phase response dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini mekanisme di balik phase response dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model phase response") dan subbab berikutnya ("Pertanyaan terbuka terkait phase response") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model phase response" sebagai bekal masuk; tanpa bekal itu, phase response kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait phase response", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Kendali dan Instrumentasi ditopang oleh pakem diskritisasi penahan orde nol (ZOH) menjembatani analog-digital; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil phase response sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada phase response rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam mekanisme di balik phase response. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem gain Kalman tunak menyederhanakan implementasi, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>E. Pertanyaan terbuka terkait phase response</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan phase response secara tepat dalam rangkaian mekanisme di balik phase response. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok phase response tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait phase response dalam mekanisme di balik phase response</li>
    <li>Kerangka: diskritisasi penahan orde nol (ZOH) menjembatani analog-digital; dimensi hitung terkait: gain Kalman tunak menyederhanakan implementasi</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti phase response sebagaimana dirumuskan pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman: filter Kalman optimal secara statistik untuk derau Gaussian. Istilah penyusunnya — phase response — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam mekanisme di balik phase response. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur phase response diringkas oleh pakem kelompok berikut: kutub diskrit stabil di dalam lingkaran satuan bidang-z. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi phase response pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus phase response dari awal sampai akhir: rumusan soal, penerapan pakem gain Kalman tunak menyederhanakan implementasi pada phase response, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data phase response yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang phase response dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini mekanisme di balik phase response dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai phase response") dan subbab berikutnya ("Sejarah singkat pemahaman tentang phase response") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai phase response" sebagai bekal masuk; tanpa bekal itu, phase response kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang phase response", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Kendali dan Instrumentasi ditopang oleh pakem pengamat Luenberger menempatkan kutub estimasi; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil phase response sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>F. Sejarah singkat pemahaman tentang phase response</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan phase response secara tepat dalam rangkaian mekanisme di balik phase response. Pada akhir subbab, pembaca sanggup membedakan phase response dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam mekanisme di balik phase response.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang phase response dalam mekanisme di balik phase response</li>
    <li>Kerangka: dualitas: desain pengamat cermin desain kendali; dimensi hitung terkait: kutub diskrit stabil di dalam lingkaran satuan bidang-z</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti phase response sebagaimana dirumuskan pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman: dualitas: desain pengamat cermin desain kendali. Unsur istilah yang menyusunnya (phase response) diurai lebih dulu, sebab kekeliruan pada mekanisme di balik phase response umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur phase response diringkas oleh pakem kelompok berikut: gain Kalman tunak menyederhanakan implementasi. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi phase response pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus phase response dari awal sampai akhir: rumusan soal, penerapan pakem filter Kalman optimal secara statistik untuk derau Gaussian pada phase response, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data phase response yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang phase response dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam mekanisme di balik phase response. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait phase response") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait phase response" sebagai bekal masuk; tanpa bekal itu, phase response kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal mekanisme di balik phase response untuk dipakai pada bab berikutnya, "Teknik analisis terkait phase response". Kedudukan subbab ini pada cabang Sistem Kendali dan Instrumentasi ditopang oleh pakem pengamat Luenberger menempatkan kutub estimasi; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil phase response sebagai bahan mentahnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 13: Teknik analisis terkait phase response</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Filter Digital FIR dan IIR: Desain dan Implementasi" (Bidang Kelistrikan, cabang Sistem Kendali dan Instrumentasi, kelompok Kendali Digital, Estimasi, dan Filter Kalman). Isi bab bergerak melalui pengertian phase response dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar phase response; Mekanisme phase response langkah demi langkah; Batas keabsahan dan kegagalan model phase response. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan teknik analisis terkait phase response sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian phase response dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan phase response secara tepat dalam rangkaian teknik analisis terkait phase response. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok phase response tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian phase response dalam teknik analisis terkait phase response</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: filter Kalman optimal secara statistik untuk derau Gaussian; kerangka kerja terkait: diskritisasi penahan orde nol (ZOH) menjembatani analog-digital</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: phase response dipahami mengikuti pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman — dualitas: desain pengamat cermin desain kendali. Unsur istilah yang menyusunnya (phase response) diurai lebih dulu, sebab kekeliruan pada teknik analisis terkait phase response umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada phase response bertumpu pada pakem kelompok ini: pengamat Luenberger menempatkan kutub estimasi. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal phase response dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi teknik analisis terkait phase response diambil kasus yang memuat phase response, lalu phase response dikerjakan mengikuti pakem filter Kalman optimal secara statistik untuk derau Gaussian sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data phase response dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga phase response harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam teknik analisis terkait phase response. Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar phase response") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, phase response meletakkan bekal bagi seluruh rangkaian teknik analisis terkait phase response. Ke depan, hasilnya diteruskan ke "Besaran penentu dan hubungan dasar phase response", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Kendali dan Instrumentasi, subbab ini menempati simpul yang menghubungkan teknik analisis terkait phase response dengan pakem kutub diskrit stabil di dalam lingkaran satuan bidang-z; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar phase response</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan phase response secara tepat dalam rangkaian teknik analisis terkait phase response. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai phase response — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam teknik analisis terkait phase response</li>
    <li>Pokok hubungan dasar phase response pada subbab ini</li>
    <li>Kerangka: diskritisasi penahan orde nol (ZOH) menjembatani analog-digital; kerangka kerja terkait: kutub diskrit stabil di dalam lingkaran satuan bidang-z</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah phase response, dibaca persis dalam pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman: filter Kalman optimal secara statistik untuk derau Gaussian. Istilah penyusunnya — phase response — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam teknik analisis terkait phase response. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: kutub diskrit stabil di dalam lingkaran satuan bidang-z. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks phase response.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada phase response, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang teknik analisis terkait phase response yang memuat phase response: diketahui dan ditanyakan ditulis lebih dulu, pakem diskritisasi penahan orde nol (ZOH) menjembatani analog-digital diterapkan pada phase response baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada phase response diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada phase response, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini teknik analisis terkait phase response dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pengertian phase response dan kedudukannya dalam bab ini") dan subbab berikutnya ("Mekanisme phase response langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian phase response dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, phase response kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Mekanisme phase response langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Kendali dan Instrumentasi, pokok ini bertumpu pada pakem gain Kalman tunak menyederhanakan implementasi dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada phase response ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (kutub diskrit stabil di dalam lingkaran satuan bidang-z); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>C. Mekanisme phase response langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan phase response secara tepat dalam rangkaian teknik analisis terkait phase response. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil phase response dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme phase response langkah demi langkah dalam teknik analisis terkait phase response</li>
    <li>Kerangka: kutub diskrit stabil di dalam lingkaran satuan bidang-z; dimensi hitung terkait: filter Kalman optimal secara statistik untuk derau Gaussian</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti phase response sebagaimana dirumuskan pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman: filter Kalman optimal secara statistik untuk derau Gaussian. Istilah penyusunnya — phase response — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam teknik analisis terkait phase response. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur phase response diringkas oleh pakem kelompok berikut: pengamat Luenberger menempatkan kutub estimasi. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi phase response pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus phase response dari awal sampai akhir: rumusan soal, penerapan pakem diskritisasi penahan orde nol (ZOH) menjembatani analog-digital pada phase response, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data phase response yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang phase response dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam teknik analisis terkait phase response. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar phase response") dan subbab berikutnya ("Batas keabsahan dan kegagalan model phase response") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar phase response" sebagai bekal masuk; tanpa bekal itu, phase response kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model phase response", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Kendali dan Instrumentasi ditopang oleh pakem gain Kalman tunak menyederhanakan implementasi; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil phase response sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada phase response rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam teknik analisis terkait phase response. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem pengamat Luenberger menempatkan kutub estimasi, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>D. Batas keabsahan dan kegagalan model phase response</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan phase response secara tepat dalam rangkaian teknik analisis terkait phase response. Pada akhir subbab, pembaca sanggup membedakan phase response dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam teknik analisis terkait phase response.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam teknik analisis terkait phase response</li>
    <li>Pokok kegagalan model phase response pada subbab ini</li>
    <li>Kerangka: kutub diskrit stabil di dalam lingkaran satuan bidang-z; kerangka kerja terkait: pengamat Luenberger menempatkan kutub estimasi</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah phase response, dibaca persis dalam pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman: pengamat Luenberger menempatkan kutub estimasi. Istilah penyusunnya — phase response — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam teknik analisis terkait phase response. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: kutub diskrit stabil di dalam lingkaran satuan bidang-z. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks phase response.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada phase response, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang teknik analisis terkait phase response yang memuat phase response: diketahui dan ditanyakan ditulis lebih dulu, pakem dualitas: desain pengamat cermin desain kendali diterapkan pada phase response baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada phase response diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada phase response, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini teknik analisis terkait phase response dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Mekanisme phase response langkah demi langkah") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam phase response") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme phase response langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, phase response kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam phase response", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Kendali dan Instrumentasi, pokok ini bertumpu pada pakem filter Kalman optimal secara statistik untuk derau Gaussian dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>E. Perbandingan dengan pendekatan lain dalam phase response</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan phase response secara tepat dalam rangkaian teknik analisis terkait phase response. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil phase response dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam phase response dalam teknik analisis terkait phase response</li>
    <li>Kerangka: diskritisasi penahan orde nol (ZOH) menjembatani analog-digital; dimensi hitung terkait: filter Kalman optimal secara statistik untuk derau Gaussian</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: phase response dipahami mengikuti pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman — filter Kalman optimal secara statistik untuk derau Gaussian. Pembaca dikenalkan pada kosakata pokoknya — phase response — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di teknik analisis terkait phase response, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada phase response bertumpu pada pakem kelompok ini: kutub diskrit stabil di dalam lingkaran satuan bidang-z. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal phase response dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi teknik analisis terkait phase response diambil kasus yang memuat phase response, lalu phase response dikerjakan mengikuti pakem pengamat Luenberger menempatkan kutub estimasi sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data phase response dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga phase response harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam teknik analisis terkait phase response. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model phase response") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model phase response" sebagai bekal masuk; tanpa bekal itu, phase response kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal teknik analisis terkait phase response untuk dipakai pada bab berikutnya, "Pertanyaan terbuka seputar phase response". Dalam susunan cabang Sistem Kendali dan Instrumentasi, subbab ini menempati simpul yang menghubungkan teknik analisis terkait phase response dengan pakem gain Kalman tunak menyederhanakan implementasi; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 14: Pertanyaan terbuka seputar phase response</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Filter Digital FIR dan IIR: Desain dan Implementasi" (Bidang Kelistrikan, cabang Sistem Kendali dan Instrumentasi, kelompok Kendali Digital, Estimasi, dan Filter Kalman). Isi bab bergerak melalui besaran penentu dan hubungan dasar phase response; Mekanisme phase response langkah demi langkah; Batas keabsahan dan kegagalan model phase response; Perbandingan dengan pendekatan lain dalam phase response. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan pertanyaan terbuka seputar phase response sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar phase response</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan phase response secara tepat dalam rangkaian pertanyaan terbuka seputar phase response. Pada akhir subbab, pembaca sanggup membedakan phase response dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam pertanyaan terbuka seputar phase response.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam pertanyaan terbuka seputar phase response</li>
    <li>Pokok hubungan dasar phase response pada subbab ini</li>
    <li>Kerangka: dualitas: desain pengamat cermin desain kendali; kerangka kerja terkait: kutub diskrit stabil di dalam lingkaran satuan bidang-z</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah phase response, dibaca persis dalam pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman: gain Kalman tunak menyederhanakan implementasi. Pembaca dikenalkan pada kosakata pokoknya — phase response — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di pertanyaan terbuka seputar phase response, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: diskritisasi penahan orde nol (ZOH) menjembatani analog-digital. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks phase response.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada phase response, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang pertanyaan terbuka seputar phase response yang memuat phase response: diketahui dan ditanyakan ditulis lebih dulu, pakem filter Kalman optimal secara statistik untuk derau Gaussian diterapkan pada phase response baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada phase response diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada phase response, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini pertanyaan terbuka seputar phase response dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Mekanisme phase response langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, phase response meletakkan bekal bagi seluruh rangkaian pertanyaan terbuka seputar phase response. Ke depan, hasilnya diteruskan ke "Mekanisme phase response langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Kendali dan Instrumentasi, pokok ini bertumpu pada pakem kutub diskrit stabil di dalam lingkaran satuan bidang-z dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada phase response ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (diskritisasi penahan orde nol (ZOH) menjembatani analog-digital); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>B. Mekanisme phase response langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan phase response secara tepat dalam rangkaian pertanyaan terbuka seputar phase response. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil phase response dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme phase response langkah demi langkah dalam pertanyaan terbuka seputar phase response</li>
    <li>Kerangka: pengamat Luenberger menempatkan kutub estimasi; kerangka kerja terkait: dualitas: desain pengamat cermin desain kendali</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah phase response, dibaca persis dalam pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman: gain Kalman tunak menyederhanakan implementasi. Pembaca dikenalkan pada kosakata pokoknya — phase response — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di pertanyaan terbuka seputar phase response, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: filter Kalman optimal secara statistik untuk derau Gaussian. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks phase response.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada phase response, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang pertanyaan terbuka seputar phase response yang memuat phase response: diketahui dan ditanyakan ditulis lebih dulu, pakem pengamat Luenberger menempatkan kutub estimasi diterapkan pada phase response baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada phase response diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada phase response, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pertanyaan terbuka seputar phase response. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar phase response") dan subbab berikutnya ("Batas keabsahan dan kegagalan model phase response") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar phase response" sebagai bekal masuk; tanpa bekal itu, phase response kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model phase response", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Kendali dan Instrumentasi, pokok ini bertumpu pada pakem kutub diskrit stabil di dalam lingkaran satuan bidang-z dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada phase response ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (filter Kalman optimal secara statistik untuk derau Gaussian); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>C. Batas keabsahan dan kegagalan model phase response</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan phase response secara tepat dalam rangkaian pertanyaan terbuka seputar phase response. Pada akhir subbab, pembaca sanggup membedakan phase response dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam pertanyaan terbuka seputar phase response.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam pertanyaan terbuka seputar phase response</li>
    <li>Pokok kegagalan model phase response pada subbab ini</li>
    <li>Kerangka: pengamat Luenberger menempatkan kutub estimasi; dimensi hitung terkait: diskritisasi penahan orde nol (ZOH) menjembatani analog-digital</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: phase response dipahami mengikuti pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman — kutub diskrit stabil di dalam lingkaran satuan bidang-z. Istilah penyusunnya — phase response — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam pertanyaan terbuka seputar phase response. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada phase response bertumpu pada pakem kelompok ini: diskritisasi penahan orde nol (ZOH) menjembatani analog-digital. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal phase response dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi pertanyaan terbuka seputar phase response diambil kasus yang memuat phase response, lalu phase response dikerjakan mengikuti pakem filter Kalman optimal secara statistik untuk derau Gaussian sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data phase response dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga phase response harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini pertanyaan terbuka seputar phase response dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Mekanisme phase response langkah demi langkah") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam phase response") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme phase response langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, phase response kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam phase response", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Kendali dan Instrumentasi, subbab ini menempati simpul yang menghubungkan pertanyaan terbuka seputar phase response dengan pakem gain Kalman tunak menyederhanakan implementasi; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>D. Perbandingan dengan pendekatan lain dalam phase response</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan phase response secara tepat dalam rangkaian pertanyaan terbuka seputar phase response. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok phase response tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam phase response dalam pertanyaan terbuka seputar phase response</li>
    <li>Kerangka: gain Kalman tunak menyederhanakan implementasi; dimensi hitung terkait: kutub diskrit stabil di dalam lingkaran satuan bidang-z</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah phase response, dibaca persis dalam pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman: dualitas: desain pengamat cermin desain kendali. Istilah penyusunnya — phase response — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam pertanyaan terbuka seputar phase response. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: kutub diskrit stabil di dalam lingkaran satuan bidang-z. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks phase response.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada phase response, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang pertanyaan terbuka seputar phase response yang memuat phase response: diketahui dan ditanyakan ditulis lebih dulu, pakem filter Kalman optimal secara statistik untuk derau Gaussian diterapkan pada phase response baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada phase response diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada phase response, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pertanyaan terbuka seputar phase response. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model phase response") dan subbab berikutnya ("Sintesis sementara mengenai phase response") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model phase response" sebagai bekal masuk; tanpa bekal itu, phase response kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai phase response", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Kendali dan Instrumentasi, pokok ini bertumpu pada pakem pengamat Luenberger menempatkan kutub estimasi dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>E. Sintesis sementara mengenai phase response</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan phase response secara tepat dalam rangkaian pertanyaan terbuka seputar phase response. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai phase response — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai phase response dalam pertanyaan terbuka seputar phase response</li>
    <li>Kerangka: filter Kalman optimal secara statistik untuk derau Gaussian; kerangka kerja terkait: pengamat Luenberger menempatkan kutub estimasi</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti phase response sebagaimana dirumuskan pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman: kutub diskrit stabil di dalam lingkaran satuan bidang-z. Pembaca dikenalkan pada kosakata pokoknya — phase response — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di pertanyaan terbuka seputar phase response, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur phase response diringkas oleh pakem kelompok berikut: diskritisasi penahan orde nol (ZOH) menjembatani analog-digital. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi phase response pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus phase response dari awal sampai akhir: rumusan soal, penerapan pakem gain Kalman tunak menyederhanakan implementasi pada phase response, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data phase response yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang phase response dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini pertanyaan terbuka seputar phase response dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam phase response") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Perbandingan dengan pendekatan lain dalam phase response" sebagai bekal masuk; tanpa bekal itu, phase response kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal pertanyaan terbuka seputar phase response untuk dipakai pada bab berikutnya, "IIR filter (Butterworth, Chebyshev, elliptic)". Kedudukan subbab ini pada cabang Sistem Kendali dan Instrumentasi ditopang oleh pakem pengamat Luenberger menempatkan kutub estimasi; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil phase response sebagai bahan mentahnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 15: IIR filter (Butterworth, Chebyshev, elliptic)</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Filter Digital FIR dan IIR: Desain dan Implementasi" (Bidang Kelistrikan, cabang Sistem Kendali dan Instrumentasi, kelompok Kendali Digital, Estimasi, dan Filter Kalman). Isi bab bergerak melalui mekanisme IIR filter (Butterworth, Chebyshev, elliptic) langkah demi langkah; Penerapan IIR filter (Butterworth, Chebyshev, elliptic) pada kasus nyata; Batas keabsahan dan kegagalan model IIR filter (Butterworth, Chebyshev, elliptic); Salah tafsir yang lazim mengenai IIR filter (Butterworth, Chebyshev, elliptic). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan IIR filter (Butterworth, Chebyshev, elliptic) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Mekanisme IIR filter (Butterworth, Chebyshev, elliptic) langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan IIR filter (Butterworth, Chebyshev, elliptic) secara tepat dalam rangkaian IIR filter (Butterworth, Chebyshev, elliptic). Pada akhir subbab, pembaca sanggup membedakan IIR filter (Butterworth dari chebyshev dan memilih pendekatan yang tepat untuk masing-masing di dalam IIR filter (Butterworth, Chebyshev, elliptic).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme IIR filter (Butterworth dalam IIR filter (Butterworth, Chebyshev, elliptic)</li>
    <li>Pokok chebyshev pada subbab ini</li>
    <li>Pokok elliptic) langkah demi langkah pada subbab ini</li>
    <li>Kerangka: diskritisasi penahan orde nol (ZOH) menjembatani analog-digital; dimensi hitung terkait: pengamat Luenberger menempatkan kutub estimasi</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah IIR filter (Butterworth, Chebyshev, elliptic), dibaca persis dalam pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman: filter Kalman optimal secara statistik untuk derau Gaussian. Pembaca dikenalkan pada kosakata pokoknya — IIR filter (Butterworth; chebyshev; elliptic) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di IIR filter (Butterworth, Chebyshev, elliptic), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: diskritisasi penahan orde nol (ZOH) menjembatani analog-digital. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks IIR filter (Butterworth, Chebyshev, elliptic).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada IIR filter (Butterworth, Chebyshev, elliptic), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang IIR filter (Butterworth, Chebyshev, elliptic) yang memuat IIR filter (Butterworth: diketahui dan ditanyakan ditulis lebih dulu, pakem pengamat Luenberger menempatkan kutub estimasi diterapkan pada IIR filter (Butterworth, Chebyshev, elliptic) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada IIR filter (Butterworth diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada IIR filter (Butterworth, Chebyshev, elliptic), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam IIR filter (Butterworth, Chebyshev, elliptic). Ruang subbab berikutnya ("Penerapan IIR filter (Butterworth, Chebyshev, elliptic) pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, IIR filter (Butterworth, Chebyshev, elliptic) meletakkan bekal bagi seluruh rangkaian IIR filter (Butterworth, Chebyshev, elliptic). Ke depan, hasilnya diteruskan ke "Penerapan IIR filter (Butterworth, Chebyshev, elliptic) pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Kendali dan Instrumentasi, pokok ini bertumpu pada pakem dualitas: desain pengamat cermin desain kendali dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada IIR filter (Butterworth, Chebyshev, elliptic) ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (diskritisasi penahan orde nol (ZOH) menjembatani analog-digital); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>B. Penerapan IIR filter (Butterworth, Chebyshev, elliptic) pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan IIR filter (Butterworth, Chebyshev, elliptic) secara tepat dalam rangkaian IIR filter (Butterworth, Chebyshev, elliptic). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil IIR filter (Butterworth dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan IIR filter (Butterworth dalam IIR filter (Butterworth, Chebyshev, elliptic)</li>
    <li>Pokok chebyshev pada subbab ini</li>
    <li>Pokok elliptic) pada kasus nyata pada subbab ini</li>
    <li>Kerangka: gain Kalman tunak menyederhanakan implementasi; dimensi hitung terkait: dualitas: desain pengamat cermin desain kendali</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: IIR filter (Butterworth, Chebyshev, elliptic) dipahami mengikuti pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman — filter Kalman optimal secara statistik untuk derau Gaussian. Istilah penyusunnya — IIR filter (Butterworth; chebyshev; elliptic) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam IIR filter (Butterworth, Chebyshev, elliptic). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada IIR filter (Butterworth, Chebyshev, elliptic) bertumpu pada pakem kelompok ini: gain Kalman tunak menyederhanakan implementasi. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal IIR filter (Butterworth, Chebyshev, elliptic) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi IIR filter (Butterworth, Chebyshev, elliptic) diambil kasus yang memuat IIR filter (Butterworth, lalu IIR filter (Butterworth, Chebyshev, elliptic) dikerjakan mengikuti pakem dualitas: desain pengamat cermin desain kendali sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data IIR filter (Butterworth dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga IIR filter (Butterworth, Chebyshev, elliptic) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam IIR filter (Butterworth, Chebyshev, elliptic). Ruang subbab sebelumnya ("Mekanisme IIR filter (Butterworth, Chebyshev, elliptic) langkah demi langkah") dan subbab berikutnya ("Batas keabsahan dan kegagalan model IIR filter (Butterworth, Chebyshev, elliptic)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme IIR filter (Butterworth, Chebyshev, elliptic) langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, IIR filter (Butterworth, Chebyshev, elliptic) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model IIR filter (Butterworth, Chebyshev, elliptic)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Kendali dan Instrumentasi, subbab ini menempati simpul yang menghubungkan IIR filter (Butterworth, Chebyshev, elliptic) dengan pakem pengamat Luenberger menempatkan kutub estimasi; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada IIR filter (Butterworth, Chebyshev, elliptic), kekeliruan khas pembaca adalah tertukar antara IIR filter (Butterworth dan chebyshev, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>C. Batas keabsahan dan kegagalan model IIR filter (Butterworth, Chebyshev, elliptic)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan IIR filter (Butterworth, Chebyshev, elliptic) secara tepat dalam rangkaian IIR filter (Butterworth, Chebyshev, elliptic). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai IIR filter (Butterworth — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam IIR filter (Butterworth, Chebyshev, elliptic)</li>
    <li>Pokok kegagalan model IIR filter (Butterworth pada subbab ini</li>
    <li>Pokok chebyshev pada subbab ini</li>
    <li>Kerangka: gain Kalman tunak menyederhanakan implementasi; kerangka kerja terkait: diskritisasi penahan orde nol (ZOH) menjembatani analog-digital</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah IIR filter (Butterworth, Chebyshev, elliptic), dibaca persis dalam pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman: filter Kalman optimal secara statistik untuk derau Gaussian. Unsur istilah yang menyusunnya (IIR filter (Butterworth; chebyshev; elliptic)) diurai lebih dulu, sebab kekeliruan pada IIR filter (Butterworth, Chebyshev, elliptic) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: gain Kalman tunak menyederhanakan implementasi. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks IIR filter (Butterworth, Chebyshev, elliptic).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada IIR filter (Butterworth, Chebyshev, elliptic), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang IIR filter (Butterworth, Chebyshev, elliptic) yang memuat IIR filter (Butterworth: diketahui dan ditanyakan ditulis lebih dulu, pakem diskritisasi penahan orde nol (ZOH) menjembatani analog-digital diterapkan pada IIR filter (Butterworth, Chebyshev, elliptic) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada IIR filter (Butterworth diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada IIR filter (Butterworth, Chebyshev, elliptic), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam IIR filter (Butterworth, Chebyshev, elliptic). Ruang subbab sebelumnya ("Penerapan IIR filter (Butterworth, Chebyshev, elliptic) pada kasus nyata") dan subbab berikutnya ("Salah tafsir yang lazim mengenai IIR filter (Butterworth, Chebyshev, elliptic)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan IIR filter (Butterworth, Chebyshev, elliptic) pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, IIR filter (Butterworth, Chebyshev, elliptic) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai IIR filter (Butterworth, Chebyshev, elliptic)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Kendali dan Instrumentasi, pokok ini bertumpu pada pakem kutub diskrit stabil di dalam lingkaran satuan bidang-z dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>D. Salah tafsir yang lazim mengenai IIR filter (Butterworth, Chebyshev, elliptic)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan IIR filter (Butterworth, Chebyshev, elliptic) secara tepat dalam rangkaian IIR filter (Butterworth, Chebyshev, elliptic). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok IIR filter (Butterworth tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai IIR filter (Butterworth dalam IIR filter (Butterworth, Chebyshev, elliptic)</li>
    <li>Pokok chebyshev pada subbab ini</li>
    <li>Pokok elliptic) pada subbab ini</li>
    <li>Kerangka: kutub diskrit stabil di dalam lingkaran satuan bidang-z; kerangka kerja terkait: filter Kalman optimal secara statistik untuk derau Gaussian</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: IIR filter (Butterworth, Chebyshev, elliptic) dipahami mengikuti pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman — filter Kalman optimal secara statistik untuk derau Gaussian. Unsur istilah yang menyusunnya (IIR filter (Butterworth; chebyshev; elliptic)) diurai lebih dulu, sebab kekeliruan pada IIR filter (Butterworth, Chebyshev, elliptic) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada IIR filter (Butterworth, Chebyshev, elliptic) bertumpu pada pakem kelompok ini: diskritisasi penahan orde nol (ZOH) menjembatani analog-digital. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal IIR filter (Butterworth, Chebyshev, elliptic) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi IIR filter (Butterworth, Chebyshev, elliptic) diambil kasus yang memuat IIR filter (Butterworth, lalu IIR filter (Butterworth, Chebyshev, elliptic) dikerjakan mengikuti pakem pengamat Luenberger menempatkan kutub estimasi sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data IIR filter (Butterworth dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga IIR filter (Butterworth, Chebyshev, elliptic) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam IIR filter (Butterworth, Chebyshev, elliptic). Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model IIR filter (Butterworth, Chebyshev, elliptic)") dan subbab berikutnya ("Pertanyaan terbuka terkait IIR filter (Butterworth, Chebyshev, elliptic)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model IIR filter (Butterworth, Chebyshev, elliptic)" sebagai bekal masuk; tanpa bekal itu, IIR filter (Butterworth, Chebyshev, elliptic) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait IIR filter (Butterworth, Chebyshev, elliptic)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Kendali dan Instrumentasi, subbab ini menempati simpul yang menghubungkan IIR filter (Butterworth, Chebyshev, elliptic) dengan pakem gain Kalman tunak menyederhanakan implementasi; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada IIR filter (Butterworth, Chebyshev, elliptic), kekeliruan khas pembaca adalah tertukar antara IIR filter (Butterworth dan chebyshev, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>E. Pertanyaan terbuka terkait IIR filter (Butterworth, Chebyshev, elliptic)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan IIR filter (Butterworth, Chebyshev, elliptic) secara tepat dalam rangkaian IIR filter (Butterworth, Chebyshev, elliptic). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai IIR filter (Butterworth — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait IIR filter (Butterworth dalam IIR filter (Butterworth, Chebyshev, elliptic)</li>
    <li>Pokok chebyshev pada subbab ini</li>
    <li>Pokok elliptic) pada subbab ini</li>
    <li>Kerangka: pengamat Luenberger menempatkan kutub estimasi; dimensi hitung terkait: dualitas: desain pengamat cermin desain kendali</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah IIR filter (Butterworth, Chebyshev, elliptic), dibaca persis dalam pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman: filter Kalman optimal secara statistik untuk derau Gaussian. Istilah penyusunnya — IIR filter (Butterworth; chebyshev; elliptic) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam IIR filter (Butterworth, Chebyshev, elliptic). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: pengamat Luenberger menempatkan kutub estimasi. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks IIR filter (Butterworth, Chebyshev, elliptic).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada IIR filter (Butterworth, Chebyshev, elliptic), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang IIR filter (Butterworth, Chebyshev, elliptic) yang memuat IIR filter (Butterworth: diketahui dan ditanyakan ditulis lebih dulu, pakem diskritisasi penahan orde nol (ZOH) menjembatani analog-digital diterapkan pada IIR filter (Butterworth, Chebyshev, elliptic) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada IIR filter (Butterworth diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada IIR filter (Butterworth, Chebyshev, elliptic), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam IIR filter (Butterworth, Chebyshev, elliptic). Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai IIR filter (Butterworth, Chebyshev, elliptic)") dan subbab berikutnya ("Sejarah singkat pemahaman tentang IIR filter (Butterworth, Chebyshev, elliptic)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai IIR filter (Butterworth, Chebyshev, elliptic)" sebagai bekal masuk; tanpa bekal itu, IIR filter (Butterworth, Chebyshev, elliptic) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang IIR filter (Butterworth, Chebyshev, elliptic)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Kendali dan Instrumentasi, pokok ini bertumpu pada pakem gain Kalman tunak menyederhanakan implementasi dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>F. Sejarah singkat pemahaman tentang IIR filter (Butterworth, Chebyshev, elliptic)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan IIR filter (Butterworth, Chebyshev, elliptic) secara tepat dalam rangkaian IIR filter (Butterworth, Chebyshev, elliptic). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai IIR filter (Butterworth — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang IIR filter (Butterworth dalam IIR filter (Butterworth, Chebyshev, elliptic)</li>
    <li>Pokok chebyshev pada subbab ini</li>
    <li>Pokok elliptic) pada subbab ini</li>
    <li>Kerangka: filter Kalman optimal secara statistik untuk derau Gaussian; dimensi hitung terkait: gain Kalman tunak menyederhanakan implementasi</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: IIR filter (Butterworth, Chebyshev, elliptic) dipahami mengikuti pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman — filter Kalman optimal secara statistik untuk derau Gaussian. Unsur istilah yang menyusunnya (IIR filter (Butterworth; chebyshev; elliptic)) diurai lebih dulu, sebab kekeliruan pada IIR filter (Butterworth, Chebyshev, elliptic) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada IIR filter (Butterworth, Chebyshev, elliptic) bertumpu pada pakem kelompok ini: diskritisasi penahan orde nol (ZOH) menjembatani analog-digital. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal IIR filter (Butterworth, Chebyshev, elliptic) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi IIR filter (Butterworth, Chebyshev, elliptic) diambil kasus yang memuat IIR filter (Butterworth, lalu IIR filter (Butterworth, Chebyshev, elliptic) dikerjakan mengikuti pakem dualitas: desain pengamat cermin desain kendali sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data IIR filter (Butterworth dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga IIR filter (Butterworth, Chebyshev, elliptic) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini IIR filter (Butterworth, Chebyshev, elliptic) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait IIR filter (Butterworth, Chebyshev, elliptic)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait IIR filter (Butterworth, Chebyshev, elliptic)" sebagai bekal masuk; tanpa bekal itu, IIR filter (Butterworth, Chebyshev, elliptic) kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal IIR filter (Butterworth, Chebyshev, elliptic) untuk dipakai pada bab berikutnya, "Salah tafsir yang lazim tentang FIR filter (moving average, window method)". Dalam susunan cabang Sistem Kendali dan Instrumentasi, subbab ini menempati simpul yang menghubungkan IIR filter (Butterworth, Chebyshev, elliptic) dengan pakem pengamat Luenberger menempatkan kutub estimasi; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 16: Salah tafsir yang lazim tentang FIR filter (moving average, window method)</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Filter Digital FIR dan IIR: Desain dan Implementasi" (Bidang Kelistrikan, cabang Sistem Kendali dan Instrumentasi, kelompok Kendali Digital, Estimasi, dan Filter Kalman). Isi bab bergerak melalui bukti, data, dan contoh pendukung FIR filter (moving average, window method); Salah tafsir yang lazim mengenai FIR filter (moving average, window method); Pertanyaan terbuka terkait FIR filter (moving average, window method); Sejarah singkat pemahaman tentang FIR filter (moving average, window method). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan salah tafsir yang lazim tentang FIR filter (moving average, window method) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Bukti, data, dan contoh pendukung FIR filter (moving average, window method)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan FIR filter (moving average, window method) secara tepat dalam rangkaian salah tafsir yang lazim tentang FIR filter (moving average, window method). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok FIR filter (moving average tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam salah tafsir yang lazim tentang FIR filter (moving average, window method)</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung FIR filter (moving average pada subbab ini</li>
    <li>Kerangka: dualitas: desain pengamat cermin desain kendali; kerangka kerja terkait: diskritisasi penahan orde nol (ZOH) menjembatani analog-digital</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: FIR filter (moving average, window method) dipahami mengikuti pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman — filter Kalman optimal secara statistik untuk derau Gaussian. Unsur istilah yang menyusunnya (FIR filter (moving average; window method)) diurai lebih dulu, sebab kekeliruan pada salah tafsir yang lazim tentang FIR filter (moving average, window method) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada FIR filter (moving average, window method) bertumpu pada pakem kelompok ini: kutub diskrit stabil di dalam lingkaran satuan bidang-z. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal FIR filter (moving average, window method) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi salah tafsir yang lazim tentang FIR filter (moving average, window method) diambil kasus yang memuat FIR filter (moving average, lalu FIR filter (moving average, window method) dikerjakan mengikuti pakem dualitas: desain pengamat cermin desain kendali sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data FIR filter (moving average dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga FIR filter (moving average, window method) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini salah tafsir yang lazim tentang FIR filter (moving average, window method) dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Salah tafsir yang lazim mengenai FIR filter (moving average, window method)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, FIR filter (moving average, window method) meletakkan bekal bagi seluruh rangkaian salah tafsir yang lazim tentang FIR filter (moving average, window method). Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai FIR filter (moving average, window method)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Kendali dan Instrumentasi, subbab ini menempati simpul yang menghubungkan salah tafsir yang lazim tentang FIR filter (moving average, window method) dengan pakem gain Kalman tunak menyederhanakan implementasi; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>B. Salah tafsir yang lazim mengenai FIR filter (moving average, window method)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan FIR filter (moving average, window method) secara tepat dalam rangkaian salah tafsir yang lazim tentang FIR filter (moving average, window method). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai FIR filter (moving average — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai FIR filter (moving average dalam salah tafsir yang lazim tentang FIR filter (moving average, window method)</li>
    <li>Pokok window method) pada subbab ini</li>
    <li>Kerangka: gain Kalman tunak menyederhanakan implementasi; dimensi hitung terkait: pengamat Luenberger menempatkan kutub estimasi</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti FIR filter (moving average, window method) sebagaimana dirumuskan pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman: filter Kalman optimal secara statistik untuk derau Gaussian. Unsur istilah yang menyusunnya (FIR filter (moving average; window method)) diurai lebih dulu, sebab kekeliruan pada salah tafsir yang lazim tentang FIR filter (moving average, window method) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur FIR filter (moving average, window method) diringkas oleh pakem kelompok berikut: kutub diskrit stabil di dalam lingkaran satuan bidang-z. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi FIR filter (moving average, window method) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus FIR filter (moving average dari awal sampai akhir: rumusan soal, penerapan pakem pengamat Luenberger menempatkan kutub estimasi pada FIR filter (moving average, window method), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data FIR filter (moving average yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang FIR filter (moving average, window method) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam salah tafsir yang lazim tentang FIR filter (moving average, window method). Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung FIR filter (moving average, window method)") dan subbab berikutnya ("Pertanyaan terbuka terkait FIR filter (moving average, window method)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung FIR filter (moving average, window method)" sebagai bekal masuk; tanpa bekal itu, FIR filter (moving average, window method) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait FIR filter (moving average, window method)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Kendali dan Instrumentasi ditopang oleh pakem dualitas: desain pengamat cermin desain kendali; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil FIR filter (moving average, window method) sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada FIR filter (moving average, window method) rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam salah tafsir yang lazim tentang FIR filter (moving average, window method). Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem kutub diskrit stabil di dalam lingkaran satuan bidang-z, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>C. Pertanyaan terbuka terkait FIR filter (moving average, window method)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan FIR filter (moving average, window method) secara tepat dalam rangkaian salah tafsir yang lazim tentang FIR filter (moving average, window method). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil FIR filter (moving average dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait FIR filter (moving average dalam salah tafsir yang lazim tentang FIR filter (moving average, window method)</li>
    <li>Pokok window method) pada subbab ini</li>
    <li>Kerangka: dualitas: desain pengamat cermin desain kendali; kerangka kerja terkait: kutub diskrit stabil di dalam lingkaran satuan bidang-z</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: FIR filter (moving average, window method) dipahami mengikuti pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman — filter Kalman optimal secara statistik untuk derau Gaussian. Unsur istilah yang menyusunnya (FIR filter (moving average; window method)) diurai lebih dulu, sebab kekeliruan pada salah tafsir yang lazim tentang FIR filter (moving average, window method) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada FIR filter (moving average, window method) bertumpu pada pakem kelompok ini: kutub diskrit stabil di dalam lingkaran satuan bidang-z. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal FIR filter (moving average, window method) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi salah tafsir yang lazim tentang FIR filter (moving average, window method) diambil kasus yang memuat FIR filter (moving average, lalu FIR filter (moving average, window method) dikerjakan mengikuti pakem pengamat Luenberger menempatkan kutub estimasi sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data FIR filter (moving average dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga FIR filter (moving average, window method) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam salah tafsir yang lazim tentang FIR filter (moving average, window method). Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai FIR filter (moving average, window method)") dan subbab berikutnya ("Sejarah singkat pemahaman tentang FIR filter (moving average, window method)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai FIR filter (moving average, window method)" sebagai bekal masuk; tanpa bekal itu, FIR filter (moving average, window method) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang FIR filter (moving average, window method)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Kendali dan Instrumentasi, subbab ini menempati simpul yang menghubungkan salah tafsir yang lazim tentang FIR filter (moving average, window method) dengan pakem gain Kalman tunak menyederhanakan implementasi; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>D. Sejarah singkat pemahaman tentang FIR filter (moving average, window method)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan FIR filter (moving average, window method) secara tepat dalam rangkaian salah tafsir yang lazim tentang FIR filter (moving average, window method). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil FIR filter (moving average dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang FIR filter (moving average dalam salah tafsir yang lazim tentang FIR filter (moving average, window method)</li>
    <li>Pokok window method) pada subbab ini</li>
    <li>Kerangka: pengamat Luenberger menempatkan kutub estimasi; kerangka kerja terkait: gain Kalman tunak menyederhanakan implementasi</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti FIR filter (moving average, window method) sebagaimana dirumuskan pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman: filter Kalman optimal secara statistik untuk derau Gaussian. Pembaca dikenalkan pada kosakata pokoknya — FIR filter (moving average; window method) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di salah tafsir yang lazim tentang FIR filter (moving average, window method), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur FIR filter (moving average, window method) diringkas oleh pakem kelompok berikut: diskritisasi penahan orde nol (ZOH) menjembatani analog-digital. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi FIR filter (moving average, window method) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus FIR filter (moving average dari awal sampai akhir: rumusan soal, penerapan pakem kutub diskrit stabil di dalam lingkaran satuan bidang-z pada FIR filter (moving average, window method), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data FIR filter (moving average yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang FIR filter (moving average, window method) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini salah tafsir yang lazim tentang FIR filter (moving average, window method) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait FIR filter (moving average, window method)") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam FIR filter (moving average, window method)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait FIR filter (moving average, window method)" sebagai bekal masuk; tanpa bekal itu, FIR filter (moving average, window method) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam FIR filter (moving average, window method)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Kendali dan Instrumentasi ditopang oleh pakem dualitas: desain pengamat cermin desain kendali; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil FIR filter (moving average, window method) sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>E. Perbandingan dengan pendekatan lain dalam FIR filter (moving average, window method)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan FIR filter (moving average, window method) secara tepat dalam rangkaian salah tafsir yang lazim tentang FIR filter (moving average, window method). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil FIR filter (moving average dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam FIR filter (moving average dalam salah tafsir yang lazim tentang FIR filter (moving average, window method)</li>
    <li>Pokok window method) pada subbab ini</li>
    <li>Kerangka: diskritisasi penahan orde nol (ZOH) menjembatani analog-digital; dimensi hitung terkait: filter Kalman optimal secara statistik untuk derau Gaussian</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: FIR filter (moving average, window method) dipahami mengikuti pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman — filter Kalman optimal secara statistik untuk derau Gaussian. Istilah penyusunnya — FIR filter (moving average; window method) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam salah tafsir yang lazim tentang FIR filter (moving average, window method). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada FIR filter (moving average, window method) bertumpu pada pakem kelompok ini: diskritisasi penahan orde nol (ZOH) menjembatani analog-digital. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal FIR filter (moving average, window method) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi salah tafsir yang lazim tentang FIR filter (moving average, window method) diambil kasus yang memuat FIR filter (moving average, lalu FIR filter (moving average, window method) dikerjakan mengikuti pakem pengamat Luenberger menempatkan kutub estimasi sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data FIR filter (moving average dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga FIR filter (moving average, window method) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam salah tafsir yang lazim tentang FIR filter (moving average, window method). Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang FIR filter (moving average, window method)") dan subbab berikutnya ("Sintesis sementara mengenai FIR filter (moving average, window method)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang FIR filter (moving average, window method)" sebagai bekal masuk; tanpa bekal itu, FIR filter (moving average, window method) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai FIR filter (moving average, window method)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Kendali dan Instrumentasi, subbab ini menempati simpul yang menghubungkan salah tafsir yang lazim tentang FIR filter (moving average, window method) dengan pakem gain Kalman tunak menyederhanakan implementasi; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>F. Sintesis sementara mengenai FIR filter (moving average, window method)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan FIR filter (moving average, window method) secara tepat dalam rangkaian salah tafsir yang lazim tentang FIR filter (moving average, window method). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok FIR filter (moving average tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai FIR filter (moving average dalam salah tafsir yang lazim tentang FIR filter (moving average, window method)</li>
    <li>Pokok window method) pada subbab ini</li>
    <li>Kerangka: dualitas: desain pengamat cermin desain kendali; dimensi hitung terkait: kutub diskrit stabil di dalam lingkaran satuan bidang-z</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah FIR filter (moving average, window method), dibaca persis dalam pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman: filter Kalman optimal secara statistik untuk derau Gaussian. Pembaca dikenalkan pada kosakata pokoknya — FIR filter (moving average; window method) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di salah tafsir yang lazim tentang FIR filter (moving average, window method), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: pengamat Luenberger menempatkan kutub estimasi. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks FIR filter (moving average, window method).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada FIR filter (moving average, window method), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang salah tafsir yang lazim tentang FIR filter (moving average, window method) yang memuat FIR filter (moving average: diketahui dan ditanyakan ditulis lebih dulu, pakem kutub diskrit stabil di dalam lingkaran satuan bidang-z diterapkan pada FIR filter (moving average, window method) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada FIR filter (moving average diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada FIR filter (moving average, window method), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam salah tafsir yang lazim tentang FIR filter (moving average, window method). Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam FIR filter (moving average, window method)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Perbandingan dengan pendekatan lain dalam FIR filter (moving average, window method)" sebagai bekal masuk; tanpa bekal itu, FIR filter (moving average, window method) kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal salah tafsir yang lazim tentang FIR filter (moving average, window method) untuk dipakai pada bab berikutnya, "Perbandingan pendekatan dalam memahami bilinear transform". Pada peta cabang Sistem Kendali dan Instrumentasi, pokok ini bertumpu pada pakem dualitas: desain pengamat cermin desain kendali dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 17: Perbandingan pendekatan dalam memahami bilinear transform</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Filter Digital FIR dan IIR: Desain dan Implementasi" (Bidang Kelistrikan, cabang Sistem Kendali dan Instrumentasi, kelompok Kendali Digital, Estimasi, dan Filter Kalman). Isi bab bergerak melalui pengertian bilinear transform dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar bilinear transform; Bukti, data, dan contoh pendukung bilinear transform; Salah tafsir yang lazim mengenai bilinear transform. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan perbandingan pendekatan dalam memahami bilinear transform sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian bilinear transform dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan bilinear transform secara tepat dalam rangkaian perbandingan pendekatan dalam memahami bilinear transform. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai bilinear transform — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian bilinear transform dalam perbandingan pendekatan dalam memahami bilinear transform</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: diskritisasi penahan orde nol (ZOH) menjembatani analog-digital; dimensi hitung terkait: filter Kalman optimal secara statistik untuk derau Gaussian</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti bilinear transform sebagaimana dirumuskan pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman: filter Kalman optimal secara statistik untuk derau Gaussian. Istilah penyusunnya — bilinear transform — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam perbandingan pendekatan dalam memahami bilinear transform. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur bilinear transform diringkas oleh pakem kelompok berikut: pengamat Luenberger menempatkan kutub estimasi. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi bilinear transform pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus bilinear transform dari awal sampai akhir: rumusan soal, penerapan pakem gain Kalman tunak menyederhanakan implementasi pada bilinear transform, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data bilinear transform yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang bilinear transform dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam perbandingan pendekatan dalam memahami bilinear transform. Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar bilinear transform") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, bilinear transform meletakkan bekal bagi seluruh rangkaian perbandingan pendekatan dalam memahami bilinear transform. Ke depan, hasilnya diteruskan ke "Besaran penentu dan hubungan dasar bilinear transform", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Kendali dan Instrumentasi ditopang oleh pakem kutub diskrit stabil di dalam lingkaran satuan bidang-z; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil bilinear transform sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar bilinear transform</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan bilinear transform secara tepat dalam rangkaian perbandingan pendekatan dalam memahami bilinear transform. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil bilinear transform dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam perbandingan pendekatan dalam memahami bilinear transform</li>
    <li>Pokok hubungan dasar bilinear transform pada subbab ini</li>
    <li>Kerangka: pengamat Luenberger menempatkan kutub estimasi; kerangka kerja terkait: kutub diskrit stabil di dalam lingkaran satuan bidang-z</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah bilinear transform, dibaca persis dalam pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman: filter Kalman optimal secara statistik untuk derau Gaussian. Istilah penyusunnya — bilinear transform — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam perbandingan pendekatan dalam memahami bilinear transform. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: dualitas: desain pengamat cermin desain kendali. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks bilinear transform.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada bilinear transform, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang perbandingan pendekatan dalam memahami bilinear transform yang memuat bilinear transform: diketahui dan ditanyakan ditulis lebih dulu, pakem kutub diskrit stabil di dalam lingkaran satuan bidang-z diterapkan pada bilinear transform baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada bilinear transform diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada bilinear transform, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam perbandingan pendekatan dalam memahami bilinear transform. Ruang subbab sebelumnya ("Pengertian bilinear transform dan kedudukannya dalam bab ini") dan subbab berikutnya ("Bukti, data, dan contoh pendukung bilinear transform") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian bilinear transform dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, bilinear transform kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung bilinear transform", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Kendali dan Instrumentasi, pokok ini bertumpu pada pakem gain Kalman tunak menyederhanakan implementasi dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada bilinear transform ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (dualitas: desain pengamat cermin desain kendali); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>C. Bukti, data, dan contoh pendukung bilinear transform</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan bilinear transform secara tepat dalam rangkaian perbandingan pendekatan dalam memahami bilinear transform. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil bilinear transform dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam perbandingan pendekatan dalam memahami bilinear transform</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung bilinear transform pada subbab ini</li>
    <li>Kerangka: gain Kalman tunak menyederhanakan implementasi; kerangka kerja terkait: kutub diskrit stabil di dalam lingkaran satuan bidang-z</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah bilinear transform, dibaca persis dalam pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman: gain Kalman tunak menyederhanakan implementasi. Pembaca dikenalkan pada kosakata pokoknya — bilinear transform — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di perbandingan pendekatan dalam memahami bilinear transform, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: pengamat Luenberger menempatkan kutub estimasi. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks bilinear transform.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada bilinear transform, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang perbandingan pendekatan dalam memahami bilinear transform yang memuat bilinear transform: diketahui dan ditanyakan ditulis lebih dulu, pakem kutub diskrit stabil di dalam lingkaran satuan bidang-z diterapkan pada bilinear transform baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada bilinear transform diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada bilinear transform, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini perbandingan pendekatan dalam memahami bilinear transform dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar bilinear transform") dan subbab berikutnya ("Salah tafsir yang lazim mengenai bilinear transform") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar bilinear transform" sebagai bekal masuk; tanpa bekal itu, bilinear transform kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai bilinear transform", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Kendali dan Instrumentasi, pokok ini bertumpu pada pakem diskritisasi penahan orde nol (ZOH) menjembatani analog-digital dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>D. Salah tafsir yang lazim mengenai bilinear transform</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan bilinear transform secara tepat dalam rangkaian perbandingan pendekatan dalam memahami bilinear transform. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok bilinear transform tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai bilinear transform dalam perbandingan pendekatan dalam memahami bilinear transform</li>
    <li>Kerangka: pengamat Luenberger menempatkan kutub estimasi; kerangka kerja terkait: gain Kalman tunak menyederhanakan implementasi</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti bilinear transform sebagaimana dirumuskan pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman: diskritisasi penahan orde nol (ZOH) menjembatani analog-digital. Istilah penyusunnya — bilinear transform — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam perbandingan pendekatan dalam memahami bilinear transform. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur bilinear transform diringkas oleh pakem kelompok berikut: gain Kalman tunak menyederhanakan implementasi. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi bilinear transform pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus bilinear transform dari awal sampai akhir: rumusan soal, penerapan pakem pengamat Luenberger menempatkan kutub estimasi pada bilinear transform, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data bilinear transform yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang bilinear transform dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam perbandingan pendekatan dalam memahami bilinear transform. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung bilinear transform") dan subbab berikutnya ("Pertanyaan terbuka terkait bilinear transform") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung bilinear transform" sebagai bekal masuk; tanpa bekal itu, bilinear transform kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait bilinear transform", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Kendali dan Instrumentasi ditopang oleh pakem kutub diskrit stabil di dalam lingkaran satuan bidang-z; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil bilinear transform sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada bilinear transform rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam perbandingan pendekatan dalam memahami bilinear transform. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem gain Kalman tunak menyederhanakan implementasi, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>E. Pertanyaan terbuka terkait bilinear transform</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan bilinear transform secara tepat dalam rangkaian perbandingan pendekatan dalam memahami bilinear transform. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok bilinear transform tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait bilinear transform dalam perbandingan pendekatan dalam memahami bilinear transform</li>
    <li>Kerangka: pengamat Luenberger menempatkan kutub estimasi; dimensi hitung terkait: dualitas: desain pengamat cermin desain kendali</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah bilinear transform, dibaca persis dalam pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman: dualitas: desain pengamat cermin desain kendali. Unsur istilah yang menyusunnya (bilinear transform) diurai lebih dulu, sebab kekeliruan pada perbandingan pendekatan dalam memahami bilinear transform umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: kutub diskrit stabil di dalam lingkaran satuan bidang-z. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks bilinear transform.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada bilinear transform, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang perbandingan pendekatan dalam memahami bilinear transform yang memuat bilinear transform: diketahui dan ditanyakan ditulis lebih dulu, pakem pengamat Luenberger menempatkan kutub estimasi diterapkan pada bilinear transform baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada bilinear transform diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada bilinear transform, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini perbandingan pendekatan dalam memahami bilinear transform dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai bilinear transform") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan bilinear transform") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai bilinear transform" sebagai bekal masuk; tanpa bekal itu, bilinear transform kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan bilinear transform", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Kendali dan Instrumentasi, pokok ini bertumpu pada pakem filter Kalman optimal secara statistik untuk derau Gaussian dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>F. Teknik pengukuran yang terkait dengan bilinear transform</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan bilinear transform secara tepat dalam rangkaian perbandingan pendekatan dalam memahami bilinear transform. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok bilinear transform tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan bilinear transform dalam perbandingan pendekatan dalam memahami bilinear transform</li>
    <li>Kerangka: filter Kalman optimal secara statistik untuk derau Gaussian; dimensi hitung terkait: kutub diskrit stabil di dalam lingkaran satuan bidang-z</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: bilinear transform dipahami mengikuti pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman — pengamat Luenberger menempatkan kutub estimasi. Unsur istilah yang menyusunnya (bilinear transform) diurai lebih dulu, sebab kekeliruan pada perbandingan pendekatan dalam memahami bilinear transform umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada bilinear transform bertumpu pada pakem kelompok ini: filter Kalman optimal secara statistik untuk derau Gaussian. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal bilinear transform dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi perbandingan pendekatan dalam memahami bilinear transform diambil kasus yang memuat bilinear transform, lalu bilinear transform dikerjakan mengikuti pakem dualitas: desain pengamat cermin desain kendali sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data bilinear transform dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga bilinear transform harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam perbandingan pendekatan dalam memahami bilinear transform. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait bilinear transform") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam bilinear transform") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait bilinear transform" sebagai bekal masuk; tanpa bekal itu, bilinear transform kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam bilinear transform", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Kendali dan Instrumentasi, subbab ini menempati simpul yang menghubungkan perbandingan pendekatan dalam memahami bilinear transform dengan pakem kutub diskrit stabil di dalam lingkaran satuan bidang-z; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada bilinear transform, kekeliruan khas pembaca adalah tertukar antara bilinear transform dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>G. Perbandingan dengan pendekatan lain dalam bilinear transform</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan bilinear transform secara tepat dalam rangkaian perbandingan pendekatan dalam memahami bilinear transform. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil bilinear transform dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam bilinear transform dalam perbandingan pendekatan dalam memahami bilinear transform</li>
    <li>Kerangka: filter Kalman optimal secara statistik untuk derau Gaussian; kerangka kerja terkait: dualitas: desain pengamat cermin desain kendali</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti bilinear transform sebagaimana dirumuskan pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman: pengamat Luenberger menempatkan kutub estimasi. Unsur istilah yang menyusunnya (bilinear transform) diurai lebih dulu, sebab kekeliruan pada perbandingan pendekatan dalam memahami bilinear transform umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur bilinear transform diringkas oleh pakem kelompok berikut: filter Kalman optimal secara statistik untuk derau Gaussian. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi bilinear transform pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus bilinear transform dari awal sampai akhir: rumusan soal, penerapan pakem gain Kalman tunak menyederhanakan implementasi pada bilinear transform, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data bilinear transform yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang bilinear transform dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam perbandingan pendekatan dalam memahami bilinear transform. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan bilinear transform") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan bilinear transform" sebagai bekal masuk; tanpa bekal itu, bilinear transform kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal perbandingan pendekatan dalam memahami bilinear transform untuk dipakai pada bab berikutnya, "Salah tafsir yang lazim tentang phase response". Kedudukan subbab ini pada cabang Sistem Kendali dan Instrumentasi ditopang oleh pakem dualitas: desain pengamat cermin desain kendali; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil bilinear transform sebagai bahan mentahnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 18: Salah tafsir yang lazim tentang phase response</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Filter Digital FIR dan IIR: Desain dan Implementasi" (Bidang Kelistrikan, cabang Sistem Kendali dan Instrumentasi, kelompok Kendali Digital, Estimasi, dan Filter Kalman). Isi bab bergerak melalui besaran penentu dan hubungan dasar phase response; Mekanisme phase response langkah demi langkah; Penerapan phase response pada kasus nyata; Pertanyaan terbuka terkait phase response. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan salah tafsir yang lazim tentang phase response sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar phase response</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan phase response secara tepat dalam rangkaian salah tafsir yang lazim tentang phase response. Pada akhir subbab, pembaca sanggup membedakan phase response dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam salah tafsir yang lazim tentang phase response.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam salah tafsir yang lazim tentang phase response</li>
    <li>Pokok hubungan dasar phase response pada subbab ini</li>
    <li>Kerangka: filter Kalman optimal secara statistik untuk derau Gaussian; kerangka kerja terkait: pengamat Luenberger menempatkan kutub estimasi</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah phase response, dibaca persis dalam pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman: filter Kalman optimal secara statistik untuk derau Gaussian. Istilah penyusunnya — phase response — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam salah tafsir yang lazim tentang phase response. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: dualitas: desain pengamat cermin desain kendali. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks phase response.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada phase response, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang salah tafsir yang lazim tentang phase response yang memuat phase response: diketahui dan ditanyakan ditulis lebih dulu, pakem pengamat Luenberger menempatkan kutub estimasi diterapkan pada phase response baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada phase response diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada phase response, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini salah tafsir yang lazim tentang phase response dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Mekanisme phase response langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, phase response meletakkan bekal bagi seluruh rangkaian salah tafsir yang lazim tentang phase response. Ke depan, hasilnya diteruskan ke "Mekanisme phase response langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Kendali dan Instrumentasi, pokok ini bertumpu pada pakem diskritisasi penahan orde nol (ZOH) menjembatani analog-digital dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada phase response ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (dualitas: desain pengamat cermin desain kendali); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>B. Mekanisme phase response langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan phase response secara tepat dalam rangkaian salah tafsir yang lazim tentang phase response. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai phase response — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme phase response langkah demi langkah dalam salah tafsir yang lazim tentang phase response</li>
    <li>Kerangka: diskritisasi penahan orde nol (ZOH) menjembatani analog-digital; kerangka kerja terkait: gain Kalman tunak menyederhanakan implementasi</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti phase response sebagaimana dirumuskan pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman: gain Kalman tunak menyederhanakan implementasi. Unsur istilah yang menyusunnya (phase response) diurai lebih dulu, sebab kekeliruan pada salah tafsir yang lazim tentang phase response umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur phase response diringkas oleh pakem kelompok berikut: pengamat Luenberger menempatkan kutub estimasi. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi phase response pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus phase response dari awal sampai akhir: rumusan soal, penerapan pakem kutub diskrit stabil di dalam lingkaran satuan bidang-z pada phase response, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data phase response yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang phase response dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini salah tafsir yang lazim tentang phase response dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar phase response") dan subbab berikutnya ("Penerapan phase response pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar phase response" sebagai bekal masuk; tanpa bekal itu, phase response kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan phase response pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Kendali dan Instrumentasi ditopang oleh pakem dualitas: desain pengamat cermin desain kendali; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil phase response sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada phase response rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam salah tafsir yang lazim tentang phase response. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem pengamat Luenberger menempatkan kutub estimasi, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>C. Penerapan phase response pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan phase response secara tepat dalam rangkaian salah tafsir yang lazim tentang phase response. Pada akhir subbab, pembaca sanggup membedakan phase response dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam salah tafsir yang lazim tentang phase response.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan phase response pada kasus nyata dalam salah tafsir yang lazim tentang phase response</li>
    <li>Kerangka: diskritisasi penahan orde nol (ZOH) menjembatani analog-digital; dimensi hitung terkait: dualitas: desain pengamat cermin desain kendali</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: phase response dipahami mengikuti pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman — gain Kalman tunak menyederhanakan implementasi. Unsur istilah yang menyusunnya (phase response) diurai lebih dulu, sebab kekeliruan pada salah tafsir yang lazim tentang phase response umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada phase response bertumpu pada pakem kelompok ini: filter Kalman optimal secara statistik untuk derau Gaussian. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal phase response dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi salah tafsir yang lazim tentang phase response diambil kasus yang memuat phase response, lalu phase response dikerjakan mengikuti pakem pengamat Luenberger menempatkan kutub estimasi sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data phase response dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga phase response harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam salah tafsir yang lazim tentang phase response. Ruang subbab sebelumnya ("Mekanisme phase response langkah demi langkah") dan subbab berikutnya ("Pertanyaan terbuka terkait phase response") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme phase response langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, phase response kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait phase response", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Kendali dan Instrumentasi, subbab ini menempati simpul yang menghubungkan salah tafsir yang lazim tentang phase response dengan pakem kutub diskrit stabil di dalam lingkaran satuan bidang-z; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada phase response, kekeliruan khas pembaca adalah tertukar antara phase response dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>D. Pertanyaan terbuka terkait phase response</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan phase response secara tepat dalam rangkaian salah tafsir yang lazim tentang phase response. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil phase response dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait phase response dalam salah tafsir yang lazim tentang phase response</li>
    <li>Kerangka: filter Kalman optimal secara statistik untuk derau Gaussian; dimensi hitung terkait: pengamat Luenberger menempatkan kutub estimasi</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti phase response sebagaimana dirumuskan pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman: dualitas: desain pengamat cermin desain kendali. Istilah penyusunnya — phase response — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam salah tafsir yang lazim tentang phase response. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur phase response diringkas oleh pakem kelompok berikut: pengamat Luenberger menempatkan kutub estimasi. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi phase response pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus phase response dari awal sampai akhir: rumusan soal, penerapan pakem diskritisasi penahan orde nol (ZOH) menjembatani analog-digital pada phase response, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data phase response yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang phase response dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini salah tafsir yang lazim tentang phase response dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Penerapan phase response pada kasus nyata") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan phase response") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan phase response pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, phase response kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan phase response", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Kendali dan Instrumentasi ditopang oleh pakem gain Kalman tunak menyederhanakan implementasi; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil phase response sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>E. Teknik pengukuran yang terkait dengan phase response</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan phase response secara tepat dalam rangkaian salah tafsir yang lazim tentang phase response. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok phase response tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan phase response dalam salah tafsir yang lazim tentang phase response</li>
    <li>Kerangka: diskritisasi penahan orde nol (ZOH) menjembatani analog-digital; dimensi hitung terkait: dualitas: desain pengamat cermin desain kendali</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah phase response, dibaca persis dalam pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman: filter Kalman optimal secara statistik untuk derau Gaussian. Unsur istilah yang menyusunnya (phase response) diurai lebih dulu, sebab kekeliruan pada salah tafsir yang lazim tentang phase response umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: pengamat Luenberger menempatkan kutub estimasi. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks phase response.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada phase response, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang salah tafsir yang lazim tentang phase response yang memuat phase response: diketahui dan ditanyakan ditulis lebih dulu, pakem diskritisasi penahan orde nol (ZOH) menjembatani analog-digital diterapkan pada phase response baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada phase response diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada phase response, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam salah tafsir yang lazim tentang phase response. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait phase response") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait phase response" sebagai bekal masuk; tanpa bekal itu, phase response kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal salah tafsir yang lazim tentang phase response untuk dipakai pada bab berikutnya, "Sintesis dan pertanyaan terbuka: filter Digital FIR dan IIR: Desain dan Implementasi". Pada peta cabang Sistem Kendali dan Instrumentasi, pokok ini bertumpu pada pakem kutub diskrit stabil di dalam lingkaran satuan bidang-z dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada phase response ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (pengamat Luenberger menempatkan kutub estimasi); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

</details>

<details>
<summary><h2>Bab 19: Sintesis dan pertanyaan terbuka: filter Digital FIR dan IIR: Desain dan Implementasi</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Filter Digital FIR dan IIR: Desain dan Implementasi" (Bidang Kelistrikan, cabang Sistem Kendali dan Instrumentasi, kelompok Kendali Digital, Estimasi, dan Filter Kalman). Isi bab bergerak melalui penerapan sintesis dan pertanyaan terbuka buku ini pada kasus nyata; Batas keabsahan dan kegagalan model sintesis dan pertanyaan terbuka buku ini; Pertanyaan terbuka terkait sintesis dan pertanyaan terbuka buku ini; Sejarah singkat pemahaman tentang sintesis dan pertanyaan terbuka buku ini. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan sintesis dan pertanyaan terbuka: filter Digital FIR dan IIR: Desain dan Implementasi sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Penerapan sintesis dan pertanyaan terbuka buku ini pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: filter Digital FIR dan IIR: Desain dan Implementasi. Pada akhir subbab, pembaca sanggup membedakan sintesis dari pertanyaan terbuka buku ini dan memilih pendekatan yang tepat untuk masing-masing di dalam sintesis dan pertanyaan terbuka: filter Digital FIR dan IIR: Desain dan Implementasi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan sintesis dalam sintesis dan pertanyaan terbuka: filter Digital FIR dan IIR: Desain dan Implementasi</li>
    <li>Pokok pertanyaan terbuka buku ini pada kasus nyata pada subbab ini</li>
    <li>Kerangka: kutub diskrit stabil di dalam lingkaran satuan bidang-z; dimensi hitung terkait: filter Kalman optimal secara statistik untuk derau Gaussian</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti sintesis dan pertanyaan terbuka buku ini sebagaimana dirumuskan pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman: dualitas: desain pengamat cermin desain kendali. Istilah penyusunnya — sintesis; pertanyaan terbuka buku ini — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam sintesis dan pertanyaan terbuka: filter Digital FIR dan IIR: Desain dan Implementasi. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur sintesis dan pertanyaan terbuka buku ini diringkas oleh pakem kelompok berikut: filter Kalman optimal secara statistik untuk derau Gaussian. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi sintesis dan pertanyaan terbuka buku ini pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus sintesis dari awal sampai akhir: rumusan soal, penerapan pakem gain Kalman tunak menyederhanakan implementasi pada sintesis dan pertanyaan terbuka buku ini, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data sintesis yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang sintesis dan pertanyaan terbuka buku ini dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam sintesis dan pertanyaan terbuka: filter Digital FIR dan IIR: Desain dan Implementasi. Ruang subbab berikutnya ("Batas keabsahan dan kegagalan model sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, sintesis dan pertanyaan terbuka buku ini meletakkan bekal bagi seluruh rangkaian sintesis dan pertanyaan terbuka: filter Digital FIR dan IIR: Desain dan Implementasi. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model sintesis dan pertanyaan terbuka buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Kendali dan Instrumentasi ditopang oleh pakem kutub diskrit stabil di dalam lingkaran satuan bidang-z; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil sintesis dan pertanyaan terbuka buku ini sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada sintesis dan pertanyaan terbuka buku ini rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam sintesis dan pertanyaan terbuka: filter Digital FIR dan IIR: Desain dan Implementasi. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem filter Kalman optimal secara statistik untuk derau Gaussian, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>B. Batas keabsahan dan kegagalan model sintesis dan pertanyaan terbuka buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: filter Digital FIR dan IIR: Desain dan Implementasi. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil sintesis dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam sintesis dan pertanyaan terbuka: filter Digital FIR dan IIR: Desain dan Implementasi</li>
    <li>Pokok kegagalan model sintesis pada subbab ini</li>
    <li>Pokok pertanyaan terbuka buku ini pada subbab ini</li>
    <li>Kerangka: kutub diskrit stabil di dalam lingkaran satuan bidang-z; kerangka kerja terkait: pengamat Luenberger menempatkan kutub estimasi</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti sintesis dan pertanyaan terbuka buku ini sebagaimana dirumuskan pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman: gain Kalman tunak menyederhanakan implementasi. Unsur istilah yang menyusunnya (sintesis; pertanyaan terbuka buku ini) diurai lebih dulu, sebab kekeliruan pada sintesis dan pertanyaan terbuka: filter Digital FIR dan IIR: Desain dan Implementasi umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur sintesis dan pertanyaan terbuka buku ini diringkas oleh pakem kelompok berikut: dualitas: desain pengamat cermin desain kendali. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi sintesis dan pertanyaan terbuka buku ini pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus sintesis dari awal sampai akhir: rumusan soal, penerapan pakem filter Kalman optimal secara statistik untuk derau Gaussian pada sintesis dan pertanyaan terbuka buku ini, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data sintesis yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang sintesis dan pertanyaan terbuka buku ini dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini sintesis dan pertanyaan terbuka: filter Digital FIR dan IIR: Desain dan Implementasi dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Penerapan sintesis dan pertanyaan terbuka buku ini pada kasus nyata") dan subbab berikutnya ("Pertanyaan terbuka terkait sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan sintesis dan pertanyaan terbuka buku ini pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, sintesis dan pertanyaan terbuka buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait sintesis dan pertanyaan terbuka buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Kendali dan Instrumentasi ditopang oleh pakem diskritisasi penahan orde nol (ZOH) menjembatani analog-digital; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil sintesis dan pertanyaan terbuka buku ini sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>C. Pertanyaan terbuka terkait sintesis dan pertanyaan terbuka buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: filter Digital FIR dan IIR: Desain dan Implementasi. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil sintesis dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait sintesis dalam sintesis dan pertanyaan terbuka: filter Digital FIR dan IIR: Desain dan Implementasi</li>
    <li>Pokok pertanyaan terbuka buku ini pada subbab ini</li>
    <li>Kerangka: diskritisasi penahan orde nol (ZOH) menjembatani analog-digital; dimensi hitung terkait: dualitas: desain pengamat cermin desain kendali</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti sintesis dan pertanyaan terbuka buku ini sebagaimana dirumuskan pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman: dualitas: desain pengamat cermin desain kendali. Unsur istilah yang menyusunnya (sintesis; pertanyaan terbuka buku ini) diurai lebih dulu, sebab kekeliruan pada sintesis dan pertanyaan terbuka: filter Digital FIR dan IIR: Desain dan Implementasi umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur sintesis dan pertanyaan terbuka buku ini diringkas oleh pakem kelompok berikut: gain Kalman tunak menyederhanakan implementasi. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi sintesis dan pertanyaan terbuka buku ini pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus sintesis dari awal sampai akhir: rumusan soal, penerapan pakem filter Kalman optimal secara statistik untuk derau Gaussian pada sintesis dan pertanyaan terbuka buku ini, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data sintesis yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang sintesis dan pertanyaan terbuka buku ini dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam sintesis dan pertanyaan terbuka: filter Digital FIR dan IIR: Desain dan Implementasi. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model sintesis dan pertanyaan terbuka buku ini") dan subbab berikutnya ("Sejarah singkat pemahaman tentang sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model sintesis dan pertanyaan terbuka buku ini" sebagai bekal masuk; tanpa bekal itu, sintesis dan pertanyaan terbuka buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang sintesis dan pertanyaan terbuka buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Kendali dan Instrumentasi ditopang oleh pakem kutub diskrit stabil di dalam lingkaran satuan bidang-z; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil sintesis dan pertanyaan terbuka buku ini sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>D. Sejarah singkat pemahaman tentang sintesis dan pertanyaan terbuka buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: filter Digital FIR dan IIR: Desain dan Implementasi. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai sintesis — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang sintesis dalam sintesis dan pertanyaan terbuka: filter Digital FIR dan IIR: Desain dan Implementasi</li>
    <li>Pokok pertanyaan terbuka buku ini pada subbab ini</li>
    <li>Kerangka: dualitas: desain pengamat cermin desain kendali; dimensi hitung terkait: filter Kalman optimal secara statistik untuk derau Gaussian</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti sintesis dan pertanyaan terbuka buku ini sebagaimana dirumuskan pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman: gain Kalman tunak menyederhanakan implementasi. Unsur istilah yang menyusunnya (sintesis; pertanyaan terbuka buku ini) diurai lebih dulu, sebab kekeliruan pada sintesis dan pertanyaan terbuka: filter Digital FIR dan IIR: Desain dan Implementasi umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur sintesis dan pertanyaan terbuka buku ini diringkas oleh pakem kelompok berikut: filter Kalman optimal secara statistik untuk derau Gaussian. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi sintesis dan pertanyaan terbuka buku ini pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus sintesis dari awal sampai akhir: rumusan soal, penerapan pakem dualitas: desain pengamat cermin desain kendali pada sintesis dan pertanyaan terbuka buku ini, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data sintesis yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang sintesis dan pertanyaan terbuka buku ini dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam sintesis dan pertanyaan terbuka: filter Digital FIR dan IIR: Desain dan Implementasi. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait sintesis dan pertanyaan terbuka buku ini") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait sintesis dan pertanyaan terbuka buku ini" sebagai bekal masuk; tanpa bekal itu, sintesis dan pertanyaan terbuka buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan sintesis dan pertanyaan terbuka buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Kendali dan Instrumentasi ditopang oleh pakem kutub diskrit stabil di dalam lingkaran satuan bidang-z; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil sintesis dan pertanyaan terbuka buku ini sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>E. Teknik pengukuran yang terkait dengan sintesis dan pertanyaan terbuka buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: filter Digital FIR dan IIR: Desain dan Implementasi. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil sintesis dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan sintesis dalam sintesis dan pertanyaan terbuka: filter Digital FIR dan IIR: Desain dan Implementasi</li>
    <li>Pokok pertanyaan terbuka buku ini pada subbab ini</li>
    <li>Kerangka: kutub diskrit stabil di dalam lingkaran satuan bidang-z; dimensi hitung terkait: diskritisasi penahan orde nol (ZOH) menjembatani analog-digital</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: sintesis dan pertanyaan terbuka buku ini dipahami mengikuti pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman — filter Kalman optimal secara statistik untuk derau Gaussian. Istilah penyusunnya — sintesis; pertanyaan terbuka buku ini — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam sintesis dan pertanyaan terbuka: filter Digital FIR dan IIR: Desain dan Implementasi. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada sintesis dan pertanyaan terbuka buku ini bertumpu pada pakem kelompok ini: dualitas: desain pengamat cermin desain kendali. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal sintesis dan pertanyaan terbuka buku ini dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi sintesis dan pertanyaan terbuka: filter Digital FIR dan IIR: Desain dan Implementasi diambil kasus yang memuat sintesis, lalu sintesis dan pertanyaan terbuka buku ini dikerjakan mengikuti pakem gain Kalman tunak menyederhanakan implementasi sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data sintesis dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga sintesis dan pertanyaan terbuka buku ini harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam sintesis dan pertanyaan terbuka: filter Digital FIR dan IIR: Desain dan Implementasi. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang sintesis dan pertanyaan terbuka buku ini") dan subbab berikutnya ("Sintesis sementara mengenai sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang sintesis dan pertanyaan terbuka buku ini" sebagai bekal masuk; tanpa bekal itu, sintesis dan pertanyaan terbuka buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai sintesis dan pertanyaan terbuka buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Kendali dan Instrumentasi, subbab ini menempati simpul yang menghubungkan sintesis dan pertanyaan terbuka: filter Digital FIR dan IIR: Desain dan Implementasi dengan pakem diskritisasi penahan orde nol (ZOH) menjembatani analog-digital; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada sintesis dan pertanyaan terbuka buku ini, kekeliruan khas pembaca adalah tertukar antara sintesis dan pertanyaan terbuka buku ini, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>F. Sintesis sementara mengenai sintesis dan pertanyaan terbuka buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: filter Digital FIR dan IIR: Desain dan Implementasi. Pada akhir subbab, pembaca sanggup membedakan sintesis dari pertanyaan terbuka buku ini dan memilih pendekatan yang tepat untuk masing-masing di dalam sintesis dan pertanyaan terbuka: filter Digital FIR dan IIR: Desain dan Implementasi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai sintesis dalam sintesis dan pertanyaan terbuka: filter Digital FIR dan IIR: Desain dan Implementasi</li>
    <li>Pokok pertanyaan terbuka buku ini pada subbab ini</li>
    <li>Kerangka: dualitas: desain pengamat cermin desain kendali; dimensi hitung terkait: kutub diskrit stabil di dalam lingkaran satuan bidang-z</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti sintesis dan pertanyaan terbuka buku ini sebagaimana dirumuskan pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman: filter Kalman optimal secara statistik untuk derau Gaussian. Unsur istilah yang menyusunnya (sintesis; pertanyaan terbuka buku ini) diurai lebih dulu, sebab kekeliruan pada sintesis dan pertanyaan terbuka: filter Digital FIR dan IIR: Desain dan Implementasi umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur sintesis dan pertanyaan terbuka buku ini diringkas oleh pakem kelompok berikut: dualitas: desain pengamat cermin desain kendali. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi sintesis dan pertanyaan terbuka buku ini pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus sintesis dari awal sampai akhir: rumusan soal, penerapan pakem gain Kalman tunak menyederhanakan implementasi pada sintesis dan pertanyaan terbuka buku ini, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data sintesis yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang sintesis dan pertanyaan terbuka buku ini dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam sintesis dan pertanyaan terbuka: filter Digital FIR dan IIR: Desain dan Implementasi. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan sintesis dan pertanyaan terbuka buku ini" sebagai bekal masuk; tanpa bekal itu, sintesis dan pertanyaan terbuka buku ini kehilangan titik berangkatnya. Sebagai subbab penutup, pokok ini menjadi bekal akhir buku dan jembatan ke buku lain dalam kelompok Kendali Digital, Estimasi, dan Filter Kalman. Kedudukan subbab ini pada cabang Sistem Kendali dan Instrumentasi ditopang oleh pakem pengamat Luenberger menempatkan kutub estimasi; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil sintesis dan pertanyaan terbuka buku ini sebagai bahan mentahnya.</p>

  </details>

</details>
