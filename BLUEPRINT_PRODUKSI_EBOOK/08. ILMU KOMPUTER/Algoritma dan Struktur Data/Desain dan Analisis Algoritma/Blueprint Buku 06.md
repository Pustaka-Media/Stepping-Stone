<h1>Kompleksitas: Big-O, Omega, dan Theta</h1>

<h2>Daftar Bab Buku 06</h2>

<p><strong>Batas Cakupan:</strong> Kompleksitas (Big-O, Omega, Theta; waktu vs ruang; worst/average/best case; amortized); aplikasi (optimasi kode, wawancara teknis). TIDAK membahas teori komputasi (dibahas di Buku 12-16, rumpun Teori Komputasi dan Kompleksitas)</p>

<details>
<summary><h2>Bab 1: Peta dan kedudukan bahasan: kompleksitas: Big-O, Omega, dan Theta</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Kompleksitas: Big-O, Omega, dan Theta" (Bidang Ilmu Komputer, cabang Algoritma dan Struktur Data, kelompok Desain dan Analisis Algoritma). Isi bab bergerak melalui bukti, data, dan contoh pendukung peta dan kedudukan bahasan buku ini; Penerapan peta dan kedudukan bahasan buku ini pada kasus nyata; Salah tafsir yang lazim mengenai peta dan kedudukan bahasan buku ini; Sejarah singkat pemahaman tentang peta dan kedudukan bahasan buku ini. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan peta dan kedudukan bahasan: kompleksitas: Big-O, Omega, dan Theta sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Bukti, data, dan contoh pendukung peta dan kedudukan bahasan buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: kompleksitas: Big-O, Omega, dan Theta. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai peta — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam peta dan kedudukan bahasan: kompleksitas: Big-O, Omega, dan Theta</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung peta pada subbab ini</li>
    <li>Kerangka: membuktikan kebenaran greedy adalah bagian tersulit; dimensi hitung terkait: greedy memilih optimum lokal di setiap tahap</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: peta dan kedudukan bahasan buku ini dipahami mengikuti pakem kelompok Desain dan Analisis Algoritma — kompleksitas waktu dan ruang dianalisis terpisah. Pembaca dikenalkan pada kosakata pokoknya — peta; kedudukan bahasan buku ini — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di peta dan kedudukan bahasan: kompleksitas: Big-O, Omega, dan Theta, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada peta dan kedudukan bahasan buku ini bertumpu pada pakem kelompok ini: notasi Big-O adalah batas atas asimtotik pertumbuhan. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal peta dan kedudukan bahasan buku ini dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi peta dan kedudukan bahasan: kompleksitas: Big-O, Omega, dan Theta diambil kasus yang memuat peta, lalu peta dan kedudukan bahasan buku ini dikerjakan mengikuti pakem greedy memilih optimum lokal di setiap tahap sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data peta dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga peta dan kedudukan bahasan buku ini harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam peta dan kedudukan bahasan: kompleksitas: Big-O, Omega, dan Theta. Ruang subbab berikutnya ("Penerapan peta dan kedudukan bahasan buku ini pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, peta dan kedudukan bahasan buku ini meletakkan bekal bagi seluruh rangkaian peta dan kedudukan bahasan: kompleksitas: Big-O, Omega, dan Theta. Ke depan, hasilnya diteruskan ke "Penerapan peta dan kedudukan bahasan buku ini pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Algoritma dan Struktur Data, subbab ini menempati simpul yang menghubungkan peta dan kedudukan bahasan: kompleksitas: Big-O, Omega, dan Theta dengan pakem divide and conquer memecah lalu menggabungkan solusi; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>B. Penerapan peta dan kedudukan bahasan buku ini pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: kompleksitas: Big-O, Omega, dan Theta. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai peta — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan peta dalam peta dan kedudukan bahasan: kompleksitas: Big-O, Omega, dan Theta</li>
    <li>Pokok kedudukan bahasan buku ini pada kasus nyata pada subbab ini</li>
    <li>Kerangka: notasi Big-O adalah batas atas asimtotik pertumbuhan; kerangka kerja terkait: greedy memilih optimum lokal di setiap tahap</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti peta dan kedudukan bahasan buku ini sebagaimana dirumuskan pakem kelompok Desain dan Analisis Algoritma: kompleksitas waktu dan ruang dianalisis terpisah. Unsur istilah yang menyusunnya (peta; kedudukan bahasan buku ini) diurai lebih dulu, sebab kekeliruan pada peta dan kedudukan bahasan: kompleksitas: Big-O, Omega, dan Theta umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur peta dan kedudukan bahasan buku ini diringkas oleh pakem kelompok berikut: notasi Big-O adalah batas atas asimtotik pertumbuhan. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi peta dan kedudukan bahasan buku ini pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus peta dari awal sampai akhir: rumusan soal, penerapan pakem pemrograman dinamis menyimpan hasil subproblem yang tak bebas pada peta dan kedudukan bahasan buku ini, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data peta yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang peta dan kedudukan bahasan buku ini dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam peta dan kedudukan bahasan: kompleksitas: Big-O, Omega, dan Theta. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung peta dan kedudukan bahasan buku ini") dan subbab berikutnya ("Salah tafsir yang lazim mengenai peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung peta dan kedudukan bahasan buku ini" sebagai bekal masuk; tanpa bekal itu, peta dan kedudukan bahasan buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai peta dan kedudukan bahasan buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Algoritma dan Struktur Data ditopang oleh pakem membuktikan kebenaran greedy adalah bagian tersulit; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil peta dan kedudukan bahasan buku ini sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada peta dan kedudukan bahasan buku ini rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam peta dan kedudukan bahasan: kompleksitas: Big-O, Omega, dan Theta. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem notasi Big-O adalah batas atas asimtotik pertumbuhan, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>C. Salah tafsir yang lazim mengenai peta dan kedudukan bahasan buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: kompleksitas: Big-O, Omega, dan Theta. Pada akhir subbab, pembaca sanggup membedakan peta dari kedudukan bahasan buku ini dan memilih pendekatan yang tepat untuk masing-masing di dalam peta dan kedudukan bahasan: kompleksitas: Big-O, Omega, dan Theta.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai peta dalam peta dan kedudukan bahasan: kompleksitas: Big-O, Omega, dan Theta</li>
    <li>Pokok kedudukan bahasan buku ini pada subbab ini</li>
    <li>Kerangka: membuktikan kebenaran greedy adalah bagian tersulit; dimensi hitung terkait: pemrograman dinamis menyimpan hasil subproblem yang tak bebas</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: peta dan kedudukan bahasan buku ini dipahami mengikuti pakem kelompok Desain dan Analisis Algoritma — notasi Big-O adalah batas atas asimtotik pertumbuhan. Pembaca dikenalkan pada kosakata pokoknya — peta; kedudukan bahasan buku ini — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di peta dan kedudukan bahasan: kompleksitas: Big-O, Omega, dan Theta, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada peta dan kedudukan bahasan buku ini bertumpu pada pakem kelompok ini: kompleksitas waktu dan ruang dianalisis terpisah. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal peta dan kedudukan bahasan buku ini dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi peta dan kedudukan bahasan: kompleksitas: Big-O, Omega, dan Theta diambil kasus yang memuat peta, lalu peta dan kedudukan bahasan buku ini dikerjakan mengikuti pakem pemrograman dinamis menyimpan hasil subproblem yang tak bebas sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data peta dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga peta dan kedudukan bahasan buku ini harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini peta dan kedudukan bahasan: kompleksitas: Big-O, Omega, dan Theta dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Penerapan peta dan kedudukan bahasan buku ini pada kasus nyata") dan subbab berikutnya ("Sejarah singkat pemahaman tentang peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan peta dan kedudukan bahasan buku ini pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, peta dan kedudukan bahasan buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang peta dan kedudukan bahasan buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Algoritma dan Struktur Data, subbab ini menempati simpul yang menghubungkan peta dan kedudukan bahasan: kompleksitas: Big-O, Omega, dan Theta dengan pakem divide and conquer memecah lalu menggabungkan solusi; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada peta dan kedudukan bahasan buku ini, kekeliruan khas pembaca adalah tertukar antara peta dan kedudukan bahasan buku ini, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>D. Sejarah singkat pemahaman tentang peta dan kedudukan bahasan buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: kompleksitas: Big-O, Omega, dan Theta. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai peta — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang peta dalam peta dan kedudukan bahasan: kompleksitas: Big-O, Omega, dan Theta</li>
    <li>Pokok kedudukan bahasan buku ini pada subbab ini</li>
    <li>Kerangka: membuktikan kebenaran greedy adalah bagian tersulit; kerangka kerja terkait: notasi Big-O adalah batas atas asimtotik pertumbuhan</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti peta dan kedudukan bahasan buku ini sebagaimana dirumuskan pakem kelompok Desain dan Analisis Algoritma: kompleksitas waktu dan ruang dianalisis terpisah. Pembaca dikenalkan pada kosakata pokoknya — peta; kedudukan bahasan buku ini — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di peta dan kedudukan bahasan: kompleksitas: Big-O, Omega, dan Theta, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur peta dan kedudukan bahasan buku ini diringkas oleh pakem kelompok berikut: notasi Big-O adalah batas atas asimtotik pertumbuhan. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi peta dan kedudukan bahasan buku ini pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus peta dari awal sampai akhir: rumusan soal, penerapan pakem pemrograman dinamis menyimpan hasil subproblem yang tak bebas pada peta dan kedudukan bahasan buku ini, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data peta yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang peta dan kedudukan bahasan buku ini dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini peta dan kedudukan bahasan: kompleksitas: Big-O, Omega, dan Theta dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai peta dan kedudukan bahasan buku ini") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai peta dan kedudukan bahasan buku ini" sebagai bekal masuk; tanpa bekal itu, peta dan kedudukan bahasan buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan peta dan kedudukan bahasan buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Algoritma dan Struktur Data ditopang oleh pakem divide and conquer memecah lalu menggabungkan solusi; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil peta dan kedudukan bahasan buku ini sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>E. Teknik pengukuran yang terkait dengan peta dan kedudukan bahasan buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: kompleksitas: Big-O, Omega, dan Theta. Pada akhir subbab, pembaca sanggup membedakan peta dari kedudukan bahasan buku ini dan memilih pendekatan yang tepat untuk masing-masing di dalam peta dan kedudukan bahasan: kompleksitas: Big-O, Omega, dan Theta.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan peta dalam peta dan kedudukan bahasan: kompleksitas: Big-O, Omega, dan Theta</li>
    <li>Pokok kedudukan bahasan buku ini pada subbab ini</li>
    <li>Kerangka: greedy memilih optimum lokal di setiap tahap; kerangka kerja terkait: membuktikan kebenaran greedy adalah bagian tersulit</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti peta dan kedudukan bahasan buku ini sebagaimana dirumuskan pakem kelompok Desain dan Analisis Algoritma: notasi Big-O adalah batas atas asimtotik pertumbuhan. Unsur istilah yang menyusunnya (peta; kedudukan bahasan buku ini) diurai lebih dulu, sebab kekeliruan pada peta dan kedudukan bahasan: kompleksitas: Big-O, Omega, dan Theta umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur peta dan kedudukan bahasan buku ini diringkas oleh pakem kelompok berikut: kompleksitas waktu dan ruang dianalisis terpisah. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi peta dan kedudukan bahasan buku ini pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus peta dari awal sampai akhir: rumusan soal, penerapan pakem greedy memilih optimum lokal di setiap tahap pada peta dan kedudukan bahasan buku ini, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data peta yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang peta dan kedudukan bahasan buku ini dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam peta dan kedudukan bahasan: kompleksitas: Big-O, Omega, dan Theta. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang peta dan kedudukan bahasan buku ini") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang peta dan kedudukan bahasan buku ini" sebagai bekal masuk; tanpa bekal itu, peta dan kedudukan bahasan buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam peta dan kedudukan bahasan buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Algoritma dan Struktur Data ditopang oleh pakem membuktikan kebenaran greedy adalah bagian tersulit; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil peta dan kedudukan bahasan buku ini sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada peta dan kedudukan bahasan buku ini rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam peta dan kedudukan bahasan: kompleksitas: Big-O, Omega, dan Theta. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem kompleksitas waktu dan ruang dianalisis terpisah, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>F. Perbandingan dengan pendekatan lain dalam peta dan kedudukan bahasan buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: kompleksitas: Big-O, Omega, dan Theta. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai peta — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam peta dalam peta dan kedudukan bahasan: kompleksitas: Big-O, Omega, dan Theta</li>
    <li>Pokok kedudukan bahasan buku ini pada subbab ini</li>
    <li>Kerangka: greedy memilih optimum lokal di setiap tahap; dimensi hitung terkait: membuktikan kebenaran greedy adalah bagian tersulit</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: peta dan kedudukan bahasan buku ini dipahami mengikuti pakem kelompok Desain dan Analisis Algoritma — notasi Big-O adalah batas atas asimtotik pertumbuhan. Istilah penyusunnya — peta; kedudukan bahasan buku ini — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam peta dan kedudukan bahasan: kompleksitas: Big-O, Omega, dan Theta. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada peta dan kedudukan bahasan buku ini bertumpu pada pakem kelompok ini: kompleksitas waktu dan ruang dianalisis terpisah. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal peta dan kedudukan bahasan buku ini dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi peta dan kedudukan bahasan: kompleksitas: Big-O, Omega, dan Theta diambil kasus yang memuat peta, lalu peta dan kedudukan bahasan buku ini dikerjakan mengikuti pakem greedy memilih optimum lokal di setiap tahap sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data peta dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga peta dan kedudukan bahasan buku ini harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam peta dan kedudukan bahasan: kompleksitas: Big-O, Omega, dan Theta. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan peta dan kedudukan bahasan buku ini") dan subbab berikutnya ("Sintesis sementara mengenai peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan peta dan kedudukan bahasan buku ini" sebagai bekal masuk; tanpa bekal itu, peta dan kedudukan bahasan buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai peta dan kedudukan bahasan buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Algoritma dan Struktur Data, subbab ini menempati simpul yang menghubungkan peta dan kedudukan bahasan: kompleksitas: Big-O, Omega, dan Theta dengan pakem pemrograman dinamis menyimpan hasil subproblem yang tak bebas; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>G. Sintesis sementara mengenai peta dan kedudukan bahasan buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: kompleksitas: Big-O, Omega, dan Theta. Pada akhir subbab, pembaca sanggup membedakan peta dari kedudukan bahasan buku ini dan memilih pendekatan yang tepat untuk masing-masing di dalam peta dan kedudukan bahasan: kompleksitas: Big-O, Omega, dan Theta.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai peta dalam peta dan kedudukan bahasan: kompleksitas: Big-O, Omega, dan Theta</li>
    <li>Pokok kedudukan bahasan buku ini pada subbab ini</li>
    <li>Kerangka: divide and conquer memecah lalu menggabungkan solusi; kerangka kerja terkait: notasi Big-O adalah batas atas asimtotik pertumbuhan</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah peta dan kedudukan bahasan buku ini, dibaca persis dalam pakem kelompok Desain dan Analisis Algoritma: notasi Big-O adalah batas atas asimtotik pertumbuhan. Pembaca dikenalkan pada kosakata pokoknya — peta; kedudukan bahasan buku ini — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di peta dan kedudukan bahasan: kompleksitas: Big-O, Omega, dan Theta, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: kompleksitas waktu dan ruang dianalisis terpisah. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks peta dan kedudukan bahasan buku ini.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada peta dan kedudukan bahasan buku ini, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang peta dan kedudukan bahasan: kompleksitas: Big-O, Omega, dan Theta yang memuat peta: diketahui dan ditanyakan ditulis lebih dulu, pakem divide and conquer memecah lalu menggabungkan solusi diterapkan pada peta dan kedudukan bahasan buku ini baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada peta diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada peta dan kedudukan bahasan buku ini, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam peta dan kedudukan bahasan: kompleksitas: Big-O, Omega, dan Theta. Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Perbandingan dengan pendekatan lain dalam peta dan kedudukan bahasan buku ini" sebagai bekal masuk; tanpa bekal itu, peta dan kedudukan bahasan buku ini kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal peta dan kedudukan bahasan: kompleksitas: Big-O, Omega, dan Theta untuk dipakai pada bab berikutnya, "Sejarah perkembangan pemahaman tentang aplikasi (optimasi kode, wawancara teknis)". Pada peta cabang Algoritma dan Struktur Data, pokok ini bertumpu pada pakem pemrograman dinamis menyimpan hasil subproblem yang tak bebas dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 2: Sejarah perkembangan pemahaman tentang aplikasi (optimasi kode, wawancara teknis)</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Kompleksitas: Big-O, Omega, dan Theta" (Bidang Ilmu Komputer, cabang Algoritma dan Struktur Data, kelompok Desain dan Analisis Algoritma). Isi bab bergerak melalui bukti, data, dan contoh pendukung aplikasi (optimasi kode, wawancara teknis); Penerapan aplikasi (optimasi kode, wawancara teknis) pada kasus nyata; Pertanyaan terbuka terkait aplikasi (optimasi kode, wawancara teknis); Sejarah singkat pemahaman tentang aplikasi (optimasi kode, wawancara teknis). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan sejarah perkembangan pemahaman tentang aplikasi (optimasi kode, wawancara teknis) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Bukti, data, dan contoh pendukung aplikasi (optimasi kode, wawancara teknis)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (optimasi kode, wawancara teknis) secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang aplikasi (optimasi kode, wawancara teknis). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai aplikasi (optimasi kode — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam sejarah perkembangan pemahaman tentang aplikasi (optimasi kode, wawancara teknis)</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung aplikasi (optimasi kode pada subbab ini</li>
    <li>Kerangka: greedy memilih optimum lokal di setiap tahap; kerangka kerja terkait: membuktikan kebenaran greedy adalah bagian tersulit</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aplikasi (optimasi kode, wawancara teknis) sebagaimana dirumuskan pakem kelompok Desain dan Analisis Algoritma: notasi Big-O adalah batas atas asimtotik pertumbuhan. Unsur istilah yang menyusunnya (aplikasi (optimasi kode; wawancara teknis)) diurai lebih dulu, sebab kekeliruan pada sejarah perkembangan pemahaman tentang aplikasi (optimasi kode, wawancara teknis) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aplikasi (optimasi kode, wawancara teknis) diringkas oleh pakem kelompok berikut: membuktikan kebenaran greedy adalah bagian tersulit. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aplikasi (optimasi kode, wawancara teknis) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aplikasi (optimasi kode dari awal sampai akhir: rumusan soal, penerapan pakem divide and conquer memecah lalu menggabungkan solusi pada aplikasi (optimasi kode, wawancara teknis), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aplikasi (optimasi kode yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aplikasi (optimasi kode, wawancara teknis) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam sejarah perkembangan pemahaman tentang aplikasi (optimasi kode, wawancara teknis). Ruang subbab berikutnya ("Penerapan aplikasi (optimasi kode, wawancara teknis) pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, aplikasi (optimasi kode, wawancara teknis) meletakkan bekal bagi seluruh rangkaian sejarah perkembangan pemahaman tentang aplikasi (optimasi kode, wawancara teknis). Ke depan, hasilnya diteruskan ke "Penerapan aplikasi (optimasi kode, wawancara teknis) pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Algoritma dan Struktur Data ditopang oleh pakem kompleksitas waktu dan ruang dianalisis terpisah; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aplikasi (optimasi kode, wawancara teknis) sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>B. Penerapan aplikasi (optimasi kode, wawancara teknis) pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (optimasi kode, wawancara teknis) secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang aplikasi (optimasi kode, wawancara teknis). Pada akhir subbab, pembaca sanggup membedakan aplikasi (optimasi kode dari wawancara teknis) dan memilih pendekatan yang tepat untuk masing-masing di dalam sejarah perkembangan pemahaman tentang aplikasi (optimasi kode, wawancara teknis).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan aplikasi (optimasi kode dalam sejarah perkembangan pemahaman tentang aplikasi (optimasi kode, wawancara teknis)</li>
    <li>Pokok wawancara teknis) pada kasus nyata pada subbab ini</li>
    <li>Kerangka: kompleksitas waktu dan ruang dianalisis terpisah; dimensi hitung terkait: notasi Big-O adalah batas atas asimtotik pertumbuhan</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aplikasi (optimasi kode, wawancara teknis) sebagaimana dirumuskan pakem kelompok Desain dan Analisis Algoritma: membuktikan kebenaran greedy adalah bagian tersulit. Unsur istilah yang menyusunnya (aplikasi (optimasi kode; wawancara teknis)) diurai lebih dulu, sebab kekeliruan pada sejarah perkembangan pemahaman tentang aplikasi (optimasi kode, wawancara teknis) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aplikasi (optimasi kode, wawancara teknis) diringkas oleh pakem kelompok berikut: notasi Big-O adalah batas atas asimtotik pertumbuhan. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aplikasi (optimasi kode, wawancara teknis) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aplikasi (optimasi kode dari awal sampai akhir: rumusan soal, penerapan pakem pemrograman dinamis menyimpan hasil subproblem yang tak bebas pada aplikasi (optimasi kode, wawancara teknis), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aplikasi (optimasi kode yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aplikasi (optimasi kode, wawancara teknis) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam sejarah perkembangan pemahaman tentang aplikasi (optimasi kode, wawancara teknis). Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung aplikasi (optimasi kode, wawancara teknis)") dan subbab berikutnya ("Pertanyaan terbuka terkait aplikasi (optimasi kode, wawancara teknis)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung aplikasi (optimasi kode, wawancara teknis)" sebagai bekal masuk; tanpa bekal itu, aplikasi (optimasi kode, wawancara teknis) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait aplikasi (optimasi kode, wawancara teknis)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Algoritma dan Struktur Data ditopang oleh pakem divide and conquer memecah lalu menggabungkan solusi; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aplikasi (optimasi kode, wawancara teknis) sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada aplikasi (optimasi kode, wawancara teknis) rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam sejarah perkembangan pemahaman tentang aplikasi (optimasi kode, wawancara teknis). Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem notasi Big-O adalah batas atas asimtotik pertumbuhan, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>C. Pertanyaan terbuka terkait aplikasi (optimasi kode, wawancara teknis)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (optimasi kode, wawancara teknis) secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang aplikasi (optimasi kode, wawancara teknis). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil aplikasi (optimasi kode dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait aplikasi (optimasi kode dalam sejarah perkembangan pemahaman tentang aplikasi (optimasi kode, wawancara teknis)</li>
    <li>Pokok wawancara teknis) pada subbab ini</li>
    <li>Kerangka: notasi Big-O adalah batas atas asimtotik pertumbuhan; dimensi hitung terkait: greedy memilih optimum lokal di setiap tahap</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aplikasi (optimasi kode, wawancara teknis) sebagaimana dirumuskan pakem kelompok Desain dan Analisis Algoritma: membuktikan kebenaran greedy adalah bagian tersulit. Pembaca dikenalkan pada kosakata pokoknya — aplikasi (optimasi kode; wawancara teknis) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di sejarah perkembangan pemahaman tentang aplikasi (optimasi kode, wawancara teknis), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aplikasi (optimasi kode, wawancara teknis) diringkas oleh pakem kelompok berikut: pemrograman dinamis menyimpan hasil subproblem yang tak bebas. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aplikasi (optimasi kode, wawancara teknis) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aplikasi (optimasi kode dari awal sampai akhir: rumusan soal, penerapan pakem notasi Big-O adalah batas atas asimtotik pertumbuhan pada aplikasi (optimasi kode, wawancara teknis), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aplikasi (optimasi kode yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aplikasi (optimasi kode, wawancara teknis) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini sejarah perkembangan pemahaman tentang aplikasi (optimasi kode, wawancara teknis) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Penerapan aplikasi (optimasi kode, wawancara teknis) pada kasus nyata") dan subbab berikutnya ("Sejarah singkat pemahaman tentang aplikasi (optimasi kode, wawancara teknis)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan aplikasi (optimasi kode, wawancara teknis) pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, aplikasi (optimasi kode, wawancara teknis) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang aplikasi (optimasi kode, wawancara teknis)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Algoritma dan Struktur Data ditopang oleh pakem divide and conquer memecah lalu menggabungkan solusi; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aplikasi (optimasi kode, wawancara teknis) sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>D. Sejarah singkat pemahaman tentang aplikasi (optimasi kode, wawancara teknis)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (optimasi kode, wawancara teknis) secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang aplikasi (optimasi kode, wawancara teknis). Pada akhir subbab, pembaca sanggup membedakan aplikasi (optimasi kode dari wawancara teknis) dan memilih pendekatan yang tepat untuk masing-masing di dalam sejarah perkembangan pemahaman tentang aplikasi (optimasi kode, wawancara teknis).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang aplikasi (optimasi kode dalam sejarah perkembangan pemahaman tentang aplikasi (optimasi kode, wawancara teknis)</li>
    <li>Pokok wawancara teknis) pada subbab ini</li>
    <li>Kerangka: pemrograman dinamis menyimpan hasil subproblem yang tak bebas; kerangka kerja terkait: membuktikan kebenaran greedy adalah bagian tersulit</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi (optimasi kode, wawancara teknis) dipahami mengikuti pakem kelompok Desain dan Analisis Algoritma — pemrograman dinamis menyimpan hasil subproblem yang tak bebas. Pembaca dikenalkan pada kosakata pokoknya — aplikasi (optimasi kode; wawancara teknis) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di sejarah perkembangan pemahaman tentang aplikasi (optimasi kode, wawancara teknis), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi (optimasi kode, wawancara teknis) bertumpu pada pakem kelompok ini: divide and conquer memecah lalu menggabungkan solusi. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi (optimasi kode, wawancara teknis) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi sejarah perkembangan pemahaman tentang aplikasi (optimasi kode, wawancara teknis) diambil kasus yang memuat aplikasi (optimasi kode, lalu aplikasi (optimasi kode, wawancara teknis) dikerjakan mengikuti pakem kompleksitas waktu dan ruang dianalisis terpisah sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi (optimasi kode dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi (optimasi kode, wawancara teknis) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini sejarah perkembangan pemahaman tentang aplikasi (optimasi kode, wawancara teknis) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait aplikasi (optimasi kode, wawancara teknis)") dan subbab berikutnya ("Sintesis sementara mengenai aplikasi (optimasi kode, wawancara teknis)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait aplikasi (optimasi kode, wawancara teknis)" sebagai bekal masuk; tanpa bekal itu, aplikasi (optimasi kode, wawancara teknis) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai aplikasi (optimasi kode, wawancara teknis)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Algoritma dan Struktur Data, subbab ini menempati simpul yang menghubungkan sejarah perkembangan pemahaman tentang aplikasi (optimasi kode, wawancara teknis) dengan pakem membuktikan kebenaran greedy adalah bagian tersulit; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>E. Sintesis sementara mengenai aplikasi (optimasi kode, wawancara teknis)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (optimasi kode, wawancara teknis) secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang aplikasi (optimasi kode, wawancara teknis). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai aplikasi (optimasi kode — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai aplikasi (optimasi kode dalam sejarah perkembangan pemahaman tentang aplikasi (optimasi kode, wawancara teknis)</li>
    <li>Pokok wawancara teknis) pada subbab ini</li>
    <li>Kerangka: divide and conquer memecah lalu menggabungkan solusi; kerangka kerja terkait: notasi Big-O adalah batas atas asimtotik pertumbuhan</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi (optimasi kode, wawancara teknis) dipahami mengikuti pakem kelompok Desain dan Analisis Algoritma — membuktikan kebenaran greedy adalah bagian tersulit. Unsur istilah yang menyusunnya (aplikasi (optimasi kode; wawancara teknis)) diurai lebih dulu, sebab kekeliruan pada sejarah perkembangan pemahaman tentang aplikasi (optimasi kode, wawancara teknis) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi (optimasi kode, wawancara teknis) bertumpu pada pakem kelompok ini: pemrograman dinamis menyimpan hasil subproblem yang tak bebas. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi (optimasi kode, wawancara teknis) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi sejarah perkembangan pemahaman tentang aplikasi (optimasi kode, wawancara teknis) diambil kasus yang memuat aplikasi (optimasi kode, lalu aplikasi (optimasi kode, wawancara teknis) dikerjakan mengikuti pakem greedy memilih optimum lokal di setiap tahap sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi (optimasi kode dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi (optimasi kode, wawancara teknis) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam sejarah perkembangan pemahaman tentang aplikasi (optimasi kode, wawancara teknis). Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang aplikasi (optimasi kode, wawancara teknis)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang aplikasi (optimasi kode, wawancara teknis)" sebagai bekal masuk; tanpa bekal itu, aplikasi (optimasi kode, wawancara teknis) kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal sejarah perkembangan pemahaman tentang aplikasi (optimasi kode, wawancara teknis) untuk dipakai pada bab berikutnya, "Mekanisme di balik kompleksitas (Big-O, Omega, Theta". Dalam susunan cabang Algoritma dan Struktur Data, subbab ini menempati simpul yang menghubungkan sejarah perkembangan pemahaman tentang aplikasi (optimasi kode, wawancara teknis) dengan pakem divide and conquer memecah lalu menggabungkan solusi; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 3: Mekanisme di balik kompleksitas (Big-O, Omega, Theta</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Kompleksitas: Big-O, Omega, dan Theta" (Bidang Ilmu Komputer, cabang Algoritma dan Struktur Data, kelompok Desain dan Analisis Algoritma). Isi bab bergerak melalui besaran penentu dan hubungan dasar kompleksitas (Big-O, Omega, Theta; Bukti, data, dan contoh pendukung kompleksitas (Big-O, Omega, Theta; Batas keabsahan dan kegagalan model kompleksitas (Big-O, Omega, Theta; Sejarah singkat pemahaman tentang kompleksitas (Big-O, Omega, Theta. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan mekanisme di balik kompleksitas (Big-O, Omega, Theta sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar kompleksitas (Big-O, Omega, Theta</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan kompleksitas (Big-O, Omega, Theta secara tepat dalam rangkaian mekanisme di balik kompleksitas (Big-O, Omega, Theta. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai kompleksitas (Big-O — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam mekanisme di balik kompleksitas (Big-O, Omega, Theta</li>
    <li>Pokok hubungan dasar kompleksitas (Big-O pada subbab ini</li>
    <li>Pokok omega pada subbab ini</li>
    <li>Kerangka: greedy memilih optimum lokal di setiap tahap; kerangka kerja terkait: pemrograman dinamis menyimpan hasil subproblem yang tak bebas</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah kompleksitas (Big-O, Omega, Theta, dibaca persis dalam pakem kelompok Desain dan Analisis Algoritma: notasi Big-O adalah batas atas asimtotik pertumbuhan. Istilah penyusunnya — kompleksitas (Big-O; omega; theta — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam mekanisme di balik kompleksitas (Big-O, Omega, Theta. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: kompleksitas waktu dan ruang dianalisis terpisah. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks kompleksitas (Big-O, Omega, Theta.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada kompleksitas (Big-O, Omega, Theta, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang mekanisme di balik kompleksitas (Big-O, Omega, Theta yang memuat kompleksitas (Big-O: diketahui dan ditanyakan ditulis lebih dulu, pakem divide and conquer memecah lalu menggabungkan solusi diterapkan pada kompleksitas (Big-O, Omega, Theta baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada kompleksitas (Big-O diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada kompleksitas (Big-O, Omega, Theta, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam mekanisme di balik kompleksitas (Big-O, Omega, Theta. Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung kompleksitas (Big-O, Omega, Theta") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, kompleksitas (Big-O, Omega, Theta meletakkan bekal bagi seluruh rangkaian mekanisme di balik kompleksitas (Big-O, Omega, Theta. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung kompleksitas (Big-O, Omega, Theta", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Algoritma dan Struktur Data, pokok ini bertumpu pada pakem membuktikan kebenaran greedy adalah bagian tersulit dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada kompleksitas (Big-O, Omega, Theta ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (kompleksitas waktu dan ruang dianalisis terpisah); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung kompleksitas (Big-O, Omega, Theta</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan kompleksitas (Big-O, Omega, Theta secara tepat dalam rangkaian mekanisme di balik kompleksitas (Big-O, Omega, Theta. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok kompleksitas (Big-O tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam mekanisme di balik kompleksitas (Big-O, Omega, Theta</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung kompleksitas (Big-O pada subbab ini</li>
    <li>Kerangka: greedy memilih optimum lokal di setiap tahap; dimensi hitung terkait: membuktikan kebenaran greedy adalah bagian tersulit</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: kompleksitas (Big-O, Omega, Theta dipahami mengikuti pakem kelompok Desain dan Analisis Algoritma — notasi Big-O adalah batas atas asimtotik pertumbuhan. Pembaca dikenalkan pada kosakata pokoknya — kompleksitas (Big-O; omega; theta — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di mekanisme di balik kompleksitas (Big-O, Omega, Theta, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada kompleksitas (Big-O, Omega, Theta bertumpu pada pakem kelompok ini: kompleksitas waktu dan ruang dianalisis terpisah. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal kompleksitas (Big-O, Omega, Theta dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi mekanisme di balik kompleksitas (Big-O, Omega, Theta diambil kasus yang memuat kompleksitas (Big-O, lalu kompleksitas (Big-O, Omega, Theta dikerjakan mengikuti pakem membuktikan kebenaran greedy adalah bagian tersulit sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data kompleksitas (Big-O dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga kompleksitas (Big-O, Omega, Theta harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam mekanisme di balik kompleksitas (Big-O, Omega, Theta. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar kompleksitas (Big-O, Omega, Theta") dan subbab berikutnya ("Batas keabsahan dan kegagalan model kompleksitas (Big-O, Omega, Theta") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar kompleksitas (Big-O, Omega, Theta" sebagai bekal masuk; tanpa bekal itu, kompleksitas (Big-O, Omega, Theta kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model kompleksitas (Big-O, Omega, Theta", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Algoritma dan Struktur Data, subbab ini menempati simpul yang menghubungkan mekanisme di balik kompleksitas (Big-O, Omega, Theta dengan pakem divide and conquer memecah lalu menggabungkan solusi; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>C. Batas keabsahan dan kegagalan model kompleksitas (Big-O, Omega, Theta</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan kompleksitas (Big-O, Omega, Theta secara tepat dalam rangkaian mekanisme di balik kompleksitas (Big-O, Omega, Theta. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai kompleksitas (Big-O — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam mekanisme di balik kompleksitas (Big-O, Omega, Theta</li>
    <li>Pokok kegagalan model kompleksitas (Big-O pada subbab ini</li>
    <li>Pokok omega pada subbab ini</li>
    <li>Kerangka: membuktikan kebenaran greedy adalah bagian tersulit; dimensi hitung terkait: greedy memilih optimum lokal di setiap tahap</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: kompleksitas (Big-O, Omega, Theta dipahami mengikuti pakem kelompok Desain dan Analisis Algoritma — kompleksitas waktu dan ruang dianalisis terpisah. Unsur istilah yang menyusunnya (kompleksitas (Big-O; omega; theta) diurai lebih dulu, sebab kekeliruan pada mekanisme di balik kompleksitas (Big-O, Omega, Theta umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada kompleksitas (Big-O, Omega, Theta bertumpu pada pakem kelompok ini: notasi Big-O adalah batas atas asimtotik pertumbuhan. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal kompleksitas (Big-O, Omega, Theta dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi mekanisme di balik kompleksitas (Big-O, Omega, Theta diambil kasus yang memuat kompleksitas (Big-O, lalu kompleksitas (Big-O, Omega, Theta dikerjakan mengikuti pakem membuktikan kebenaran greedy adalah bagian tersulit sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data kompleksitas (Big-O dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga kompleksitas (Big-O, Omega, Theta harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini mekanisme di balik kompleksitas (Big-O, Omega, Theta dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung kompleksitas (Big-O, Omega, Theta") dan subbab berikutnya ("Sejarah singkat pemahaman tentang kompleksitas (Big-O, Omega, Theta") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung kompleksitas (Big-O, Omega, Theta" sebagai bekal masuk; tanpa bekal itu, kompleksitas (Big-O, Omega, Theta kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang kompleksitas (Big-O, Omega, Theta", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Algoritma dan Struktur Data, subbab ini menempati simpul yang menghubungkan mekanisme di balik kompleksitas (Big-O, Omega, Theta dengan pakem greedy memilih optimum lokal di setiap tahap; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>D. Sejarah singkat pemahaman tentang kompleksitas (Big-O, Omega, Theta</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan kompleksitas (Big-O, Omega, Theta secara tepat dalam rangkaian mekanisme di balik kompleksitas (Big-O, Omega, Theta. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai kompleksitas (Big-O — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang kompleksitas (Big-O dalam mekanisme di balik kompleksitas (Big-O, Omega, Theta</li>
    <li>Pokok omega pada subbab ini</li>
    <li>Pokok theta pada subbab ini</li>
    <li>Kerangka: kompleksitas waktu dan ruang dianalisis terpisah; dimensi hitung terkait: greedy memilih optimum lokal di setiap tahap</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti kompleksitas (Big-O, Omega, Theta sebagaimana dirumuskan pakem kelompok Desain dan Analisis Algoritma: kompleksitas waktu dan ruang dianalisis terpisah. Unsur istilah yang menyusunnya (kompleksitas (Big-O; omega; theta) diurai lebih dulu, sebab kekeliruan pada mekanisme di balik kompleksitas (Big-O, Omega, Theta umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur kompleksitas (Big-O, Omega, Theta diringkas oleh pakem kelompok berikut: notasi Big-O adalah batas atas asimtotik pertumbuhan. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi kompleksitas (Big-O, Omega, Theta pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus kompleksitas (Big-O dari awal sampai akhir: rumusan soal, penerapan pakem membuktikan kebenaran greedy adalah bagian tersulit pada kompleksitas (Big-O, Omega, Theta, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data kompleksitas (Big-O yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang kompleksitas (Big-O, Omega, Theta dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam mekanisme di balik kompleksitas (Big-O, Omega, Theta. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model kompleksitas (Big-O, Omega, Theta") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan kompleksitas (Big-O, Omega, Theta") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model kompleksitas (Big-O, Omega, Theta" sebagai bekal masuk; tanpa bekal itu, kompleksitas (Big-O, Omega, Theta kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan kompleksitas (Big-O, Omega, Theta", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Algoritma dan Struktur Data ditopang oleh pakem divide and conquer memecah lalu menggabungkan solusi; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil kompleksitas (Big-O, Omega, Theta sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>E. Teknik pengukuran yang terkait dengan kompleksitas (Big-O, Omega, Theta</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan kompleksitas (Big-O, Omega, Theta secara tepat dalam rangkaian mekanisme di balik kompleksitas (Big-O, Omega, Theta. Pada akhir subbab, pembaca sanggup membedakan kompleksitas (Big-O dari omega dan memilih pendekatan yang tepat untuk masing-masing di dalam mekanisme di balik kompleksitas (Big-O, Omega, Theta.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan kompleksitas (Big-O dalam mekanisme di balik kompleksitas (Big-O, Omega, Theta</li>
    <li>Pokok omega pada subbab ini</li>
    <li>Pokok theta pada subbab ini</li>
    <li>Kerangka: membuktikan kebenaran greedy adalah bagian tersulit; dimensi hitung terkait: divide and conquer memecah lalu menggabungkan solusi</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti kompleksitas (Big-O, Omega, Theta sebagaimana dirumuskan pakem kelompok Desain dan Analisis Algoritma: notasi Big-O adalah batas atas asimtotik pertumbuhan. Pembaca dikenalkan pada kosakata pokoknya — kompleksitas (Big-O; omega; theta — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di mekanisme di balik kompleksitas (Big-O, Omega, Theta, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur kompleksitas (Big-O, Omega, Theta diringkas oleh pakem kelompok berikut: kompleksitas waktu dan ruang dianalisis terpisah. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi kompleksitas (Big-O, Omega, Theta pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus kompleksitas (Big-O dari awal sampai akhir: rumusan soal, penerapan pakem divide and conquer memecah lalu menggabungkan solusi pada kompleksitas (Big-O, Omega, Theta, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data kompleksitas (Big-O yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang kompleksitas (Big-O, Omega, Theta dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam mekanisme di balik kompleksitas (Big-O, Omega, Theta. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang kompleksitas (Big-O, Omega, Theta") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam kompleksitas (Big-O, Omega, Theta") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang kompleksitas (Big-O, Omega, Theta" sebagai bekal masuk; tanpa bekal itu, kompleksitas (Big-O, Omega, Theta kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam kompleksitas (Big-O, Omega, Theta", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Algoritma dan Struktur Data ditopang oleh pakem pemrograman dinamis menyimpan hasil subproblem yang tak bebas; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil kompleksitas (Big-O, Omega, Theta sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada kompleksitas (Big-O, Omega, Theta rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam mekanisme di balik kompleksitas (Big-O, Omega, Theta. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem kompleksitas waktu dan ruang dianalisis terpisah, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>F. Perbandingan dengan pendekatan lain dalam kompleksitas (Big-O, Omega, Theta</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan kompleksitas (Big-O, Omega, Theta secara tepat dalam rangkaian mekanisme di balik kompleksitas (Big-O, Omega, Theta. Pada akhir subbab, pembaca sanggup membedakan kompleksitas (Big-O dari omega dan memilih pendekatan yang tepat untuk masing-masing di dalam mekanisme di balik kompleksitas (Big-O, Omega, Theta.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam kompleksitas (Big-O dalam mekanisme di balik kompleksitas (Big-O, Omega, Theta</li>
    <li>Pokok omega pada subbab ini</li>
    <li>Pokok theta pada subbab ini</li>
    <li>Kerangka: notasi Big-O adalah batas atas asimtotik pertumbuhan; kerangka kerja terkait: membuktikan kebenaran greedy adalah bagian tersulit</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: kompleksitas (Big-O, Omega, Theta dipahami mengikuti pakem kelompok Desain dan Analisis Algoritma — notasi Big-O adalah batas atas asimtotik pertumbuhan. Unsur istilah yang menyusunnya (kompleksitas (Big-O; omega; theta) diurai lebih dulu, sebab kekeliruan pada mekanisme di balik kompleksitas (Big-O, Omega, Theta umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada kompleksitas (Big-O, Omega, Theta bertumpu pada pakem kelompok ini: kompleksitas waktu dan ruang dianalisis terpisah. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal kompleksitas (Big-O, Omega, Theta dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi mekanisme di balik kompleksitas (Big-O, Omega, Theta diambil kasus yang memuat kompleksitas (Big-O, lalu kompleksitas (Big-O, Omega, Theta dikerjakan mengikuti pakem pemrograman dinamis menyimpan hasil subproblem yang tak bebas sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data kompleksitas (Big-O dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga kompleksitas (Big-O, Omega, Theta harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini mekanisme di balik kompleksitas (Big-O, Omega, Theta dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan kompleksitas (Big-O, Omega, Theta") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan kompleksitas (Big-O, Omega, Theta" sebagai bekal masuk; tanpa bekal itu, kompleksitas (Big-O, Omega, Theta kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal mekanisme di balik kompleksitas (Big-O, Omega, Theta untuk dipakai pada bab berikutnya, "Batas keabsahan uraian tentang amortized)". Dalam susunan cabang Algoritma dan Struktur Data, subbab ini menempati simpul yang menghubungkan mekanisme di balik kompleksitas (Big-O, Omega, Theta dengan pakem greedy memilih optimum lokal di setiap tahap; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 4: Batas keabsahan uraian tentang amortized)</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Kompleksitas: Big-O, Omega, dan Theta" (Bidang Ilmu Komputer, cabang Algoritma dan Struktur Data, kelompok Desain dan Analisis Algoritma). Isi bab bergerak melalui pengertian amortized) dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar amortized); Mekanisme amortized) langkah demi langkah; Batas keabsahan dan kegagalan model amortized). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan batas keabsahan uraian tentang amortized) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian amortized) dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan amortized) secara tepat dalam rangkaian batas keabsahan uraian tentang amortized). Pada akhir subbab, pembaca sanggup membedakan amortized) dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam batas keabsahan uraian tentang amortized).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian amortized) dalam batas keabsahan uraian tentang amortized)</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: notasi Big-O adalah batas atas asimtotik pertumbuhan; dimensi hitung terkait: divide and conquer memecah lalu menggabungkan solusi</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti amortized) sebagaimana dirumuskan pakem kelompok Desain dan Analisis Algoritma: notasi Big-O adalah batas atas asimtotik pertumbuhan. Istilah penyusunnya — amortized) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam batas keabsahan uraian tentang amortized). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur amortized) diringkas oleh pakem kelompok berikut: membuktikan kebenaran greedy adalah bagian tersulit. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi amortized) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus amortized) dari awal sampai akhir: rumusan soal, penerapan pakem kompleksitas waktu dan ruang dianalisis terpisah pada amortized), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data amortized) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang amortized) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam batas keabsahan uraian tentang amortized). Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar amortized)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, amortized) meletakkan bekal bagi seluruh rangkaian batas keabsahan uraian tentang amortized). Ke depan, hasilnya diteruskan ke "Besaran penentu dan hubungan dasar amortized)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Algoritma dan Struktur Data ditopang oleh pakem pemrograman dinamis menyimpan hasil subproblem yang tak bebas; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil amortized) sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar amortized)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan amortized) secara tepat dalam rangkaian batas keabsahan uraian tentang amortized). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai amortized) — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam batas keabsahan uraian tentang amortized)</li>
    <li>Pokok hubungan dasar amortized) pada subbab ini</li>
    <li>Kerangka: divide and conquer memecah lalu menggabungkan solusi; dimensi hitung terkait: greedy memilih optimum lokal di setiap tahap</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: amortized) dipahami mengikuti pakem kelompok Desain dan Analisis Algoritma — notasi Big-O adalah batas atas asimtotik pertumbuhan. Pembaca dikenalkan pada kosakata pokoknya — amortized) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di batas keabsahan uraian tentang amortized), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada amortized) bertumpu pada pakem kelompok ini: membuktikan kebenaran greedy adalah bagian tersulit. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal amortized) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi batas keabsahan uraian tentang amortized) diambil kasus yang memuat amortized), lalu amortized) dikerjakan mengikuti pakem kompleksitas waktu dan ruang dianalisis terpisah sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data amortized) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga amortized) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam batas keabsahan uraian tentang amortized). Ruang subbab sebelumnya ("Pengertian amortized) dan kedudukannya dalam bab ini") dan subbab berikutnya ("Mekanisme amortized) langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian amortized) dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, amortized) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Mekanisme amortized) langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Algoritma dan Struktur Data, subbab ini menempati simpul yang menghubungkan batas keabsahan uraian tentang amortized) dengan pakem divide and conquer memecah lalu menggabungkan solusi; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada amortized), kekeliruan khas pembaca adalah tertukar antara amortized) dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>C. Mekanisme amortized) langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan amortized) secara tepat dalam rangkaian batas keabsahan uraian tentang amortized). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil amortized) dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme amortized) langkah demi langkah dalam batas keabsahan uraian tentang amortized)</li>
    <li>Kerangka: kompleksitas waktu dan ruang dianalisis terpisah; kerangka kerja terkait: notasi Big-O adalah batas atas asimtotik pertumbuhan</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: amortized) dipahami mengikuti pakem kelompok Desain dan Analisis Algoritma — notasi Big-O adalah batas atas asimtotik pertumbuhan. Istilah penyusunnya — amortized) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam batas keabsahan uraian tentang amortized). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada amortized) bertumpu pada pakem kelompok ini: pemrograman dinamis menyimpan hasil subproblem yang tak bebas. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal amortized) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi batas keabsahan uraian tentang amortized) diambil kasus yang memuat amortized), lalu amortized) dikerjakan mengikuti pakem membuktikan kebenaran greedy adalah bagian tersulit sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data amortized) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga amortized) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam batas keabsahan uraian tentang amortized). Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar amortized)") dan subbab berikutnya ("Batas keabsahan dan kegagalan model amortized)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar amortized)" sebagai bekal masuk; tanpa bekal itu, amortized) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model amortized)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Algoritma dan Struktur Data, subbab ini menempati simpul yang menghubungkan batas keabsahan uraian tentang amortized) dengan pakem greedy memilih optimum lokal di setiap tahap; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada amortized), kekeliruan khas pembaca adalah tertukar antara amortized) dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>D. Batas keabsahan dan kegagalan model amortized)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan amortized) secara tepat dalam rangkaian batas keabsahan uraian tentang amortized). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil amortized) dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam batas keabsahan uraian tentang amortized)</li>
    <li>Pokok kegagalan model amortized) pada subbab ini</li>
    <li>Kerangka: kompleksitas waktu dan ruang dianalisis terpisah; dimensi hitung terkait: pemrograman dinamis menyimpan hasil subproblem yang tak bebas</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti amortized) sebagaimana dirumuskan pakem kelompok Desain dan Analisis Algoritma: notasi Big-O adalah batas atas asimtotik pertumbuhan. Unsur istilah yang menyusunnya (amortized)) diurai lebih dulu, sebab kekeliruan pada batas keabsahan uraian tentang amortized) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur amortized) diringkas oleh pakem kelompok berikut: kompleksitas waktu dan ruang dianalisis terpisah. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi amortized) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus amortized) dari awal sampai akhir: rumusan soal, penerapan pakem divide and conquer memecah lalu menggabungkan solusi pada amortized), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data amortized) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang amortized) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam batas keabsahan uraian tentang amortized). Ruang subbab sebelumnya ("Mekanisme amortized) langkah demi langkah") dan subbab berikutnya ("Salah tafsir yang lazim mengenai amortized)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme amortized) langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, amortized) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai amortized)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Algoritma dan Struktur Data ditopang oleh pakem membuktikan kebenaran greedy adalah bagian tersulit; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil amortized) sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>E. Salah tafsir yang lazim mengenai amortized)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan amortized) secara tepat dalam rangkaian batas keabsahan uraian tentang amortized). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai amortized) — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai amortized) dalam batas keabsahan uraian tentang amortized)</li>
    <li>Kerangka: membuktikan kebenaran greedy adalah bagian tersulit; dimensi hitung terkait: notasi Big-O adalah batas atas asimtotik pertumbuhan</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: amortized) dipahami mengikuti pakem kelompok Desain dan Analisis Algoritma — notasi Big-O adalah batas atas asimtotik pertumbuhan. Unsur istilah yang menyusunnya (amortized)) diurai lebih dulu, sebab kekeliruan pada batas keabsahan uraian tentang amortized) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada amortized) bertumpu pada pakem kelompok ini: membuktikan kebenaran greedy adalah bagian tersulit. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal amortized) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi batas keabsahan uraian tentang amortized) diambil kasus yang memuat amortized), lalu amortized) dikerjakan mengikuti pakem kompleksitas waktu dan ruang dianalisis terpisah sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data amortized) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga amortized) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam batas keabsahan uraian tentang amortized). Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model amortized)") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam amortized)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model amortized)" sebagai bekal masuk; tanpa bekal itu, amortized) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam amortized)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Algoritma dan Struktur Data, subbab ini menempati simpul yang menghubungkan batas keabsahan uraian tentang amortized) dengan pakem greedy memilih optimum lokal di setiap tahap; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada amortized), kekeliruan khas pembaca adalah tertukar antara amortized) dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>F. Perbandingan dengan pendekatan lain dalam amortized)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan amortized) secara tepat dalam rangkaian batas keabsahan uraian tentang amortized). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok amortized) tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam amortized) dalam batas keabsahan uraian tentang amortized)</li>
    <li>Kerangka: divide and conquer memecah lalu menggabungkan solusi; dimensi hitung terkait: pemrograman dinamis menyimpan hasil subproblem yang tak bebas</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah amortized), dibaca persis dalam pakem kelompok Desain dan Analisis Algoritma: notasi Big-O adalah batas atas asimtotik pertumbuhan. Istilah penyusunnya — amortized) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam batas keabsahan uraian tentang amortized). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: kompleksitas waktu dan ruang dianalisis terpisah. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks amortized).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada amortized), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang batas keabsahan uraian tentang amortized) yang memuat amortized): diketahui dan ditanyakan ditulis lebih dulu, pakem membuktikan kebenaran greedy adalah bagian tersulit diterapkan pada amortized) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada amortized) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada amortized), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini batas keabsahan uraian tentang amortized) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai amortized)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai amortized)" sebagai bekal masuk; tanpa bekal itu, amortized) kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal batas keabsahan uraian tentang amortized) untuk dipakai pada bab berikutnya, "Contoh penerapan gagasan amortized)". Pada peta cabang Algoritma dan Struktur Data, pokok ini bertumpu pada pakem divide and conquer memecah lalu menggabungkan solusi dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 5: Contoh penerapan gagasan amortized)</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Kompleksitas: Big-O, Omega, dan Theta" (Bidang Ilmu Komputer, cabang Algoritma dan Struktur Data, kelompok Desain dan Analisis Algoritma). Isi bab bergerak melalui mekanisme amortized) langkah demi langkah; Penerapan amortized) pada kasus nyata; Batas keabsahan dan kegagalan model amortized); Teknik pengukuran yang terkait dengan amortized). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan contoh penerapan gagasan amortized) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Mekanisme amortized) langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan amortized) secara tepat dalam rangkaian contoh penerapan gagasan amortized). Pada akhir subbab, pembaca sanggup membedakan amortized) dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam contoh penerapan gagasan amortized).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme amortized) langkah demi langkah dalam contoh penerapan gagasan amortized)</li>
    <li>Kerangka: kompleksitas waktu dan ruang dianalisis terpisah; kerangka kerja terkait: membuktikan kebenaran greedy adalah bagian tersulit</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti amortized) sebagaimana dirumuskan pakem kelompok Desain dan Analisis Algoritma: divide and conquer memecah lalu menggabungkan solusi. Pembaca dikenalkan pada kosakata pokoknya — amortized) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di contoh penerapan gagasan amortized), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur amortized) diringkas oleh pakem kelompok berikut: greedy memilih optimum lokal di setiap tahap. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi amortized) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus amortized) dari awal sampai akhir: rumusan soal, penerapan pakem notasi Big-O adalah batas atas asimtotik pertumbuhan pada amortized), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data amortized) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang amortized) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam contoh penerapan gagasan amortized). Ruang subbab berikutnya ("Penerapan amortized) pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, amortized) meletakkan bekal bagi seluruh rangkaian contoh penerapan gagasan amortized). Ke depan, hasilnya diteruskan ke "Penerapan amortized) pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Algoritma dan Struktur Data ditopang oleh pakem membuktikan kebenaran greedy adalah bagian tersulit; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil amortized) sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada amortized) rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam contoh penerapan gagasan amortized). Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem greedy memilih optimum lokal di setiap tahap, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>B. Penerapan amortized) pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan amortized) secara tepat dalam rangkaian contoh penerapan gagasan amortized). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil amortized) dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan amortized) pada kasus nyata dalam contoh penerapan gagasan amortized)</li>
    <li>Kerangka: divide and conquer memecah lalu menggabungkan solusi; dimensi hitung terkait: greedy memilih optimum lokal di setiap tahap</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti amortized) sebagaimana dirumuskan pakem kelompok Desain dan Analisis Algoritma: pemrograman dinamis menyimpan hasil subproblem yang tak bebas. Istilah penyusunnya — amortized) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam contoh penerapan gagasan amortized). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur amortized) diringkas oleh pakem kelompok berikut: greedy memilih optimum lokal di setiap tahap. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi amortized) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus amortized) dari awal sampai akhir: rumusan soal, penerapan pakem membuktikan kebenaran greedy adalah bagian tersulit pada amortized), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data amortized) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang amortized) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini contoh penerapan gagasan amortized) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Mekanisme amortized) langkah demi langkah") dan subbab berikutnya ("Batas keabsahan dan kegagalan model amortized)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme amortized) langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, amortized) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model amortized)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Algoritma dan Struktur Data ditopang oleh pakem kompleksitas waktu dan ruang dianalisis terpisah; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil amortized) sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada amortized) rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam contoh penerapan gagasan amortized). Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem greedy memilih optimum lokal di setiap tahap, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>C. Batas keabsahan dan kegagalan model amortized)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan amortized) secara tepat dalam rangkaian contoh penerapan gagasan amortized). Pada akhir subbab, pembaca sanggup membedakan amortized) dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam contoh penerapan gagasan amortized).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam contoh penerapan gagasan amortized)</li>
    <li>Pokok kegagalan model amortized) pada subbab ini</li>
    <li>Kerangka: greedy memilih optimum lokal di setiap tahap; kerangka kerja terkait: pemrograman dinamis menyimpan hasil subproblem yang tak bebas</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: amortized) dipahami mengikuti pakem kelompok Desain dan Analisis Algoritma — membuktikan kebenaran greedy adalah bagian tersulit. Istilah penyusunnya — amortized) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam contoh penerapan gagasan amortized). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada amortized) bertumpu pada pakem kelompok ini: divide and conquer memecah lalu menggabungkan solusi. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal amortized) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi contoh penerapan gagasan amortized) diambil kasus yang memuat amortized), lalu amortized) dikerjakan mengikuti pakem kompleksitas waktu dan ruang dianalisis terpisah sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data amortized) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga amortized) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini contoh penerapan gagasan amortized) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Penerapan amortized) pada kasus nyata") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan amortized)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan amortized) pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, amortized) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan amortized)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Algoritma dan Struktur Data, subbab ini menempati simpul yang menghubungkan contoh penerapan gagasan amortized) dengan pakem notasi Big-O adalah batas atas asimtotik pertumbuhan; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>D. Teknik pengukuran yang terkait dengan amortized)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan amortized) secara tepat dalam rangkaian contoh penerapan gagasan amortized). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil amortized) dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan amortized) dalam contoh penerapan gagasan amortized)</li>
    <li>Kerangka: greedy memilih optimum lokal di setiap tahap; dimensi hitung terkait: membuktikan kebenaran greedy adalah bagian tersulit</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti amortized) sebagaimana dirumuskan pakem kelompok Desain dan Analisis Algoritma: greedy memilih optimum lokal di setiap tahap. Pembaca dikenalkan pada kosakata pokoknya — amortized) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di contoh penerapan gagasan amortized), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur amortized) diringkas oleh pakem kelompok berikut: kompleksitas waktu dan ruang dianalisis terpisah. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi amortized) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus amortized) dari awal sampai akhir: rumusan soal, penerapan pakem notasi Big-O adalah batas atas asimtotik pertumbuhan pada amortized), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data amortized) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang amortized) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam contoh penerapan gagasan amortized). Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model amortized)") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam amortized)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model amortized)" sebagai bekal masuk; tanpa bekal itu, amortized) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam amortized)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Algoritma dan Struktur Data ditopang oleh pakem divide and conquer memecah lalu menggabungkan solusi; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil amortized) sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada amortized) rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam contoh penerapan gagasan amortized). Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem kompleksitas waktu dan ruang dianalisis terpisah, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>E. Perbandingan dengan pendekatan lain dalam amortized)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan amortized) secara tepat dalam rangkaian contoh penerapan gagasan amortized). Pada akhir subbab, pembaca sanggup membedakan amortized) dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam contoh penerapan gagasan amortized).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam amortized) dalam contoh penerapan gagasan amortized)</li>
    <li>Kerangka: notasi Big-O adalah batas atas asimtotik pertumbuhan; dimensi hitung terkait: divide and conquer memecah lalu menggabungkan solusi</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti amortized) sebagaimana dirumuskan pakem kelompok Desain dan Analisis Algoritma: notasi Big-O adalah batas atas asimtotik pertumbuhan. Istilah penyusunnya — amortized) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam contoh penerapan gagasan amortized). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur amortized) diringkas oleh pakem kelompok berikut: membuktikan kebenaran greedy adalah bagian tersulit. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi amortized) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus amortized) dari awal sampai akhir: rumusan soal, penerapan pakem divide and conquer memecah lalu menggabungkan solusi pada amortized), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data amortized) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang amortized) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam contoh penerapan gagasan amortized). Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan amortized)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan amortized)" sebagai bekal masuk; tanpa bekal itu, amortized) kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal contoh penerapan gagasan amortized) untuk dipakai pada bab berikutnya, "Salah tafsir yang lazim tentang kompleksitas (Big-O, Omega, Theta". Kedudukan subbab ini pada cabang Algoritma dan Struktur Data ditopang oleh pakem pemrograman dinamis menyimpan hasil subproblem yang tak bebas; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil amortized) sebagai bahan mentahnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 6: Salah tafsir yang lazim tentang kompleksitas (Big-O, Omega, Theta</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Kompleksitas: Big-O, Omega, dan Theta" (Bidang Ilmu Komputer, cabang Algoritma dan Struktur Data, kelompok Desain dan Analisis Algoritma). Isi bab bergerak melalui pengertian kompleksitas (Big-O, Omega, Theta dan kedudukannya dalam bab ini; Mekanisme kompleksitas (Big-O, Omega, Theta langkah demi langkah; Penerapan kompleksitas (Big-O, Omega, Theta pada kasus nyata; Pertanyaan terbuka terkait kompleksitas (Big-O, Omega, Theta. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan salah tafsir yang lazim tentang kompleksitas (Big-O, Omega, Theta sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian kompleksitas (Big-O, Omega, Theta dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan kompleksitas (Big-O, Omega, Theta secara tepat dalam rangkaian salah tafsir yang lazim tentang kompleksitas (Big-O, Omega, Theta. Pada akhir subbab, pembaca sanggup membedakan kompleksitas (Big-O dari omega dan memilih pendekatan yang tepat untuk masing-masing di dalam salah tafsir yang lazim tentang kompleksitas (Big-O, Omega, Theta.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian kompleksitas (Big-O dalam salah tafsir yang lazim tentang kompleksitas (Big-O, Omega, Theta</li>
    <li>Pokok omega pada subbab ini</li>
    <li>Pokok theta pada subbab ini</li>
    <li>Kerangka: membuktikan kebenaran greedy adalah bagian tersulit; dimensi hitung terkait: divide and conquer memecah lalu menggabungkan solusi</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: kompleksitas (Big-O, Omega, Theta dipahami mengikuti pakem kelompok Desain dan Analisis Algoritma — kompleksitas waktu dan ruang dianalisis terpisah. Istilah penyusunnya — kompleksitas (Big-O; omega; theta — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam salah tafsir yang lazim tentang kompleksitas (Big-O, Omega, Theta. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada kompleksitas (Big-O, Omega, Theta bertumpu pada pakem kelompok ini: notasi Big-O adalah batas atas asimtotik pertumbuhan. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal kompleksitas (Big-O, Omega, Theta dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi salah tafsir yang lazim tentang kompleksitas (Big-O, Omega, Theta diambil kasus yang memuat kompleksitas (Big-O, lalu kompleksitas (Big-O, Omega, Theta dikerjakan mengikuti pakem divide and conquer memecah lalu menggabungkan solusi sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data kompleksitas (Big-O dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga kompleksitas (Big-O, Omega, Theta harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam salah tafsir yang lazim tentang kompleksitas (Big-O, Omega, Theta. Ruang subbab berikutnya ("Mekanisme kompleksitas (Big-O, Omega, Theta langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, kompleksitas (Big-O, Omega, Theta meletakkan bekal bagi seluruh rangkaian salah tafsir yang lazim tentang kompleksitas (Big-O, Omega, Theta. Ke depan, hasilnya diteruskan ke "Mekanisme kompleksitas (Big-O, Omega, Theta langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Algoritma dan Struktur Data, subbab ini menempati simpul yang menghubungkan salah tafsir yang lazim tentang kompleksitas (Big-O, Omega, Theta dengan pakem greedy memilih optimum lokal di setiap tahap; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>B. Mekanisme kompleksitas (Big-O, Omega, Theta langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan kompleksitas (Big-O, Omega, Theta secara tepat dalam rangkaian salah tafsir yang lazim tentang kompleksitas (Big-O, Omega, Theta. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil kompleksitas (Big-O dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme kompleksitas (Big-O dalam salah tafsir yang lazim tentang kompleksitas (Big-O, Omega, Theta</li>
    <li>Pokok omega pada subbab ini</li>
    <li>Pokok theta langkah demi langkah pada subbab ini</li>
    <li>Kerangka: pemrograman dinamis menyimpan hasil subproblem yang tak bebas; kerangka kerja terkait: divide and conquer memecah lalu menggabungkan solusi</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah kompleksitas (Big-O, Omega, Theta, dibaca persis dalam pakem kelompok Desain dan Analisis Algoritma: kompleksitas waktu dan ruang dianalisis terpisah. Istilah penyusunnya — kompleksitas (Big-O; omega; theta — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam salah tafsir yang lazim tentang kompleksitas (Big-O, Omega, Theta. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: notasi Big-O adalah batas atas asimtotik pertumbuhan. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks kompleksitas (Big-O, Omega, Theta.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada kompleksitas (Big-O, Omega, Theta, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang salah tafsir yang lazim tentang kompleksitas (Big-O, Omega, Theta yang memuat kompleksitas (Big-O: diketahui dan ditanyakan ditulis lebih dulu, pakem membuktikan kebenaran greedy adalah bagian tersulit diterapkan pada kompleksitas (Big-O, Omega, Theta baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada kompleksitas (Big-O diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada kompleksitas (Big-O, Omega, Theta, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini salah tafsir yang lazim tentang kompleksitas (Big-O, Omega, Theta dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pengertian kompleksitas (Big-O, Omega, Theta dan kedudukannya dalam bab ini") dan subbab berikutnya ("Penerapan kompleksitas (Big-O, Omega, Theta pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian kompleksitas (Big-O, Omega, Theta dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, kompleksitas (Big-O, Omega, Theta kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan kompleksitas (Big-O, Omega, Theta pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Algoritma dan Struktur Data, pokok ini bertumpu pada pakem greedy memilih optimum lokal di setiap tahap dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada kompleksitas (Big-O, Omega, Theta ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (notasi Big-O adalah batas atas asimtotik pertumbuhan); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>C. Penerapan kompleksitas (Big-O, Omega, Theta pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan kompleksitas (Big-O, Omega, Theta secara tepat dalam rangkaian salah tafsir yang lazim tentang kompleksitas (Big-O, Omega, Theta. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil kompleksitas (Big-O dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan kompleksitas (Big-O dalam salah tafsir yang lazim tentang kompleksitas (Big-O, Omega, Theta</li>
    <li>Pokok omega pada subbab ini</li>
    <li>Pokok theta pada kasus nyata pada subbab ini</li>
    <li>Kerangka: membuktikan kebenaran greedy adalah bagian tersulit; dimensi hitung terkait: notasi Big-O adalah batas atas asimtotik pertumbuhan</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: kompleksitas (Big-O, Omega, Theta dipahami mengikuti pakem kelompok Desain dan Analisis Algoritma — kompleksitas waktu dan ruang dianalisis terpisah. Pembaca dikenalkan pada kosakata pokoknya — kompleksitas (Big-O; omega; theta — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di salah tafsir yang lazim tentang kompleksitas (Big-O, Omega, Theta, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada kompleksitas (Big-O, Omega, Theta bertumpu pada pakem kelompok ini: notasi Big-O adalah batas atas asimtotik pertumbuhan. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal kompleksitas (Big-O, Omega, Theta dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi salah tafsir yang lazim tentang kompleksitas (Big-O, Omega, Theta diambil kasus yang memuat kompleksitas (Big-O, lalu kompleksitas (Big-O, Omega, Theta dikerjakan mengikuti pakem greedy memilih optimum lokal di setiap tahap sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data kompleksitas (Big-O dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga kompleksitas (Big-O, Omega, Theta harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini salah tafsir yang lazim tentang kompleksitas (Big-O, Omega, Theta dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Mekanisme kompleksitas (Big-O, Omega, Theta langkah demi langkah") dan subbab berikutnya ("Pertanyaan terbuka terkait kompleksitas (Big-O, Omega, Theta") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme kompleksitas (Big-O, Omega, Theta langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, kompleksitas (Big-O, Omega, Theta kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait kompleksitas (Big-O, Omega, Theta", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Algoritma dan Struktur Data, subbab ini menempati simpul yang menghubungkan salah tafsir yang lazim tentang kompleksitas (Big-O, Omega, Theta dengan pakem divide and conquer memecah lalu menggabungkan solusi; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada kompleksitas (Big-O, Omega, Theta, kekeliruan khas pembaca adalah tertukar antara kompleksitas (Big-O dan omega, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>D. Pertanyaan terbuka terkait kompleksitas (Big-O, Omega, Theta</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan kompleksitas (Big-O, Omega, Theta secara tepat dalam rangkaian salah tafsir yang lazim tentang kompleksitas (Big-O, Omega, Theta. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil kompleksitas (Big-O dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait kompleksitas (Big-O dalam salah tafsir yang lazim tentang kompleksitas (Big-O, Omega, Theta</li>
    <li>Pokok omega pada subbab ini</li>
    <li>Pokok theta pada subbab ini</li>
    <li>Kerangka: membuktikan kebenaran greedy adalah bagian tersulit; kerangka kerja terkait: divide and conquer memecah lalu menggabungkan solusi</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: kompleksitas (Big-O, Omega, Theta dipahami mengikuti pakem kelompok Desain dan Analisis Algoritma — notasi Big-O adalah batas atas asimtotik pertumbuhan. Istilah penyusunnya — kompleksitas (Big-O; omega; theta — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam salah tafsir yang lazim tentang kompleksitas (Big-O, Omega, Theta. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada kompleksitas (Big-O, Omega, Theta bertumpu pada pakem kelompok ini: kompleksitas waktu dan ruang dianalisis terpisah. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal kompleksitas (Big-O, Omega, Theta dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi salah tafsir yang lazim tentang kompleksitas (Big-O, Omega, Theta diambil kasus yang memuat kompleksitas (Big-O, lalu kompleksitas (Big-O, Omega, Theta dikerjakan mengikuti pakem pemrograman dinamis menyimpan hasil subproblem yang tak bebas sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data kompleksitas (Big-O dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga kompleksitas (Big-O, Omega, Theta harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam salah tafsir yang lazim tentang kompleksitas (Big-O, Omega, Theta. Ruang subbab sebelumnya ("Penerapan kompleksitas (Big-O, Omega, Theta pada kasus nyata") dan subbab berikutnya ("Sejarah singkat pemahaman tentang kompleksitas (Big-O, Omega, Theta") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan kompleksitas (Big-O, Omega, Theta pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, kompleksitas (Big-O, Omega, Theta kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang kompleksitas (Big-O, Omega, Theta", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Algoritma dan Struktur Data, subbab ini menempati simpul yang menghubungkan salah tafsir yang lazim tentang kompleksitas (Big-O, Omega, Theta dengan pakem membuktikan kebenaran greedy adalah bagian tersulit; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>E. Sejarah singkat pemahaman tentang kompleksitas (Big-O, Omega, Theta</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan kompleksitas (Big-O, Omega, Theta secara tepat dalam rangkaian salah tafsir yang lazim tentang kompleksitas (Big-O, Omega, Theta. Pada akhir subbab, pembaca sanggup membedakan kompleksitas (Big-O dari omega dan memilih pendekatan yang tepat untuk masing-masing di dalam salah tafsir yang lazim tentang kompleksitas (Big-O, Omega, Theta.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang kompleksitas (Big-O dalam salah tafsir yang lazim tentang kompleksitas (Big-O, Omega, Theta</li>
    <li>Pokok omega pada subbab ini</li>
    <li>Pokok theta pada subbab ini</li>
    <li>Kerangka: divide and conquer memecah lalu menggabungkan solusi; kerangka kerja terkait: membuktikan kebenaran greedy adalah bagian tersulit</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah kompleksitas (Big-O, Omega, Theta, dibaca persis dalam pakem kelompok Desain dan Analisis Algoritma: notasi Big-O adalah batas atas asimtotik pertumbuhan. Unsur istilah yang menyusunnya (kompleksitas (Big-O; omega; theta) diurai lebih dulu, sebab kekeliruan pada salah tafsir yang lazim tentang kompleksitas (Big-O, Omega, Theta umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: kompleksitas waktu dan ruang dianalisis terpisah. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks kompleksitas (Big-O, Omega, Theta.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada kompleksitas (Big-O, Omega, Theta, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang salah tafsir yang lazim tentang kompleksitas (Big-O, Omega, Theta yang memuat kompleksitas (Big-O: diketahui dan ditanyakan ditulis lebih dulu, pakem divide and conquer memecah lalu menggabungkan solusi diterapkan pada kompleksitas (Big-O, Omega, Theta baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada kompleksitas (Big-O diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada kompleksitas (Big-O, Omega, Theta, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam salah tafsir yang lazim tentang kompleksitas (Big-O, Omega, Theta. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait kompleksitas (Big-O, Omega, Theta") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan kompleksitas (Big-O, Omega, Theta") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait kompleksitas (Big-O, Omega, Theta" sebagai bekal masuk; tanpa bekal itu, kompleksitas (Big-O, Omega, Theta kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan kompleksitas (Big-O, Omega, Theta", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Algoritma dan Struktur Data, pokok ini bertumpu pada pakem greedy memilih optimum lokal di setiap tahap dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>F. Teknik pengukuran yang terkait dengan kompleksitas (Big-O, Omega, Theta</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan kompleksitas (Big-O, Omega, Theta secara tepat dalam rangkaian salah tafsir yang lazim tentang kompleksitas (Big-O, Omega, Theta. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai kompleksitas (Big-O — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan kompleksitas (Big-O dalam salah tafsir yang lazim tentang kompleksitas (Big-O, Omega, Theta</li>
    <li>Pokok omega pada subbab ini</li>
    <li>Pokok theta pada subbab ini</li>
    <li>Kerangka: membuktikan kebenaran greedy adalah bagian tersulit; kerangka kerja terkait: greedy memilih optimum lokal di setiap tahap</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti kompleksitas (Big-O, Omega, Theta sebagaimana dirumuskan pakem kelompok Desain dan Analisis Algoritma: kompleksitas waktu dan ruang dianalisis terpisah. Pembaca dikenalkan pada kosakata pokoknya — kompleksitas (Big-O; omega; theta — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di salah tafsir yang lazim tentang kompleksitas (Big-O, Omega, Theta, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur kompleksitas (Big-O, Omega, Theta diringkas oleh pakem kelompok berikut: notasi Big-O adalah batas atas asimtotik pertumbuhan. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi kompleksitas (Big-O, Omega, Theta pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus kompleksitas (Big-O dari awal sampai akhir: rumusan soal, penerapan pakem membuktikan kebenaran greedy adalah bagian tersulit pada kompleksitas (Big-O, Omega, Theta, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data kompleksitas (Big-O yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang kompleksitas (Big-O, Omega, Theta dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam salah tafsir yang lazim tentang kompleksitas (Big-O, Omega, Theta. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang kompleksitas (Big-O, Omega, Theta") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang kompleksitas (Big-O, Omega, Theta" sebagai bekal masuk; tanpa bekal itu, kompleksitas (Big-O, Omega, Theta kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal salah tafsir yang lazim tentang kompleksitas (Big-O, Omega, Theta untuk dipakai pada bab berikutnya, "Keterkaitan amortized) dengan bahasan lain di buku ini". Kedudukan subbab ini pada cabang Algoritma dan Struktur Data ditopang oleh pakem greedy memilih optimum lokal di setiap tahap; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil kompleksitas (Big-O, Omega, Theta sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada kompleksitas (Big-O, Omega, Theta rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam salah tafsir yang lazim tentang kompleksitas (Big-O, Omega, Theta. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem notasi Big-O adalah batas atas asimtotik pertumbuhan, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

</details>

<details>
<summary><h2>Bab 7: Keterkaitan amortized) dengan bahasan lain di buku ini</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Kompleksitas: Big-O, Omega, dan Theta" (Bidang Ilmu Komputer, cabang Algoritma dan Struktur Data, kelompok Desain dan Analisis Algoritma). Isi bab bergerak melalui penerapan amortized) pada kasus nyata; Batas keabsahan dan kegagalan model amortized); Sejarah singkat pemahaman tentang amortized); Teknik pengukuran yang terkait dengan amortized). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan keterkaitan amortized) dengan bahasan lain di buku ini sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Penerapan amortized) pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan amortized) secara tepat dalam rangkaian keterkaitan amortized) dengan bahasan lain di buku ini. Pada akhir subbab, pembaca sanggup membedakan amortized) dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam keterkaitan amortized) dengan bahasan lain di buku ini.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan amortized) pada kasus nyata dalam keterkaitan amortized) dengan bahasan lain di buku ini</li>
    <li>Kerangka: kompleksitas waktu dan ruang dianalisis terpisah; kerangka kerja terkait: notasi Big-O adalah batas atas asimtotik pertumbuhan</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: amortized) dipahami mengikuti pakem kelompok Desain dan Analisis Algoritma — kompleksitas waktu dan ruang dianalisis terpisah. Unsur istilah yang menyusunnya (amortized)) diurai lebih dulu, sebab kekeliruan pada keterkaitan amortized) dengan bahasan lain di buku ini umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada amortized) bertumpu pada pakem kelompok ini: membuktikan kebenaran greedy adalah bagian tersulit. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal amortized) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi keterkaitan amortized) dengan bahasan lain di buku ini diambil kasus yang memuat amortized), lalu amortized) dikerjakan mengikuti pakem divide and conquer memecah lalu menggabungkan solusi sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data amortized) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga amortized) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini keterkaitan amortized) dengan bahasan lain di buku ini dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Batas keabsahan dan kegagalan model amortized)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, amortized) meletakkan bekal bagi seluruh rangkaian keterkaitan amortized) dengan bahasan lain di buku ini. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model amortized)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Algoritma dan Struktur Data, subbab ini menempati simpul yang menghubungkan keterkaitan amortized) dengan bahasan lain di buku ini dengan pakem pemrograman dinamis menyimpan hasil subproblem yang tak bebas; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada amortized), kekeliruan khas pembaca adalah tertukar antara amortized) dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>B. Batas keabsahan dan kegagalan model amortized)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan amortized) secara tepat dalam rangkaian keterkaitan amortized) dengan bahasan lain di buku ini. Pada akhir subbab, pembaca sanggup membedakan amortized) dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam keterkaitan amortized) dengan bahasan lain di buku ini.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam keterkaitan amortized) dengan bahasan lain di buku ini</li>
    <li>Pokok kegagalan model amortized) pada subbab ini</li>
    <li>Kerangka: greedy memilih optimum lokal di setiap tahap; dimensi hitung terkait: kompleksitas waktu dan ruang dianalisis terpisah</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah amortized), dibaca persis dalam pakem kelompok Desain dan Analisis Algoritma: notasi Big-O adalah batas atas asimtotik pertumbuhan. Istilah penyusunnya — amortized) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam keterkaitan amortized) dengan bahasan lain di buku ini. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: membuktikan kebenaran greedy adalah bagian tersulit. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks amortized).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada amortized), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang keterkaitan amortized) dengan bahasan lain di buku ini yang memuat amortized): diketahui dan ditanyakan ditulis lebih dulu, pakem divide and conquer memecah lalu menggabungkan solusi diterapkan pada amortized) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada amortized) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada amortized), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam keterkaitan amortized) dengan bahasan lain di buku ini. Ruang subbab sebelumnya ("Penerapan amortized) pada kasus nyata") dan subbab berikutnya ("Sejarah singkat pemahaman tentang amortized)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan amortized) pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, amortized) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang amortized)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Algoritma dan Struktur Data, pokok ini bertumpu pada pakem greedy memilih optimum lokal di setiap tahap dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>C. Sejarah singkat pemahaman tentang amortized)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan amortized) secara tepat dalam rangkaian keterkaitan amortized) dengan bahasan lain di buku ini. Pada akhir subbab, pembaca sanggup membedakan amortized) dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam keterkaitan amortized) dengan bahasan lain di buku ini.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang amortized) dalam keterkaitan amortized) dengan bahasan lain di buku ini</li>
    <li>Kerangka: notasi Big-O adalah batas atas asimtotik pertumbuhan; dimensi hitung terkait: divide and conquer memecah lalu menggabungkan solusi</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah amortized), dibaca persis dalam pakem kelompok Desain dan Analisis Algoritma: divide and conquer memecah lalu menggabungkan solusi. Pembaca dikenalkan pada kosakata pokoknya — amortized) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di keterkaitan amortized) dengan bahasan lain di buku ini, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: pemrograman dinamis menyimpan hasil subproblem yang tak bebas. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks amortized).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada amortized), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang keterkaitan amortized) dengan bahasan lain di buku ini yang memuat amortized): diketahui dan ditanyakan ditulis lebih dulu, pakem membuktikan kebenaran greedy adalah bagian tersulit diterapkan pada amortized) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada amortized) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada amortized), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam keterkaitan amortized) dengan bahasan lain di buku ini. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model amortized)") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan amortized)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model amortized)" sebagai bekal masuk; tanpa bekal itu, amortized) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan amortized)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Algoritma dan Struktur Data, pokok ini bertumpu pada pakem kompleksitas waktu dan ruang dianalisis terpisah dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>D. Teknik pengukuran yang terkait dengan amortized)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan amortized) secara tepat dalam rangkaian keterkaitan amortized) dengan bahasan lain di buku ini. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil amortized) dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan amortized) dalam keterkaitan amortized) dengan bahasan lain di buku ini</li>
    <li>Kerangka: greedy memilih optimum lokal di setiap tahap; dimensi hitung terkait: kompleksitas waktu dan ruang dianalisis terpisah</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti amortized) sebagaimana dirumuskan pakem kelompok Desain dan Analisis Algoritma: pemrograman dinamis menyimpan hasil subproblem yang tak bebas. Istilah penyusunnya — amortized) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam keterkaitan amortized) dengan bahasan lain di buku ini. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur amortized) diringkas oleh pakem kelompok berikut: notasi Big-O adalah batas atas asimtotik pertumbuhan. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi amortized) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus amortized) dari awal sampai akhir: rumusan soal, penerapan pakem divide and conquer memecah lalu menggabungkan solusi pada amortized), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data amortized) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang amortized) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam keterkaitan amortized) dengan bahasan lain di buku ini. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang amortized)") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam amortized)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang amortized)" sebagai bekal masuk; tanpa bekal itu, amortized) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam amortized)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Algoritma dan Struktur Data ditopang oleh pakem membuktikan kebenaran greedy adalah bagian tersulit; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil amortized) sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada amortized) rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam keterkaitan amortized) dengan bahasan lain di buku ini. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem notasi Big-O adalah batas atas asimtotik pertumbuhan, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>E. Perbandingan dengan pendekatan lain dalam amortized)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan amortized) secara tepat dalam rangkaian keterkaitan amortized) dengan bahasan lain di buku ini. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil amortized) dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam amortized) dalam keterkaitan amortized) dengan bahasan lain di buku ini</li>
    <li>Kerangka: divide and conquer memecah lalu menggabungkan solusi; kerangka kerja terkait: notasi Big-O adalah batas atas asimtotik pertumbuhan</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah amortized), dibaca persis dalam pakem kelompok Desain dan Analisis Algoritma: pemrograman dinamis menyimpan hasil subproblem yang tak bebas. Pembaca dikenalkan pada kosakata pokoknya — amortized) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di keterkaitan amortized) dengan bahasan lain di buku ini, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: divide and conquer memecah lalu menggabungkan solusi. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks amortized).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada amortized), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang keterkaitan amortized) dengan bahasan lain di buku ini yang memuat amortized): diketahui dan ditanyakan ditulis lebih dulu, pakem membuktikan kebenaran greedy adalah bagian tersulit diterapkan pada amortized) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada amortized) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada amortized), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini keterkaitan amortized) dengan bahasan lain di buku ini dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan amortized)") dan subbab berikutnya ("Sintesis sementara mengenai amortized)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan amortized)" sebagai bekal masuk; tanpa bekal itu, amortized) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai amortized)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Algoritma dan Struktur Data, pokok ini bertumpu pada pakem notasi Big-O adalah batas atas asimtotik pertumbuhan dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>F. Sintesis sementara mengenai amortized)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan amortized) secara tepat dalam rangkaian keterkaitan amortized) dengan bahasan lain di buku ini. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok amortized) tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai amortized) dalam keterkaitan amortized) dengan bahasan lain di buku ini</li>
    <li>Kerangka: kompleksitas waktu dan ruang dianalisis terpisah; dimensi hitung terkait: notasi Big-O adalah batas atas asimtotik pertumbuhan</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah amortized), dibaca persis dalam pakem kelompok Desain dan Analisis Algoritma: notasi Big-O adalah batas atas asimtotik pertumbuhan. Unsur istilah yang menyusunnya (amortized)) diurai lebih dulu, sebab kekeliruan pada keterkaitan amortized) dengan bahasan lain di buku ini umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: kompleksitas waktu dan ruang dianalisis terpisah. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks amortized).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada amortized), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang keterkaitan amortized) dengan bahasan lain di buku ini yang memuat amortized): diketahui dan ditanyakan ditulis lebih dulu, pakem pemrograman dinamis menyimpan hasil subproblem yang tak bebas diterapkan pada amortized) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada amortized) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada amortized), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam keterkaitan amortized) dengan bahasan lain di buku ini. Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam amortized)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Perbandingan dengan pendekatan lain dalam amortized)" sebagai bekal masuk; tanpa bekal itu, amortized) kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal keterkaitan amortized) dengan bahasan lain di buku ini untuk dipakai pada bab berikutnya, "Bukti dan data mengenai worst/average/best case". Pada peta cabang Algoritma dan Struktur Data, pokok ini bertumpu pada pakem divide and conquer memecah lalu menggabungkan solusi dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 8: Bukti dan data mengenai worst/average/best case</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Kompleksitas: Big-O, Omega, dan Theta" (Bidang Ilmu Komputer, cabang Algoritma dan Struktur Data, kelompok Desain dan Analisis Algoritma). Isi bab bergerak melalui pengertian worst/average/best case dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar worst/average/best case; Penerapan worst/average/best case pada kasus nyata; Salah tafsir yang lazim mengenai worst/average/best case. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan bukti dan data mengenai worst/average/best case sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian worst/average/best case dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan worst/average/best case secara tepat dalam rangkaian bukti dan data mengenai worst/average/best case. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil worst/average/best case dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian worst/average/best case dalam bukti dan data mengenai worst/average/best case</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: membuktikan kebenaran greedy adalah bagian tersulit; dimensi hitung terkait: kompleksitas waktu dan ruang dianalisis terpisah</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah worst/average/best case, dibaca persis dalam pakem kelompok Desain dan Analisis Algoritma: pemrograman dinamis menyimpan hasil subproblem yang tak bebas. Unsur istilah yang menyusunnya (worst/average/best case) diurai lebih dulu, sebab kekeliruan pada bukti dan data mengenai worst/average/best case umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: membuktikan kebenaran greedy adalah bagian tersulit. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks worst/average/best case.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada worst/average/best case, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang bukti dan data mengenai worst/average/best case yang memuat worst/average/best case: diketahui dan ditanyakan ditulis lebih dulu, pakem notasi Big-O adalah batas atas asimtotik pertumbuhan diterapkan pada worst/average/best case baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada worst/average/best case diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada worst/average/best case, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam bukti dan data mengenai worst/average/best case. Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar worst/average/best case") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, worst/average/best case meletakkan bekal bagi seluruh rangkaian bukti dan data mengenai worst/average/best case. Ke depan, hasilnya diteruskan ke "Besaran penentu dan hubungan dasar worst/average/best case", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Algoritma dan Struktur Data, pokok ini bertumpu pada pakem divide and conquer memecah lalu menggabungkan solusi dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar worst/average/best case</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan worst/average/best case secara tepat dalam rangkaian bukti dan data mengenai worst/average/best case. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok worst/average/best case tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam bukti dan data mengenai worst/average/best case</li>
    <li>Pokok hubungan dasar worst/average/best case pada subbab ini</li>
    <li>Kerangka: notasi Big-O adalah batas atas asimtotik pertumbuhan; kerangka kerja terkait: divide and conquer memecah lalu menggabungkan solusi</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti worst/average/best case sebagaimana dirumuskan pakem kelompok Desain dan Analisis Algoritma: greedy memilih optimum lokal di setiap tahap. Pembaca dikenalkan pada kosakata pokoknya — worst/average/best case — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di bukti dan data mengenai worst/average/best case, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur worst/average/best case diringkas oleh pakem kelompok berikut: kompleksitas waktu dan ruang dianalisis terpisah. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi worst/average/best case pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus worst/average/best case dari awal sampai akhir: rumusan soal, penerapan pakem notasi Big-O adalah batas atas asimtotik pertumbuhan pada worst/average/best case, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data worst/average/best case yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang worst/average/best case dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam bukti dan data mengenai worst/average/best case. Ruang subbab sebelumnya ("Pengertian worst/average/best case dan kedudukannya dalam bab ini") dan subbab berikutnya ("Penerapan worst/average/best case pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian worst/average/best case dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, worst/average/best case kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan worst/average/best case pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Algoritma dan Struktur Data ditopang oleh pakem divide and conquer memecah lalu menggabungkan solusi; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil worst/average/best case sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada worst/average/best case rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam bukti dan data mengenai worst/average/best case. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem kompleksitas waktu dan ruang dianalisis terpisah, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>C. Penerapan worst/average/best case pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan worst/average/best case secara tepat dalam rangkaian bukti dan data mengenai worst/average/best case. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok worst/average/best case tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan worst/average/best case pada kasus nyata dalam bukti dan data mengenai worst/average/best case</li>
    <li>Kerangka: greedy memilih optimum lokal di setiap tahap; kerangka kerja terkait: kompleksitas waktu dan ruang dianalisis terpisah</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: worst/average/best case dipahami mengikuti pakem kelompok Desain dan Analisis Algoritma — notasi Big-O adalah batas atas asimtotik pertumbuhan. Istilah penyusunnya — worst/average/best case — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam bukti dan data mengenai worst/average/best case. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada worst/average/best case bertumpu pada pakem kelompok ini: divide and conquer memecah lalu menggabungkan solusi. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal worst/average/best case dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi bukti dan data mengenai worst/average/best case diambil kasus yang memuat worst/average/best case, lalu worst/average/best case dikerjakan mengikuti pakem kompleksitas waktu dan ruang dianalisis terpisah sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data worst/average/best case dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga worst/average/best case harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam bukti dan data mengenai worst/average/best case. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar worst/average/best case") dan subbab berikutnya ("Salah tafsir yang lazim mengenai worst/average/best case") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar worst/average/best case" sebagai bekal masuk; tanpa bekal itu, worst/average/best case kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai worst/average/best case", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Algoritma dan Struktur Data, subbab ini menempati simpul yang menghubungkan bukti dan data mengenai worst/average/best case dengan pakem pemrograman dinamis menyimpan hasil subproblem yang tak bebas; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada worst/average/best case, kekeliruan khas pembaca adalah tertukar antara worst/average/best case dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>D. Salah tafsir yang lazim mengenai worst/average/best case</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan worst/average/best case secara tepat dalam rangkaian bukti dan data mengenai worst/average/best case. Pada akhir subbab, pembaca sanggup membedakan worst/average/best case dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam bukti dan data mengenai worst/average/best case.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai worst/average/best case dalam bukti dan data mengenai worst/average/best case</li>
    <li>Kerangka: membuktikan kebenaran greedy adalah bagian tersulit; kerangka kerja terkait: kompleksitas waktu dan ruang dianalisis terpisah</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah worst/average/best case, dibaca persis dalam pakem kelompok Desain dan Analisis Algoritma: kompleksitas waktu dan ruang dianalisis terpisah. Unsur istilah yang menyusunnya (worst/average/best case) diurai lebih dulu, sebab kekeliruan pada bukti dan data mengenai worst/average/best case umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: membuktikan kebenaran greedy adalah bagian tersulit. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks worst/average/best case.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada worst/average/best case, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang bukti dan data mengenai worst/average/best case yang memuat worst/average/best case: diketahui dan ditanyakan ditulis lebih dulu, pakem greedy memilih optimum lokal di setiap tahap diterapkan pada worst/average/best case baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada worst/average/best case diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada worst/average/best case, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam bukti dan data mengenai worst/average/best case. Ruang subbab sebelumnya ("Penerapan worst/average/best case pada kasus nyata") dan subbab berikutnya ("Sejarah singkat pemahaman tentang worst/average/best case") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan worst/average/best case pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, worst/average/best case kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang worst/average/best case", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Algoritma dan Struktur Data, pokok ini bertumpu pada pakem notasi Big-O adalah batas atas asimtotik pertumbuhan dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada worst/average/best case ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (membuktikan kebenaran greedy adalah bagian tersulit); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>E. Sejarah singkat pemahaman tentang worst/average/best case</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan worst/average/best case secara tepat dalam rangkaian bukti dan data mengenai worst/average/best case. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok worst/average/best case tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang worst/average/best case dalam bukti dan data mengenai worst/average/best case</li>
    <li>Kerangka: membuktikan kebenaran greedy adalah bagian tersulit; dimensi hitung terkait: greedy memilih optimum lokal di setiap tahap</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti worst/average/best case sebagaimana dirumuskan pakem kelompok Desain dan Analisis Algoritma: divide and conquer memecah lalu menggabungkan solusi. Unsur istilah yang menyusunnya (worst/average/best case) diurai lebih dulu, sebab kekeliruan pada bukti dan data mengenai worst/average/best case umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur worst/average/best case diringkas oleh pakem kelompok berikut: greedy memilih optimum lokal di setiap tahap. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi worst/average/best case pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus worst/average/best case dari awal sampai akhir: rumusan soal, penerapan pakem notasi Big-O adalah batas atas asimtotik pertumbuhan pada worst/average/best case, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data worst/average/best case yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang worst/average/best case dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam bukti dan data mengenai worst/average/best case. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai worst/average/best case") dan subbab berikutnya ("Sintesis sementara mengenai worst/average/best case") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai worst/average/best case" sebagai bekal masuk; tanpa bekal itu, worst/average/best case kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai worst/average/best case", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Algoritma dan Struktur Data ditopang oleh pakem kompleksitas waktu dan ruang dianalisis terpisah; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil worst/average/best case sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>F. Sintesis sementara mengenai worst/average/best case</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan worst/average/best case secara tepat dalam rangkaian bukti dan data mengenai worst/average/best case. Pada akhir subbab, pembaca sanggup membedakan worst/average/best case dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam bukti dan data mengenai worst/average/best case.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai worst/average/best case dalam bukti dan data mengenai worst/average/best case</li>
    <li>Kerangka: greedy memilih optimum lokal di setiap tahap; dimensi hitung terkait: pemrograman dinamis menyimpan hasil subproblem yang tak bebas</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti worst/average/best case sebagaimana dirumuskan pakem kelompok Desain dan Analisis Algoritma: pemrograman dinamis menyimpan hasil subproblem yang tak bebas. Pembaca dikenalkan pada kosakata pokoknya — worst/average/best case — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di bukti dan data mengenai worst/average/best case, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur worst/average/best case diringkas oleh pakem kelompok berikut: membuktikan kebenaran greedy adalah bagian tersulit. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi worst/average/best case pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus worst/average/best case dari awal sampai akhir: rumusan soal, penerapan pakem kompleksitas waktu dan ruang dianalisis terpisah pada worst/average/best case, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data worst/average/best case yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang worst/average/best case dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam bukti dan data mengenai worst/average/best case. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang worst/average/best case") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang worst/average/best case" sebagai bekal masuk; tanpa bekal itu, worst/average/best case kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal bukti dan data mengenai worst/average/best case untuk dipakai pada bab berikutnya, "Keterkaitan waktu vs ruang dengan bahasan lain di buku ini". Kedudukan subbab ini pada cabang Algoritma dan Struktur Data ditopang oleh pakem greedy memilih optimum lokal di setiap tahap; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil worst/average/best case sebagai bahan mentahnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 9: Keterkaitan waktu vs ruang dengan bahasan lain di buku ini</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Kompleksitas: Big-O, Omega, dan Theta" (Bidang Ilmu Komputer, cabang Algoritma dan Struktur Data, kelompok Desain dan Analisis Algoritma). Isi bab bergerak melalui pengertian waktu vs ruang dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar waktu vs ruang; Bukti, data, dan contoh pendukung waktu vs ruang; Penerapan waktu vs ruang pada kasus nyata. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan keterkaitan waktu vs ruang dengan bahasan lain di buku ini sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian waktu vs ruang dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan waktu vs ruang secara tepat dalam rangkaian keterkaitan waktu vs ruang dengan bahasan lain di buku ini. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok waktu vs ruang tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian waktu vs ruang dalam keterkaitan waktu vs ruang dengan bahasan lain di buku ini</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: membuktikan kebenaran greedy adalah bagian tersulit; dimensi hitung terkait: divide and conquer memecah lalu menggabungkan solusi</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti waktu vs ruang sebagaimana dirumuskan pakem kelompok Desain dan Analisis Algoritma: kompleksitas waktu dan ruang dianalisis terpisah. Unsur istilah yang menyusunnya (waktu vs ruang) diurai lebih dulu, sebab kekeliruan pada keterkaitan waktu vs ruang dengan bahasan lain di buku ini umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur waktu vs ruang diringkas oleh pakem kelompok berikut: divide and conquer memecah lalu menggabungkan solusi. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi waktu vs ruang pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus waktu vs ruang dari awal sampai akhir: rumusan soal, penerapan pakem membuktikan kebenaran greedy adalah bagian tersulit pada waktu vs ruang, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data waktu vs ruang yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang waktu vs ruang dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam keterkaitan waktu vs ruang dengan bahasan lain di buku ini. Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar waktu vs ruang") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, waktu vs ruang meletakkan bekal bagi seluruh rangkaian keterkaitan waktu vs ruang dengan bahasan lain di buku ini. Ke depan, hasilnya diteruskan ke "Besaran penentu dan hubungan dasar waktu vs ruang", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Algoritma dan Struktur Data ditopang oleh pakem notasi Big-O adalah batas atas asimtotik pertumbuhan; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil waktu vs ruang sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar waktu vs ruang</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan waktu vs ruang secara tepat dalam rangkaian keterkaitan waktu vs ruang dengan bahasan lain di buku ini. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok waktu vs ruang tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam keterkaitan waktu vs ruang dengan bahasan lain di buku ini</li>
    <li>Pokok hubungan dasar waktu vs ruang pada subbab ini</li>
    <li>Kerangka: kompleksitas waktu dan ruang dianalisis terpisah; dimensi hitung terkait: membuktikan kebenaran greedy adalah bagian tersulit</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: waktu vs ruang dipahami mengikuti pakem kelompok Desain dan Analisis Algoritma — kompleksitas waktu dan ruang dianalisis terpisah. Pembaca dikenalkan pada kosakata pokoknya — waktu vs ruang — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di keterkaitan waktu vs ruang dengan bahasan lain di buku ini, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada waktu vs ruang bertumpu pada pakem kelompok ini: greedy memilih optimum lokal di setiap tahap. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal waktu vs ruang dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi keterkaitan waktu vs ruang dengan bahasan lain di buku ini diambil kasus yang memuat waktu vs ruang, lalu waktu vs ruang dikerjakan mengikuti pakem pemrograman dinamis menyimpan hasil subproblem yang tak bebas sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data waktu vs ruang dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga waktu vs ruang harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam keterkaitan waktu vs ruang dengan bahasan lain di buku ini. Ruang subbab sebelumnya ("Pengertian waktu vs ruang dan kedudukannya dalam bab ini") dan subbab berikutnya ("Bukti, data, dan contoh pendukung waktu vs ruang") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian waktu vs ruang dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, waktu vs ruang kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung waktu vs ruang", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Algoritma dan Struktur Data, subbab ini menempati simpul yang menghubungkan keterkaitan waktu vs ruang dengan bahasan lain di buku ini dengan pakem divide and conquer memecah lalu menggabungkan solusi; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada waktu vs ruang, kekeliruan khas pembaca adalah tertukar antara waktu vs ruang dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>C. Bukti, data, dan contoh pendukung waktu vs ruang</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan waktu vs ruang secara tepat dalam rangkaian keterkaitan waktu vs ruang dengan bahasan lain di buku ini. Pada akhir subbab, pembaca sanggup membedakan waktu vs ruang dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam keterkaitan waktu vs ruang dengan bahasan lain di buku ini.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam keterkaitan waktu vs ruang dengan bahasan lain di buku ini</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung waktu vs ruang pada subbab ini</li>
    <li>Kerangka: divide and conquer memecah lalu menggabungkan solusi; kerangka kerja terkait: membuktikan kebenaran greedy adalah bagian tersulit</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah waktu vs ruang, dibaca persis dalam pakem kelompok Desain dan Analisis Algoritma: kompleksitas waktu dan ruang dianalisis terpisah. Unsur istilah yang menyusunnya (waktu vs ruang) diurai lebih dulu, sebab kekeliruan pada keterkaitan waktu vs ruang dengan bahasan lain di buku ini umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: divide and conquer memecah lalu menggabungkan solusi. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks waktu vs ruang.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada waktu vs ruang, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang keterkaitan waktu vs ruang dengan bahasan lain di buku ini yang memuat waktu vs ruang: diketahui dan ditanyakan ditulis lebih dulu, pakem greedy memilih optimum lokal di setiap tahap diterapkan pada waktu vs ruang baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada waktu vs ruang diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada waktu vs ruang, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini keterkaitan waktu vs ruang dengan bahasan lain di buku ini dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar waktu vs ruang") dan subbab berikutnya ("Penerapan waktu vs ruang pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar waktu vs ruang" sebagai bekal masuk; tanpa bekal itu, waktu vs ruang kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan waktu vs ruang pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Algoritma dan Struktur Data, pokok ini bertumpu pada pakem pemrograman dinamis menyimpan hasil subproblem yang tak bebas dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>D. Penerapan waktu vs ruang pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan waktu vs ruang secara tepat dalam rangkaian keterkaitan waktu vs ruang dengan bahasan lain di buku ini. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai waktu vs ruang — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan waktu vs ruang pada kasus nyata dalam keterkaitan waktu vs ruang dengan bahasan lain di buku ini</li>
    <li>Kerangka: divide and conquer memecah lalu menggabungkan solusi; dimensi hitung terkait: pemrograman dinamis menyimpan hasil subproblem yang tak bebas</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: waktu vs ruang dipahami mengikuti pakem kelompok Desain dan Analisis Algoritma — kompleksitas waktu dan ruang dianalisis terpisah. Unsur istilah yang menyusunnya (waktu vs ruang) diurai lebih dulu, sebab kekeliruan pada keterkaitan waktu vs ruang dengan bahasan lain di buku ini umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada waktu vs ruang bertumpu pada pakem kelompok ini: membuktikan kebenaran greedy adalah bagian tersulit. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal waktu vs ruang dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi keterkaitan waktu vs ruang dengan bahasan lain di buku ini diambil kasus yang memuat waktu vs ruang, lalu waktu vs ruang dikerjakan mengikuti pakem divide and conquer memecah lalu menggabungkan solusi sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data waktu vs ruang dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga waktu vs ruang harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam keterkaitan waktu vs ruang dengan bahasan lain di buku ini. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung waktu vs ruang") dan subbab berikutnya ("Batas keabsahan dan kegagalan model waktu vs ruang") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung waktu vs ruang" sebagai bekal masuk; tanpa bekal itu, waktu vs ruang kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model waktu vs ruang", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Algoritma dan Struktur Data, subbab ini menempati simpul yang menghubungkan keterkaitan waktu vs ruang dengan bahasan lain di buku ini dengan pakem notasi Big-O adalah batas atas asimtotik pertumbuhan; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada waktu vs ruang, kekeliruan khas pembaca adalah tertukar antara waktu vs ruang dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>E. Batas keabsahan dan kegagalan model waktu vs ruang</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan waktu vs ruang secara tepat dalam rangkaian keterkaitan waktu vs ruang dengan bahasan lain di buku ini. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok waktu vs ruang tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam keterkaitan waktu vs ruang dengan bahasan lain di buku ini</li>
    <li>Pokok kegagalan model waktu vs ruang pada subbab ini</li>
    <li>Kerangka: notasi Big-O adalah batas atas asimtotik pertumbuhan; dimensi hitung terkait: pemrograman dinamis menyimpan hasil subproblem yang tak bebas</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti waktu vs ruang sebagaimana dirumuskan pakem kelompok Desain dan Analisis Algoritma: kompleksitas waktu dan ruang dianalisis terpisah. Istilah penyusunnya — waktu vs ruang — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam keterkaitan waktu vs ruang dengan bahasan lain di buku ini. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur waktu vs ruang diringkas oleh pakem kelompok berikut: notasi Big-O adalah batas atas asimtotik pertumbuhan. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi waktu vs ruang pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus waktu vs ruang dari awal sampai akhir: rumusan soal, penerapan pakem membuktikan kebenaran greedy adalah bagian tersulit pada waktu vs ruang, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data waktu vs ruang yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang waktu vs ruang dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini keterkaitan waktu vs ruang dengan bahasan lain di buku ini dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Penerapan waktu vs ruang pada kasus nyata") dan subbab berikutnya ("Salah tafsir yang lazim mengenai waktu vs ruang") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan waktu vs ruang pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, waktu vs ruang kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai waktu vs ruang", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Algoritma dan Struktur Data ditopang oleh pakem divide and conquer memecah lalu menggabungkan solusi; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil waktu vs ruang sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>F. Salah tafsir yang lazim mengenai waktu vs ruang</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan waktu vs ruang secara tepat dalam rangkaian keterkaitan waktu vs ruang dengan bahasan lain di buku ini. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai waktu vs ruang — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai waktu vs ruang dalam keterkaitan waktu vs ruang dengan bahasan lain di buku ini</li>
    <li>Kerangka: notasi Big-O adalah batas atas asimtotik pertumbuhan; kerangka kerja terkait: greedy memilih optimum lokal di setiap tahap</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti waktu vs ruang sebagaimana dirumuskan pakem kelompok Desain dan Analisis Algoritma: kompleksitas waktu dan ruang dianalisis terpisah. Unsur istilah yang menyusunnya (waktu vs ruang) diurai lebih dulu, sebab kekeliruan pada keterkaitan waktu vs ruang dengan bahasan lain di buku ini umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur waktu vs ruang diringkas oleh pakem kelompok berikut: pemrograman dinamis menyimpan hasil subproblem yang tak bebas. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi waktu vs ruang pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus waktu vs ruang dari awal sampai akhir: rumusan soal, penerapan pakem divide and conquer memecah lalu menggabungkan solusi pada waktu vs ruang, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data waktu vs ruang yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang waktu vs ruang dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini keterkaitan waktu vs ruang dengan bahasan lain di buku ini dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model waktu vs ruang") dan subbab berikutnya ("Sejarah singkat pemahaman tentang waktu vs ruang") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model waktu vs ruang" sebagai bekal masuk; tanpa bekal itu, waktu vs ruang kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang waktu vs ruang", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Algoritma dan Struktur Data ditopang oleh pakem greedy memilih optimum lokal di setiap tahap; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil waktu vs ruang sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada waktu vs ruang rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam keterkaitan waktu vs ruang dengan bahasan lain di buku ini. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem pemrograman dinamis menyimpan hasil subproblem yang tak bebas, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>G. Sejarah singkat pemahaman tentang waktu vs ruang</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan waktu vs ruang secara tepat dalam rangkaian keterkaitan waktu vs ruang dengan bahasan lain di buku ini. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok waktu vs ruang tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang waktu vs ruang dalam keterkaitan waktu vs ruang dengan bahasan lain di buku ini</li>
    <li>Kerangka: greedy memilih optimum lokal di setiap tahap; kerangka kerja terkait: pemrograman dinamis menyimpan hasil subproblem yang tak bebas</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: waktu vs ruang dipahami mengikuti pakem kelompok Desain dan Analisis Algoritma — kompleksitas waktu dan ruang dianalisis terpisah. Unsur istilah yang menyusunnya (waktu vs ruang) diurai lebih dulu, sebab kekeliruan pada keterkaitan waktu vs ruang dengan bahasan lain di buku ini umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada waktu vs ruang bertumpu pada pakem kelompok ini: notasi Big-O adalah batas atas asimtotik pertumbuhan. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal waktu vs ruang dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi keterkaitan waktu vs ruang dengan bahasan lain di buku ini diambil kasus yang memuat waktu vs ruang, lalu waktu vs ruang dikerjakan mengikuti pakem divide and conquer memecah lalu menggabungkan solusi sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data waktu vs ruang dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga waktu vs ruang harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam keterkaitan waktu vs ruang dengan bahasan lain di buku ini. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai waktu vs ruang") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai waktu vs ruang" sebagai bekal masuk; tanpa bekal itu, waktu vs ruang kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal keterkaitan waktu vs ruang dengan bahasan lain di buku ini untuk dipakai pada bab berikutnya, "Amortized)". Dalam susunan cabang Algoritma dan Struktur Data, subbab ini menempati simpul yang menghubungkan keterkaitan waktu vs ruang dengan bahasan lain di buku ini dengan pakem greedy memilih optimum lokal di setiap tahap; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 10: Amortized)</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Kompleksitas: Big-O, Omega, dan Theta" (Bidang Ilmu Komputer, cabang Algoritma dan Struktur Data, kelompok Desain dan Analisis Algoritma). Isi bab bergerak melalui mekanisme amortized) langkah demi langkah; Bukti, data, dan contoh pendukung amortized); Salah tafsir yang lazim mengenai amortized); Pertanyaan terbuka terkait amortized). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan amortized) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Mekanisme amortized) langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan amortized) secara tepat dalam rangkaian amortized). Pada akhir subbab, pembaca sanggup membedakan amortized) dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam amortized).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme amortized) langkah demi langkah dalam amortized)</li>
    <li>Kerangka: notasi Big-O adalah batas atas asimtotik pertumbuhan; dimensi hitung terkait: pemrograman dinamis menyimpan hasil subproblem yang tak bebas</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah amortized), dibaca persis dalam pakem kelompok Desain dan Analisis Algoritma: notasi Big-O adalah batas atas asimtotik pertumbuhan. Istilah penyusunnya — amortized) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam amortized). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: pemrograman dinamis menyimpan hasil subproblem yang tak bebas. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks amortized).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada amortized), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang amortized) yang memuat amortized): diketahui dan ditanyakan ditulis lebih dulu, pakem divide and conquer memecah lalu menggabungkan solusi diterapkan pada amortized) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada amortized) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada amortized), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam amortized). Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung amortized)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, amortized) meletakkan bekal bagi seluruh rangkaian amortized). Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung amortized)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Algoritma dan Struktur Data, pokok ini bertumpu pada pakem membuktikan kebenaran greedy adalah bagian tersulit dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada amortized) ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (pemrograman dinamis menyimpan hasil subproblem yang tak bebas); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung amortized)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan amortized) secara tepat dalam rangkaian amortized). Pada akhir subbab, pembaca sanggup membedakan amortized) dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam amortized).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam amortized)</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung amortized) pada subbab ini</li>
    <li>Kerangka: membuktikan kebenaran greedy adalah bagian tersulit; kerangka kerja terkait: greedy memilih optimum lokal di setiap tahap</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah amortized), dibaca persis dalam pakem kelompok Desain dan Analisis Algoritma: divide and conquer memecah lalu menggabungkan solusi. Pembaca dikenalkan pada kosakata pokoknya — amortized) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di amortized), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: kompleksitas waktu dan ruang dianalisis terpisah. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks amortized).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada amortized), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang amortized) yang memuat amortized): diketahui dan ditanyakan ditulis lebih dulu, pakem membuktikan kebenaran greedy adalah bagian tersulit diterapkan pada amortized) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada amortized) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada amortized), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini amortized) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Mekanisme amortized) langkah demi langkah") dan subbab berikutnya ("Salah tafsir yang lazim mengenai amortized)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme amortized) langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, amortized) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai amortized)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Algoritma dan Struktur Data, pokok ini bertumpu pada pakem notasi Big-O adalah batas atas asimtotik pertumbuhan dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>C. Salah tafsir yang lazim mengenai amortized)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan amortized) secara tepat dalam rangkaian amortized). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok amortized) tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai amortized) dalam amortized)</li>
    <li>Kerangka: kompleksitas waktu dan ruang dianalisis terpisah; kerangka kerja terkait: pemrograman dinamis menyimpan hasil subproblem yang tak bebas</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah amortized), dibaca persis dalam pakem kelompok Desain dan Analisis Algoritma: kompleksitas waktu dan ruang dianalisis terpisah. Istilah penyusunnya — amortized) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam amortized). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: greedy memilih optimum lokal di setiap tahap. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks amortized).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada amortized), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang amortized) yang memuat amortized): diketahui dan ditanyakan ditulis lebih dulu, pakem membuktikan kebenaran greedy adalah bagian tersulit diterapkan pada amortized) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada amortized) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada amortized), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam amortized). Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung amortized)") dan subbab berikutnya ("Pertanyaan terbuka terkait amortized)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung amortized)" sebagai bekal masuk; tanpa bekal itu, amortized) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait amortized)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Algoritma dan Struktur Data, pokok ini bertumpu pada pakem pemrograman dinamis menyimpan hasil subproblem yang tak bebas dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada amortized) ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (greedy memilih optimum lokal di setiap tahap); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>D. Pertanyaan terbuka terkait amortized)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan amortized) secara tepat dalam rangkaian amortized). Pada akhir subbab, pembaca sanggup membedakan amortized) dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam amortized).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait amortized) dalam amortized)</li>
    <li>Kerangka: greedy memilih optimum lokal di setiap tahap; dimensi hitung terkait: notasi Big-O adalah batas atas asimtotik pertumbuhan</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti amortized) sebagaimana dirumuskan pakem kelompok Desain dan Analisis Algoritma: notasi Big-O adalah batas atas asimtotik pertumbuhan. Unsur istilah yang menyusunnya (amortized)) diurai lebih dulu, sebab kekeliruan pada amortized) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur amortized) diringkas oleh pakem kelompok berikut: divide and conquer memecah lalu menggabungkan solusi. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi amortized) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus amortized) dari awal sampai akhir: rumusan soal, penerapan pakem membuktikan kebenaran greedy adalah bagian tersulit pada amortized), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data amortized) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang amortized) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam amortized). Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai amortized)") dan subbab berikutnya ("Sejarah singkat pemahaman tentang amortized)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai amortized)" sebagai bekal masuk; tanpa bekal itu, amortized) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang amortized)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Algoritma dan Struktur Data ditopang oleh pakem greedy memilih optimum lokal di setiap tahap; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil amortized) sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>E. Sejarah singkat pemahaman tentang amortized)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan amortized) secara tepat dalam rangkaian amortized). Pada akhir subbab, pembaca sanggup membedakan amortized) dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam amortized).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang amortized) dalam amortized)</li>
    <li>Kerangka: greedy memilih optimum lokal di setiap tahap; kerangka kerja terkait: membuktikan kebenaran greedy adalah bagian tersulit</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti amortized) sebagaimana dirumuskan pakem kelompok Desain dan Analisis Algoritma: greedy memilih optimum lokal di setiap tahap. Unsur istilah yang menyusunnya (amortized)) diurai lebih dulu, sebab kekeliruan pada amortized) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur amortized) diringkas oleh pakem kelompok berikut: kompleksitas waktu dan ruang dianalisis terpisah. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi amortized) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus amortized) dari awal sampai akhir: rumusan soal, penerapan pakem membuktikan kebenaran greedy adalah bagian tersulit pada amortized), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data amortized) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang amortized) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini amortized) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait amortized)") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan amortized)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait amortized)" sebagai bekal masuk; tanpa bekal itu, amortized) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan amortized)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Algoritma dan Struktur Data ditopang oleh pakem pemrograman dinamis menyimpan hasil subproblem yang tak bebas; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil amortized) sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>F. Teknik pengukuran yang terkait dengan amortized)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan amortized) secara tepat dalam rangkaian amortized). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok amortized) tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan amortized) dalam amortized)</li>
    <li>Kerangka: kompleksitas waktu dan ruang dianalisis terpisah; dimensi hitung terkait: greedy memilih optimum lokal di setiap tahap</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti amortized) sebagaimana dirumuskan pakem kelompok Desain dan Analisis Algoritma: pemrograman dinamis menyimpan hasil subproblem yang tak bebas. Unsur istilah yang menyusunnya (amortized)) diurai lebih dulu, sebab kekeliruan pada amortized) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur amortized) diringkas oleh pakem kelompok berikut: divide and conquer memecah lalu menggabungkan solusi. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi amortized) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus amortized) dari awal sampai akhir: rumusan soal, penerapan pakem membuktikan kebenaran greedy adalah bagian tersulit pada amortized), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data amortized) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang amortized) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam amortized). Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang amortized)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang amortized)" sebagai bekal masuk; tanpa bekal itu, amortized) kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal amortized) untuk dipakai pada bab berikutnya, "Model teoretis untuk aplikasi (optimasi kode, wawancara teknis)". Kedudukan subbab ini pada cabang Algoritma dan Struktur Data ditopang oleh pakem kompleksitas waktu dan ruang dianalisis terpisah; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil amortized) sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada amortized) rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam amortized). Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem divide and conquer memecah lalu menggabungkan solusi, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

</details>

<details>
<summary><h2>Bab 11: Model teoretis untuk aplikasi (optimasi kode, wawancara teknis)</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Kompleksitas: Big-O, Omega, dan Theta" (Bidang Ilmu Komputer, cabang Algoritma dan Struktur Data, kelompok Desain dan Analisis Algoritma). Isi bab bergerak melalui pengertian aplikasi (optimasi kode, wawancara teknis) dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar aplikasi (optimasi kode, wawancara teknis); Bukti, data, dan contoh pendukung aplikasi (optimasi kode, wawancara teknis); Penerapan aplikasi (optimasi kode, wawancara teknis) pada kasus nyata. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan model teoretis untuk aplikasi (optimasi kode, wawancara teknis) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian aplikasi (optimasi kode, wawancara teknis) dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (optimasi kode, wawancara teknis) secara tepat dalam rangkaian model teoretis untuk aplikasi (optimasi kode, wawancara teknis). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai aplikasi (optimasi kode — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian aplikasi (optimasi kode dalam model teoretis untuk aplikasi (optimasi kode, wawancara teknis)</li>
    <li>Pokok wawancara teknis) pada subbab ini</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: kompleksitas waktu dan ruang dianalisis terpisah; kerangka kerja terkait: notasi Big-O adalah batas atas asimtotik pertumbuhan</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi (optimasi kode, wawancara teknis) dipahami mengikuti pakem kelompok Desain dan Analisis Algoritma — notasi Big-O adalah batas atas asimtotik pertumbuhan. Istilah penyusunnya — aplikasi (optimasi kode; wawancara teknis) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam model teoretis untuk aplikasi (optimasi kode, wawancara teknis). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi (optimasi kode, wawancara teknis) bertumpu pada pakem kelompok ini: pemrograman dinamis menyimpan hasil subproblem yang tak bebas. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi (optimasi kode, wawancara teknis) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi model teoretis untuk aplikasi (optimasi kode, wawancara teknis) diambil kasus yang memuat aplikasi (optimasi kode, lalu aplikasi (optimasi kode, wawancara teknis) dikerjakan mengikuti pakem kompleksitas waktu dan ruang dianalisis terpisah sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi (optimasi kode dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi (optimasi kode, wawancara teknis) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam model teoretis untuk aplikasi (optimasi kode, wawancara teknis). Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar aplikasi (optimasi kode, wawancara teknis)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, aplikasi (optimasi kode, wawancara teknis) meletakkan bekal bagi seluruh rangkaian model teoretis untuk aplikasi (optimasi kode, wawancara teknis). Ke depan, hasilnya diteruskan ke "Besaran penentu dan hubungan dasar aplikasi (optimasi kode, wawancara teknis)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Algoritma dan Struktur Data, subbab ini menempati simpul yang menghubungkan model teoretis untuk aplikasi (optimasi kode, wawancara teknis) dengan pakem membuktikan kebenaran greedy adalah bagian tersulit; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar aplikasi (optimasi kode, wawancara teknis)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (optimasi kode, wawancara teknis) secara tepat dalam rangkaian model teoretis untuk aplikasi (optimasi kode, wawancara teknis). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai aplikasi (optimasi kode — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam model teoretis untuk aplikasi (optimasi kode, wawancara teknis)</li>
    <li>Pokok hubungan dasar aplikasi (optimasi kode pada subbab ini</li>
    <li>Pokok wawancara teknis) pada subbab ini</li>
    <li>Kerangka: membuktikan kebenaran greedy adalah bagian tersulit; kerangka kerja terkait: kompleksitas waktu dan ruang dianalisis terpisah</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aplikasi (optimasi kode, wawancara teknis) sebagaimana dirumuskan pakem kelompok Desain dan Analisis Algoritma: greedy memilih optimum lokal di setiap tahap. Istilah penyusunnya — aplikasi (optimasi kode; wawancara teknis) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam model teoretis untuk aplikasi (optimasi kode, wawancara teknis). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aplikasi (optimasi kode, wawancara teknis) diringkas oleh pakem kelompok berikut: kompleksitas waktu dan ruang dianalisis terpisah. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aplikasi (optimasi kode, wawancara teknis) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aplikasi (optimasi kode dari awal sampai akhir: rumusan soal, penerapan pakem pemrograman dinamis menyimpan hasil subproblem yang tak bebas pada aplikasi (optimasi kode, wawancara teknis), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aplikasi (optimasi kode yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aplikasi (optimasi kode, wawancara teknis) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam model teoretis untuk aplikasi (optimasi kode, wawancara teknis). Ruang subbab sebelumnya ("Pengertian aplikasi (optimasi kode, wawancara teknis) dan kedudukannya dalam bab ini") dan subbab berikutnya ("Bukti, data, dan contoh pendukung aplikasi (optimasi kode, wawancara teknis)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian aplikasi (optimasi kode, wawancara teknis) dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, aplikasi (optimasi kode, wawancara teknis) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung aplikasi (optimasi kode, wawancara teknis)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Algoritma dan Struktur Data ditopang oleh pakem membuktikan kebenaran greedy adalah bagian tersulit; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aplikasi (optimasi kode, wawancara teknis) sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada aplikasi (optimasi kode, wawancara teknis) rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam model teoretis untuk aplikasi (optimasi kode, wawancara teknis). Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem kompleksitas waktu dan ruang dianalisis terpisah, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>C. Bukti, data, dan contoh pendukung aplikasi (optimasi kode, wawancara teknis)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (optimasi kode, wawancara teknis) secara tepat dalam rangkaian model teoretis untuk aplikasi (optimasi kode, wawancara teknis). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok aplikasi (optimasi kode tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam model teoretis untuk aplikasi (optimasi kode, wawancara teknis)</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung aplikasi (optimasi kode pada subbab ini</li>
    <li>Kerangka: greedy memilih optimum lokal di setiap tahap; kerangka kerja terkait: divide and conquer memecah lalu menggabungkan solusi</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aplikasi (optimasi kode, wawancara teknis) sebagaimana dirumuskan pakem kelompok Desain dan Analisis Algoritma: divide and conquer memecah lalu menggabungkan solusi. Pembaca dikenalkan pada kosakata pokoknya — aplikasi (optimasi kode; wawancara teknis) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di model teoretis untuk aplikasi (optimasi kode, wawancara teknis), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aplikasi (optimasi kode, wawancara teknis) diringkas oleh pakem kelompok berikut: membuktikan kebenaran greedy adalah bagian tersulit. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aplikasi (optimasi kode, wawancara teknis) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aplikasi (optimasi kode dari awal sampai akhir: rumusan soal, penerapan pakem notasi Big-O adalah batas atas asimtotik pertumbuhan pada aplikasi (optimasi kode, wawancara teknis), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aplikasi (optimasi kode yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aplikasi (optimasi kode, wawancara teknis) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam model teoretis untuk aplikasi (optimasi kode, wawancara teknis). Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar aplikasi (optimasi kode, wawancara teknis)") dan subbab berikutnya ("Penerapan aplikasi (optimasi kode, wawancara teknis) pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar aplikasi (optimasi kode, wawancara teknis)" sebagai bekal masuk; tanpa bekal itu, aplikasi (optimasi kode, wawancara teknis) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan aplikasi (optimasi kode, wawancara teknis) pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Algoritma dan Struktur Data ditopang oleh pakem kompleksitas waktu dan ruang dianalisis terpisah; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aplikasi (optimasi kode, wawancara teknis) sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>D. Penerapan aplikasi (optimasi kode, wawancara teknis) pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (optimasi kode, wawancara teknis) secara tepat dalam rangkaian model teoretis untuk aplikasi (optimasi kode, wawancara teknis). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok aplikasi (optimasi kode tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan aplikasi (optimasi kode dalam model teoretis untuk aplikasi (optimasi kode, wawancara teknis)</li>
    <li>Pokok wawancara teknis) pada kasus nyata pada subbab ini</li>
    <li>Kerangka: notasi Big-O adalah batas atas asimtotik pertumbuhan; kerangka kerja terkait: membuktikan kebenaran greedy adalah bagian tersulit</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aplikasi (optimasi kode, wawancara teknis) sebagaimana dirumuskan pakem kelompok Desain dan Analisis Algoritma: greedy memilih optimum lokal di setiap tahap. Unsur istilah yang menyusunnya (aplikasi (optimasi kode; wawancara teknis)) diurai lebih dulu, sebab kekeliruan pada model teoretis untuk aplikasi (optimasi kode, wawancara teknis) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aplikasi (optimasi kode, wawancara teknis) diringkas oleh pakem kelompok berikut: membuktikan kebenaran greedy adalah bagian tersulit. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aplikasi (optimasi kode, wawancara teknis) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aplikasi (optimasi kode dari awal sampai akhir: rumusan soal, penerapan pakem divide and conquer memecah lalu menggabungkan solusi pada aplikasi (optimasi kode, wawancara teknis), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aplikasi (optimasi kode yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aplikasi (optimasi kode, wawancara teknis) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam model teoretis untuk aplikasi (optimasi kode, wawancara teknis). Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung aplikasi (optimasi kode, wawancara teknis)") dan subbab berikutnya ("Salah tafsir yang lazim mengenai aplikasi (optimasi kode, wawancara teknis)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung aplikasi (optimasi kode, wawancara teknis)" sebagai bekal masuk; tanpa bekal itu, aplikasi (optimasi kode, wawancara teknis) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai aplikasi (optimasi kode, wawancara teknis)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Algoritma dan Struktur Data ditopang oleh pakem kompleksitas waktu dan ruang dianalisis terpisah; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aplikasi (optimasi kode, wawancara teknis) sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada aplikasi (optimasi kode, wawancara teknis) rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam model teoretis untuk aplikasi (optimasi kode, wawancara teknis). Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem membuktikan kebenaran greedy adalah bagian tersulit, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>E. Salah tafsir yang lazim mengenai aplikasi (optimasi kode, wawancara teknis)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (optimasi kode, wawancara teknis) secara tepat dalam rangkaian model teoretis untuk aplikasi (optimasi kode, wawancara teknis). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok aplikasi (optimasi kode tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai aplikasi (optimasi kode dalam model teoretis untuk aplikasi (optimasi kode, wawancara teknis)</li>
    <li>Pokok wawancara teknis) pada subbab ini</li>
    <li>Kerangka: kompleksitas waktu dan ruang dianalisis terpisah; kerangka kerja terkait: divide and conquer memecah lalu menggabungkan solusi</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aplikasi (optimasi kode, wawancara teknis) sebagaimana dirumuskan pakem kelompok Desain dan Analisis Algoritma: kompleksitas waktu dan ruang dianalisis terpisah. Istilah penyusunnya — aplikasi (optimasi kode; wawancara teknis) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam model teoretis untuk aplikasi (optimasi kode, wawancara teknis). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aplikasi (optimasi kode, wawancara teknis) diringkas oleh pakem kelompok berikut: notasi Big-O adalah batas atas asimtotik pertumbuhan. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aplikasi (optimasi kode, wawancara teknis) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aplikasi (optimasi kode dari awal sampai akhir: rumusan soal, penerapan pakem divide and conquer memecah lalu menggabungkan solusi pada aplikasi (optimasi kode, wawancara teknis), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aplikasi (optimasi kode yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aplikasi (optimasi kode, wawancara teknis) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini model teoretis untuk aplikasi (optimasi kode, wawancara teknis) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Penerapan aplikasi (optimasi kode, wawancara teknis) pada kasus nyata") dan subbab berikutnya ("Sintesis sementara mengenai aplikasi (optimasi kode, wawancara teknis)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan aplikasi (optimasi kode, wawancara teknis) pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, aplikasi (optimasi kode, wawancara teknis) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai aplikasi (optimasi kode, wawancara teknis)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Algoritma dan Struktur Data ditopang oleh pakem pemrograman dinamis menyimpan hasil subproblem yang tak bebas; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aplikasi (optimasi kode, wawancara teknis) sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada aplikasi (optimasi kode, wawancara teknis) rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam model teoretis untuk aplikasi (optimasi kode, wawancara teknis). Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem notasi Big-O adalah batas atas asimtotik pertumbuhan, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>F. Sintesis sementara mengenai aplikasi (optimasi kode, wawancara teknis)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (optimasi kode, wawancara teknis) secara tepat dalam rangkaian model teoretis untuk aplikasi (optimasi kode, wawancara teknis). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai aplikasi (optimasi kode — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai aplikasi (optimasi kode dalam model teoretis untuk aplikasi (optimasi kode, wawancara teknis)</li>
    <li>Pokok wawancara teknis) pada subbab ini</li>
    <li>Kerangka: membuktikan kebenaran greedy adalah bagian tersulit; kerangka kerja terkait: greedy memilih optimum lokal di setiap tahap</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi (optimasi kode, wawancara teknis) dipahami mengikuti pakem kelompok Desain dan Analisis Algoritma — kompleksitas waktu dan ruang dianalisis terpisah. Unsur istilah yang menyusunnya (aplikasi (optimasi kode; wawancara teknis)) diurai lebih dulu, sebab kekeliruan pada model teoretis untuk aplikasi (optimasi kode, wawancara teknis) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi (optimasi kode, wawancara teknis) bertumpu pada pakem kelompok ini: greedy memilih optimum lokal di setiap tahap. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi (optimasi kode, wawancara teknis) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi model teoretis untuk aplikasi (optimasi kode, wawancara teknis) diambil kasus yang memuat aplikasi (optimasi kode, lalu aplikasi (optimasi kode, wawancara teknis) dikerjakan mengikuti pakem membuktikan kebenaran greedy adalah bagian tersulit sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi (optimasi kode dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi (optimasi kode, wawancara teknis) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam model teoretis untuk aplikasi (optimasi kode, wawancara teknis). Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai aplikasi (optimasi kode, wawancara teknis)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai aplikasi (optimasi kode, wawancara teknis)" sebagai bekal masuk; tanpa bekal itu, aplikasi (optimasi kode, wawancara teknis) kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal model teoretis untuk aplikasi (optimasi kode, wawancara teknis) untuk dipakai pada bab berikutnya, "Salah tafsir yang lazim tentang waktu vs ruang". Dalam susunan cabang Algoritma dan Struktur Data, subbab ini menempati simpul yang menghubungkan model teoretis untuk aplikasi (optimasi kode, wawancara teknis) dengan pakem pemrograman dinamis menyimpan hasil subproblem yang tak bebas; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 12: Salah tafsir yang lazim tentang waktu vs ruang</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Kompleksitas: Big-O, Omega, dan Theta" (Bidang Ilmu Komputer, cabang Algoritma dan Struktur Data, kelompok Desain dan Analisis Algoritma). Isi bab bergerak melalui mekanisme waktu vs ruang langkah demi langkah; Bukti, data, dan contoh pendukung waktu vs ruang; Batas keabsahan dan kegagalan model waktu vs ruang; Sejarah singkat pemahaman tentang waktu vs ruang. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan salah tafsir yang lazim tentang waktu vs ruang sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Mekanisme waktu vs ruang langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan waktu vs ruang secara tepat dalam rangkaian salah tafsir yang lazim tentang waktu vs ruang. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai waktu vs ruang — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme waktu vs ruang langkah demi langkah dalam salah tafsir yang lazim tentang waktu vs ruang</li>
    <li>Kerangka: kompleksitas waktu dan ruang dianalisis terpisah; kerangka kerja terkait: greedy memilih optimum lokal di setiap tahap</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti waktu vs ruang sebagaimana dirumuskan pakem kelompok Desain dan Analisis Algoritma: kompleksitas waktu dan ruang dianalisis terpisah. Istilah penyusunnya — waktu vs ruang — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam salah tafsir yang lazim tentang waktu vs ruang. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur waktu vs ruang diringkas oleh pakem kelompok berikut: membuktikan kebenaran greedy adalah bagian tersulit. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi waktu vs ruang pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus waktu vs ruang dari awal sampai akhir: rumusan soal, penerapan pakem notasi Big-O adalah batas atas asimtotik pertumbuhan pada waktu vs ruang, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data waktu vs ruang yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang waktu vs ruang dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam salah tafsir yang lazim tentang waktu vs ruang. Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung waktu vs ruang") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, waktu vs ruang meletakkan bekal bagi seluruh rangkaian salah tafsir yang lazim tentang waktu vs ruang. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung waktu vs ruang", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Algoritma dan Struktur Data ditopang oleh pakem greedy memilih optimum lokal di setiap tahap; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil waktu vs ruang sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada waktu vs ruang rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam salah tafsir yang lazim tentang waktu vs ruang. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem membuktikan kebenaran greedy adalah bagian tersulit, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung waktu vs ruang</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan waktu vs ruang secara tepat dalam rangkaian salah tafsir yang lazim tentang waktu vs ruang. Pada akhir subbab, pembaca sanggup membedakan waktu vs ruang dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam salah tafsir yang lazim tentang waktu vs ruang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam salah tafsir yang lazim tentang waktu vs ruang</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung waktu vs ruang pada subbab ini</li>
    <li>Kerangka: greedy memilih optimum lokal di setiap tahap; dimensi hitung terkait: pemrograman dinamis menyimpan hasil subproblem yang tak bebas</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah waktu vs ruang, dibaca persis dalam pakem kelompok Desain dan Analisis Algoritma: kompleksitas waktu dan ruang dianalisis terpisah. Istilah penyusunnya — waktu vs ruang — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam salah tafsir yang lazim tentang waktu vs ruang. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: divide and conquer memecah lalu menggabungkan solusi. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks waktu vs ruang.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada waktu vs ruang, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang salah tafsir yang lazim tentang waktu vs ruang yang memuat waktu vs ruang: diketahui dan ditanyakan ditulis lebih dulu, pakem membuktikan kebenaran greedy adalah bagian tersulit diterapkan pada waktu vs ruang baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada waktu vs ruang diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada waktu vs ruang, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam salah tafsir yang lazim tentang waktu vs ruang. Ruang subbab sebelumnya ("Mekanisme waktu vs ruang langkah demi langkah") dan subbab berikutnya ("Batas keabsahan dan kegagalan model waktu vs ruang") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme waktu vs ruang langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, waktu vs ruang kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model waktu vs ruang", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Algoritma dan Struktur Data, pokok ini bertumpu pada pakem greedy memilih optimum lokal di setiap tahap dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>C. Batas keabsahan dan kegagalan model waktu vs ruang</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan waktu vs ruang secara tepat dalam rangkaian salah tafsir yang lazim tentang waktu vs ruang. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil waktu vs ruang dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam salah tafsir yang lazim tentang waktu vs ruang</li>
    <li>Pokok kegagalan model waktu vs ruang pada subbab ini</li>
    <li>Kerangka: membuktikan kebenaran greedy adalah bagian tersulit; dimensi hitung terkait: notasi Big-O adalah batas atas asimtotik pertumbuhan</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti waktu vs ruang sebagaimana dirumuskan pakem kelompok Desain dan Analisis Algoritma: kompleksitas waktu dan ruang dianalisis terpisah. Pembaca dikenalkan pada kosakata pokoknya — waktu vs ruang — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di salah tafsir yang lazim tentang waktu vs ruang, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur waktu vs ruang diringkas oleh pakem kelompok berikut: notasi Big-O adalah batas atas asimtotik pertumbuhan. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi waktu vs ruang pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus waktu vs ruang dari awal sampai akhir: rumusan soal, penerapan pakem divide and conquer memecah lalu menggabungkan solusi pada waktu vs ruang, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data waktu vs ruang yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang waktu vs ruang dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini salah tafsir yang lazim tentang waktu vs ruang dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung waktu vs ruang") dan subbab berikutnya ("Sejarah singkat pemahaman tentang waktu vs ruang") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung waktu vs ruang" sebagai bekal masuk; tanpa bekal itu, waktu vs ruang kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang waktu vs ruang", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Algoritma dan Struktur Data ditopang oleh pakem pemrograman dinamis menyimpan hasil subproblem yang tak bebas; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil waktu vs ruang sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>D. Sejarah singkat pemahaman tentang waktu vs ruang</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan waktu vs ruang secara tepat dalam rangkaian salah tafsir yang lazim tentang waktu vs ruang. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai waktu vs ruang — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang waktu vs ruang dalam salah tafsir yang lazim tentang waktu vs ruang</li>
    <li>Kerangka: divide and conquer memecah lalu menggabungkan solusi; dimensi hitung terkait: kompleksitas waktu dan ruang dianalisis terpisah</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah waktu vs ruang, dibaca persis dalam pakem kelompok Desain dan Analisis Algoritma: kompleksitas waktu dan ruang dianalisis terpisah. Istilah penyusunnya — waktu vs ruang — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam salah tafsir yang lazim tentang waktu vs ruang. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: pemrograman dinamis menyimpan hasil subproblem yang tak bebas. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks waktu vs ruang.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada waktu vs ruang, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang salah tafsir yang lazim tentang waktu vs ruang yang memuat waktu vs ruang: diketahui dan ditanyakan ditulis lebih dulu, pakem divide and conquer memecah lalu menggabungkan solusi diterapkan pada waktu vs ruang baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada waktu vs ruang diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada waktu vs ruang, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini salah tafsir yang lazim tentang waktu vs ruang dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model waktu vs ruang") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan waktu vs ruang") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model waktu vs ruang" sebagai bekal masuk; tanpa bekal itu, waktu vs ruang kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan waktu vs ruang", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Algoritma dan Struktur Data, pokok ini bertumpu pada pakem greedy memilih optimum lokal di setiap tahap dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>E. Teknik pengukuran yang terkait dengan waktu vs ruang</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan waktu vs ruang secara tepat dalam rangkaian salah tafsir yang lazim tentang waktu vs ruang. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai waktu vs ruang — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan waktu vs ruang dalam salah tafsir yang lazim tentang waktu vs ruang</li>
    <li>Kerangka: greedy memilih optimum lokal di setiap tahap; kerangka kerja terkait: pemrograman dinamis menyimpan hasil subproblem yang tak bebas</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah waktu vs ruang, dibaca persis dalam pakem kelompok Desain dan Analisis Algoritma: kompleksitas waktu dan ruang dianalisis terpisah. Unsur istilah yang menyusunnya (waktu vs ruang) diurai lebih dulu, sebab kekeliruan pada salah tafsir yang lazim tentang waktu vs ruang umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: pemrograman dinamis menyimpan hasil subproblem yang tak bebas. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks waktu vs ruang.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada waktu vs ruang, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang salah tafsir yang lazim tentang waktu vs ruang yang memuat waktu vs ruang: diketahui dan ditanyakan ditulis lebih dulu, pakem divide and conquer memecah lalu menggabungkan solusi diterapkan pada waktu vs ruang baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada waktu vs ruang diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada waktu vs ruang, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam salah tafsir yang lazim tentang waktu vs ruang. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang waktu vs ruang") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam waktu vs ruang") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang waktu vs ruang" sebagai bekal masuk; tanpa bekal itu, waktu vs ruang kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam waktu vs ruang", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Algoritma dan Struktur Data, pokok ini bertumpu pada pakem greedy memilih optimum lokal di setiap tahap dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada waktu vs ruang ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (pemrograman dinamis menyimpan hasil subproblem yang tak bebas); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>F. Perbandingan dengan pendekatan lain dalam waktu vs ruang</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan waktu vs ruang secara tepat dalam rangkaian salah tafsir yang lazim tentang waktu vs ruang. Pada akhir subbab, pembaca sanggup membedakan waktu vs ruang dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam salah tafsir yang lazim tentang waktu vs ruang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam waktu vs ruang dalam salah tafsir yang lazim tentang waktu vs ruang</li>
    <li>Kerangka: pemrograman dinamis menyimpan hasil subproblem yang tak bebas; kerangka kerja terkait: greedy memilih optimum lokal di setiap tahap</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah waktu vs ruang, dibaca persis dalam pakem kelompok Desain dan Analisis Algoritma: kompleksitas waktu dan ruang dianalisis terpisah. Istilah penyusunnya — waktu vs ruang — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam salah tafsir yang lazim tentang waktu vs ruang. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: notasi Big-O adalah batas atas asimtotik pertumbuhan. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks waktu vs ruang.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada waktu vs ruang, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang salah tafsir yang lazim tentang waktu vs ruang yang memuat waktu vs ruang: diketahui dan ditanyakan ditulis lebih dulu, pakem membuktikan kebenaran greedy adalah bagian tersulit diterapkan pada waktu vs ruang baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada waktu vs ruang diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada waktu vs ruang, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam salah tafsir yang lazim tentang waktu vs ruang. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan waktu vs ruang") dan subbab berikutnya ("Sintesis sementara mengenai waktu vs ruang") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan waktu vs ruang" sebagai bekal masuk; tanpa bekal itu, waktu vs ruang kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai waktu vs ruang", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Algoritma dan Struktur Data, pokok ini bertumpu pada pakem greedy memilih optimum lokal di setiap tahap dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>G. Sintesis sementara mengenai waktu vs ruang</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan waktu vs ruang secara tepat dalam rangkaian salah tafsir yang lazim tentang waktu vs ruang. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil waktu vs ruang dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai waktu vs ruang dalam salah tafsir yang lazim tentang waktu vs ruang</li>
    <li>Kerangka: membuktikan kebenaran greedy adalah bagian tersulit; dimensi hitung terkait: notasi Big-O adalah batas atas asimtotik pertumbuhan</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah waktu vs ruang, dibaca persis dalam pakem kelompok Desain dan Analisis Algoritma: kompleksitas waktu dan ruang dianalisis terpisah. Unsur istilah yang menyusunnya (waktu vs ruang) diurai lebih dulu, sebab kekeliruan pada salah tafsir yang lazim tentang waktu vs ruang umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: membuktikan kebenaran greedy adalah bagian tersulit. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks waktu vs ruang.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada waktu vs ruang, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang salah tafsir yang lazim tentang waktu vs ruang yang memuat waktu vs ruang: diketahui dan ditanyakan ditulis lebih dulu, pakem divide and conquer memecah lalu menggabungkan solusi diterapkan pada waktu vs ruang baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada waktu vs ruang diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada waktu vs ruang, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini salah tafsir yang lazim tentang waktu vs ruang dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam waktu vs ruang") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Perbandingan dengan pendekatan lain dalam waktu vs ruang" sebagai bekal masuk; tanpa bekal itu, waktu vs ruang kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal salah tafsir yang lazim tentang waktu vs ruang untuk dipakai pada bab berikutnya, "Bukti dan data mengenai aplikasi (optimasi kode, wawancara teknis)". Pada peta cabang Algoritma dan Struktur Data, pokok ini bertumpu pada pakem greedy memilih optimum lokal di setiap tahap dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 13: Bukti dan data mengenai aplikasi (optimasi kode, wawancara teknis)</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Kompleksitas: Big-O, Omega, dan Theta" (Bidang Ilmu Komputer, cabang Algoritma dan Struktur Data, kelompok Desain dan Analisis Algoritma). Isi bab bergerak melalui besaran penentu dan hubungan dasar aplikasi (optimasi kode, wawancara teknis); Bukti, data, dan contoh pendukung aplikasi (optimasi kode, wawancara teknis); Batas keabsahan dan kegagalan model aplikasi (optimasi kode, wawancara teknis); Pertanyaan terbuka terkait aplikasi (optimasi kode, wawancara teknis). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan bukti dan data mengenai aplikasi (optimasi kode, wawancara teknis) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar aplikasi (optimasi kode, wawancara teknis)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (optimasi kode, wawancara teknis) secara tepat dalam rangkaian bukti dan data mengenai aplikasi (optimasi kode, wawancara teknis). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil aplikasi (optimasi kode dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam bukti dan data mengenai aplikasi (optimasi kode, wawancara teknis)</li>
    <li>Pokok hubungan dasar aplikasi (optimasi kode pada subbab ini</li>
    <li>Pokok wawancara teknis) pada subbab ini</li>
    <li>Kerangka: pemrograman dinamis menyimpan hasil subproblem yang tak bebas; dimensi hitung terkait: greedy memilih optimum lokal di setiap tahap</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aplikasi (optimasi kode, wawancara teknis) sebagaimana dirumuskan pakem kelompok Desain dan Analisis Algoritma: greedy memilih optimum lokal di setiap tahap. Pembaca dikenalkan pada kosakata pokoknya — aplikasi (optimasi kode; wawancara teknis) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di bukti dan data mengenai aplikasi (optimasi kode, wawancara teknis), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aplikasi (optimasi kode, wawancara teknis) diringkas oleh pakem kelompok berikut: notasi Big-O adalah batas atas asimtotik pertumbuhan. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aplikasi (optimasi kode, wawancara teknis) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aplikasi (optimasi kode dari awal sampai akhir: rumusan soal, penerapan pakem membuktikan kebenaran greedy adalah bagian tersulit pada aplikasi (optimasi kode, wawancara teknis), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aplikasi (optimasi kode yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aplikasi (optimasi kode, wawancara teknis) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini bukti dan data mengenai aplikasi (optimasi kode, wawancara teknis) dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung aplikasi (optimasi kode, wawancara teknis)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, aplikasi (optimasi kode, wawancara teknis) meletakkan bekal bagi seluruh rangkaian bukti dan data mengenai aplikasi (optimasi kode, wawancara teknis). Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung aplikasi (optimasi kode, wawancara teknis)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Algoritma dan Struktur Data ditopang oleh pakem pemrograman dinamis menyimpan hasil subproblem yang tak bebas; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aplikasi (optimasi kode, wawancara teknis) sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada aplikasi (optimasi kode, wawancara teknis) rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam bukti dan data mengenai aplikasi (optimasi kode, wawancara teknis). Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem notasi Big-O adalah batas atas asimtotik pertumbuhan, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung aplikasi (optimasi kode, wawancara teknis)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (optimasi kode, wawancara teknis) secara tepat dalam rangkaian bukti dan data mengenai aplikasi (optimasi kode, wawancara teknis). Pada akhir subbab, pembaca sanggup membedakan aplikasi (optimasi kode dari wawancara teknis) dan memilih pendekatan yang tepat untuk masing-masing di dalam bukti dan data mengenai aplikasi (optimasi kode, wawancara teknis).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam bukti dan data mengenai aplikasi (optimasi kode, wawancara teknis)</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung aplikasi (optimasi kode pada subbab ini</li>
    <li>Kerangka: membuktikan kebenaran greedy adalah bagian tersulit; kerangka kerja terkait: notasi Big-O adalah batas atas asimtotik pertumbuhan</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aplikasi (optimasi kode, wawancara teknis) sebagaimana dirumuskan pakem kelompok Desain dan Analisis Algoritma: greedy memilih optimum lokal di setiap tahap. Unsur istilah yang menyusunnya (aplikasi (optimasi kode; wawancara teknis)) diurai lebih dulu, sebab kekeliruan pada bukti dan data mengenai aplikasi (optimasi kode, wawancara teknis) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aplikasi (optimasi kode, wawancara teknis) diringkas oleh pakem kelompok berikut: kompleksitas waktu dan ruang dianalisis terpisah. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aplikasi (optimasi kode, wawancara teknis) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aplikasi (optimasi kode dari awal sampai akhir: rumusan soal, penerapan pakem pemrograman dinamis menyimpan hasil subproblem yang tak bebas pada aplikasi (optimasi kode, wawancara teknis), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aplikasi (optimasi kode yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aplikasi (optimasi kode, wawancara teknis) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam bukti dan data mengenai aplikasi (optimasi kode, wawancara teknis). Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar aplikasi (optimasi kode, wawancara teknis)") dan subbab berikutnya ("Batas keabsahan dan kegagalan model aplikasi (optimasi kode, wawancara teknis)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar aplikasi (optimasi kode, wawancara teknis)" sebagai bekal masuk; tanpa bekal itu, aplikasi (optimasi kode, wawancara teknis) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model aplikasi (optimasi kode, wawancara teknis)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Algoritma dan Struktur Data ditopang oleh pakem divide and conquer memecah lalu menggabungkan solusi; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aplikasi (optimasi kode, wawancara teknis) sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>C. Batas keabsahan dan kegagalan model aplikasi (optimasi kode, wawancara teknis)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (optimasi kode, wawancara teknis) secara tepat dalam rangkaian bukti dan data mengenai aplikasi (optimasi kode, wawancara teknis). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok aplikasi (optimasi kode tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam bukti dan data mengenai aplikasi (optimasi kode, wawancara teknis)</li>
    <li>Pokok kegagalan model aplikasi (optimasi kode pada subbab ini</li>
    <li>Pokok wawancara teknis) pada subbab ini</li>
    <li>Kerangka: greedy memilih optimum lokal di setiap tahap; kerangka kerja terkait: kompleksitas waktu dan ruang dianalisis terpisah</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi (optimasi kode, wawancara teknis), dibaca persis dalam pakem kelompok Desain dan Analisis Algoritma: pemrograman dinamis menyimpan hasil subproblem yang tak bebas. Unsur istilah yang menyusunnya (aplikasi (optimasi kode; wawancara teknis)) diurai lebih dulu, sebab kekeliruan pada bukti dan data mengenai aplikasi (optimasi kode, wawancara teknis) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: kompleksitas waktu dan ruang dianalisis terpisah. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi (optimasi kode, wawancara teknis).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi (optimasi kode, wawancara teknis), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang bukti dan data mengenai aplikasi (optimasi kode, wawancara teknis) yang memuat aplikasi (optimasi kode: diketahui dan ditanyakan ditulis lebih dulu, pakem membuktikan kebenaran greedy adalah bagian tersulit diterapkan pada aplikasi (optimasi kode, wawancara teknis) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi (optimasi kode diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi (optimasi kode, wawancara teknis), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam bukti dan data mengenai aplikasi (optimasi kode, wawancara teknis). Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung aplikasi (optimasi kode, wawancara teknis)") dan subbab berikutnya ("Pertanyaan terbuka terkait aplikasi (optimasi kode, wawancara teknis)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung aplikasi (optimasi kode, wawancara teknis)" sebagai bekal masuk; tanpa bekal itu, aplikasi (optimasi kode, wawancara teknis) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait aplikasi (optimasi kode, wawancara teknis)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Algoritma dan Struktur Data, pokok ini bertumpu pada pakem divide and conquer memecah lalu menggabungkan solusi dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>D. Pertanyaan terbuka terkait aplikasi (optimasi kode, wawancara teknis)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (optimasi kode, wawancara teknis) secara tepat dalam rangkaian bukti dan data mengenai aplikasi (optimasi kode, wawancara teknis). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil aplikasi (optimasi kode dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait aplikasi (optimasi kode dalam bukti dan data mengenai aplikasi (optimasi kode, wawancara teknis)</li>
    <li>Pokok wawancara teknis) pada subbab ini</li>
    <li>Kerangka: membuktikan kebenaran greedy adalah bagian tersulit; kerangka kerja terkait: divide and conquer memecah lalu menggabungkan solusi</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi (optimasi kode, wawancara teknis) dipahami mengikuti pakem kelompok Desain dan Analisis Algoritma — divide and conquer memecah lalu menggabungkan solusi. Pembaca dikenalkan pada kosakata pokoknya — aplikasi (optimasi kode; wawancara teknis) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di bukti dan data mengenai aplikasi (optimasi kode, wawancara teknis), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi (optimasi kode, wawancara teknis) bertumpu pada pakem kelompok ini: kompleksitas waktu dan ruang dianalisis terpisah. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi (optimasi kode, wawancara teknis) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi bukti dan data mengenai aplikasi (optimasi kode, wawancara teknis) diambil kasus yang memuat aplikasi (optimasi kode, lalu aplikasi (optimasi kode, wawancara teknis) dikerjakan mengikuti pakem membuktikan kebenaran greedy adalah bagian tersulit sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi (optimasi kode dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi (optimasi kode, wawancara teknis) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini bukti dan data mengenai aplikasi (optimasi kode, wawancara teknis) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model aplikasi (optimasi kode, wawancara teknis)") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan aplikasi (optimasi kode, wawancara teknis)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model aplikasi (optimasi kode, wawancara teknis)" sebagai bekal masuk; tanpa bekal itu, aplikasi (optimasi kode, wawancara teknis) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan aplikasi (optimasi kode, wawancara teknis)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Algoritma dan Struktur Data, subbab ini menempati simpul yang menghubungkan bukti dan data mengenai aplikasi (optimasi kode, wawancara teknis) dengan pakem greedy memilih optimum lokal di setiap tahap; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>E. Teknik pengukuran yang terkait dengan aplikasi (optimasi kode, wawancara teknis)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (optimasi kode, wawancara teknis) secara tepat dalam rangkaian bukti dan data mengenai aplikasi (optimasi kode, wawancara teknis). Pada akhir subbab, pembaca sanggup membedakan aplikasi (optimasi kode dari wawancara teknis) dan memilih pendekatan yang tepat untuk masing-masing di dalam bukti dan data mengenai aplikasi (optimasi kode, wawancara teknis).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan aplikasi (optimasi kode dalam bukti dan data mengenai aplikasi (optimasi kode, wawancara teknis)</li>
    <li>Pokok wawancara teknis) pada subbab ini</li>
    <li>Kerangka: divide and conquer memecah lalu menggabungkan solusi; kerangka kerja terkait: kompleksitas waktu dan ruang dianalisis terpisah</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi (optimasi kode, wawancara teknis) dipahami mengikuti pakem kelompok Desain dan Analisis Algoritma — greedy memilih optimum lokal di setiap tahap. Unsur istilah yang menyusunnya (aplikasi (optimasi kode; wawancara teknis)) diurai lebih dulu, sebab kekeliruan pada bukti dan data mengenai aplikasi (optimasi kode, wawancara teknis) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi (optimasi kode, wawancara teknis) bertumpu pada pakem kelompok ini: divide and conquer memecah lalu menggabungkan solusi. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi (optimasi kode, wawancara teknis) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi bukti dan data mengenai aplikasi (optimasi kode, wawancara teknis) diambil kasus yang memuat aplikasi (optimasi kode, lalu aplikasi (optimasi kode, wawancara teknis) dikerjakan mengikuti pakem membuktikan kebenaran greedy adalah bagian tersulit sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi (optimasi kode dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi (optimasi kode, wawancara teknis) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam bukti dan data mengenai aplikasi (optimasi kode, wawancara teknis). Ruang subbab sebelumnya ("Pertanyaan terbuka terkait aplikasi (optimasi kode, wawancara teknis)") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam aplikasi (optimasi kode, wawancara teknis)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait aplikasi (optimasi kode, wawancara teknis)" sebagai bekal masuk; tanpa bekal itu, aplikasi (optimasi kode, wawancara teknis) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam aplikasi (optimasi kode, wawancara teknis)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Algoritma dan Struktur Data, subbab ini menempati simpul yang menghubungkan bukti dan data mengenai aplikasi (optimasi kode, wawancara teknis) dengan pakem notasi Big-O adalah batas atas asimtotik pertumbuhan; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada aplikasi (optimasi kode, wawancara teknis), kekeliruan khas pembaca adalah tertukar antara aplikasi (optimasi kode dan wawancara teknis), serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>F. Perbandingan dengan pendekatan lain dalam aplikasi (optimasi kode, wawancara teknis)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (optimasi kode, wawancara teknis) secara tepat dalam rangkaian bukti dan data mengenai aplikasi (optimasi kode, wawancara teknis). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai aplikasi (optimasi kode — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam aplikasi (optimasi kode dalam bukti dan data mengenai aplikasi (optimasi kode, wawancara teknis)</li>
    <li>Pokok wawancara teknis) pada subbab ini</li>
    <li>Kerangka: divide and conquer memecah lalu menggabungkan solusi; dimensi hitung terkait: greedy memilih optimum lokal di setiap tahap</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aplikasi (optimasi kode, wawancara teknis) sebagaimana dirumuskan pakem kelompok Desain dan Analisis Algoritma: kompleksitas waktu dan ruang dianalisis terpisah. Istilah penyusunnya — aplikasi (optimasi kode; wawancara teknis) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam bukti dan data mengenai aplikasi (optimasi kode, wawancara teknis). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aplikasi (optimasi kode, wawancara teknis) diringkas oleh pakem kelompok berikut: pemrograman dinamis menyimpan hasil subproblem yang tak bebas. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aplikasi (optimasi kode, wawancara teknis) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aplikasi (optimasi kode dari awal sampai akhir: rumusan soal, penerapan pakem membuktikan kebenaran greedy adalah bagian tersulit pada aplikasi (optimasi kode, wawancara teknis), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aplikasi (optimasi kode yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aplikasi (optimasi kode, wawancara teknis) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam bukti dan data mengenai aplikasi (optimasi kode, wawancara teknis). Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan aplikasi (optimasi kode, wawancara teknis)") dan subbab berikutnya ("Sintesis sementara mengenai aplikasi (optimasi kode, wawancara teknis)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan aplikasi (optimasi kode, wawancara teknis)" sebagai bekal masuk; tanpa bekal itu, aplikasi (optimasi kode, wawancara teknis) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai aplikasi (optimasi kode, wawancara teknis)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Algoritma dan Struktur Data ditopang oleh pakem divide and conquer memecah lalu menggabungkan solusi; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aplikasi (optimasi kode, wawancara teknis) sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>G. Sintesis sementara mengenai aplikasi (optimasi kode, wawancara teknis)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (optimasi kode, wawancara teknis) secara tepat dalam rangkaian bukti dan data mengenai aplikasi (optimasi kode, wawancara teknis). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil aplikasi (optimasi kode dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai aplikasi (optimasi kode dalam bukti dan data mengenai aplikasi (optimasi kode, wawancara teknis)</li>
    <li>Pokok wawancara teknis) pada subbab ini</li>
    <li>Kerangka: kompleksitas waktu dan ruang dianalisis terpisah; kerangka kerja terkait: pemrograman dinamis menyimpan hasil subproblem yang tak bebas</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi (optimasi kode, wawancara teknis), dibaca persis dalam pakem kelompok Desain dan Analisis Algoritma: pemrograman dinamis menyimpan hasil subproblem yang tak bebas. Unsur istilah yang menyusunnya (aplikasi (optimasi kode; wawancara teknis)) diurai lebih dulu, sebab kekeliruan pada bukti dan data mengenai aplikasi (optimasi kode, wawancara teknis) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: greedy memilih optimum lokal di setiap tahap. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi (optimasi kode, wawancara teknis).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi (optimasi kode, wawancara teknis), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang bukti dan data mengenai aplikasi (optimasi kode, wawancara teknis) yang memuat aplikasi (optimasi kode: diketahui dan ditanyakan ditulis lebih dulu, pakem divide and conquer memecah lalu menggabungkan solusi diterapkan pada aplikasi (optimasi kode, wawancara teknis) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi (optimasi kode diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi (optimasi kode, wawancara teknis), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini bukti dan data mengenai aplikasi (optimasi kode, wawancara teknis) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam aplikasi (optimasi kode, wawancara teknis)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Perbandingan dengan pendekatan lain dalam aplikasi (optimasi kode, wawancara teknis)" sebagai bekal masuk; tanpa bekal itu, aplikasi (optimasi kode, wawancara teknis) kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal bukti dan data mengenai aplikasi (optimasi kode, wawancara teknis) untuk dipakai pada bab berikutnya, "Teknik analisis terkait kompleksitas (Big-O, Omega, Theta". Pada peta cabang Algoritma dan Struktur Data, pokok ini bertumpu pada pakem notasi Big-O adalah batas atas asimtotik pertumbuhan dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 14: Teknik analisis terkait kompleksitas (Big-O, Omega, Theta</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Kompleksitas: Big-O, Omega, dan Theta" (Bidang Ilmu Komputer, cabang Algoritma dan Struktur Data, kelompok Desain dan Analisis Algoritma). Isi bab bergerak melalui besaran penentu dan hubungan dasar kompleksitas (Big-O, Omega, Theta; Bukti, data, dan contoh pendukung kompleksitas (Big-O, Omega, Theta; Penerapan kompleksitas (Big-O, Omega, Theta pada kasus nyata; Batas keabsahan dan kegagalan model kompleksitas (Big-O, Omega, Theta. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan teknik analisis terkait kompleksitas (Big-O, Omega, Theta sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar kompleksitas (Big-O, Omega, Theta</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan kompleksitas (Big-O, Omega, Theta secara tepat dalam rangkaian teknik analisis terkait kompleksitas (Big-O, Omega, Theta. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok kompleksitas (Big-O tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam teknik analisis terkait kompleksitas (Big-O, Omega, Theta</li>
    <li>Pokok hubungan dasar kompleksitas (Big-O pada subbab ini</li>
    <li>Pokok omega pada subbab ini</li>
    <li>Kerangka: membuktikan kebenaran greedy adalah bagian tersulit; dimensi hitung terkait: greedy memilih optimum lokal di setiap tahap</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti kompleksitas (Big-O, Omega, Theta sebagaimana dirumuskan pakem kelompok Desain dan Analisis Algoritma: kompleksitas waktu dan ruang dianalisis terpisah. Pembaca dikenalkan pada kosakata pokoknya — kompleksitas (Big-O; omega; theta — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di teknik analisis terkait kompleksitas (Big-O, Omega, Theta, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur kompleksitas (Big-O, Omega, Theta diringkas oleh pakem kelompok berikut: notasi Big-O adalah batas atas asimtotik pertumbuhan. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi kompleksitas (Big-O, Omega, Theta pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus kompleksitas (Big-O dari awal sampai akhir: rumusan soal, penerapan pakem greedy memilih optimum lokal di setiap tahap pada kompleksitas (Big-O, Omega, Theta, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data kompleksitas (Big-O yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang kompleksitas (Big-O, Omega, Theta dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam teknik analisis terkait kompleksitas (Big-O, Omega, Theta. Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung kompleksitas (Big-O, Omega, Theta") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, kompleksitas (Big-O, Omega, Theta meletakkan bekal bagi seluruh rangkaian teknik analisis terkait kompleksitas (Big-O, Omega, Theta. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung kompleksitas (Big-O, Omega, Theta", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Algoritma dan Struktur Data ditopang oleh pakem pemrograman dinamis menyimpan hasil subproblem yang tak bebas; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil kompleksitas (Big-O, Omega, Theta sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada kompleksitas (Big-O, Omega, Theta rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam teknik analisis terkait kompleksitas (Big-O, Omega, Theta. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem notasi Big-O adalah batas atas asimtotik pertumbuhan, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung kompleksitas (Big-O, Omega, Theta</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan kompleksitas (Big-O, Omega, Theta secara tepat dalam rangkaian teknik analisis terkait kompleksitas (Big-O, Omega, Theta. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai kompleksitas (Big-O — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam teknik analisis terkait kompleksitas (Big-O, Omega, Theta</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung kompleksitas (Big-O pada subbab ini</li>
    <li>Kerangka: divide and conquer memecah lalu menggabungkan solusi; dimensi hitung terkait: notasi Big-O adalah batas atas asimtotik pertumbuhan</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah kompleksitas (Big-O, Omega, Theta, dibaca persis dalam pakem kelompok Desain dan Analisis Algoritma: notasi Big-O adalah batas atas asimtotik pertumbuhan. Pembaca dikenalkan pada kosakata pokoknya — kompleksitas (Big-O; omega; theta — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di teknik analisis terkait kompleksitas (Big-O, Omega, Theta, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: kompleksitas waktu dan ruang dianalisis terpisah. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks kompleksitas (Big-O, Omega, Theta.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada kompleksitas (Big-O, Omega, Theta, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang teknik analisis terkait kompleksitas (Big-O, Omega, Theta yang memuat kompleksitas (Big-O: diketahui dan ditanyakan ditulis lebih dulu, pakem greedy memilih optimum lokal di setiap tahap diterapkan pada kompleksitas (Big-O, Omega, Theta baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada kompleksitas (Big-O diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada kompleksitas (Big-O, Omega, Theta, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam teknik analisis terkait kompleksitas (Big-O, Omega, Theta. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar kompleksitas (Big-O, Omega, Theta") dan subbab berikutnya ("Penerapan kompleksitas (Big-O, Omega, Theta pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar kompleksitas (Big-O, Omega, Theta" sebagai bekal masuk; tanpa bekal itu, kompleksitas (Big-O, Omega, Theta kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan kompleksitas (Big-O, Omega, Theta pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Algoritma dan Struktur Data, pokok ini bertumpu pada pakem pemrograman dinamis menyimpan hasil subproblem yang tak bebas dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>C. Penerapan kompleksitas (Big-O, Omega, Theta pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan kompleksitas (Big-O, Omega, Theta secara tepat dalam rangkaian teknik analisis terkait kompleksitas (Big-O, Omega, Theta. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok kompleksitas (Big-O tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan kompleksitas (Big-O dalam teknik analisis terkait kompleksitas (Big-O, Omega, Theta</li>
    <li>Pokok omega pada subbab ini</li>
    <li>Pokok theta pada kasus nyata pada subbab ini</li>
    <li>Kerangka: membuktikan kebenaran greedy adalah bagian tersulit; dimensi hitung terkait: kompleksitas waktu dan ruang dianalisis terpisah</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti kompleksitas (Big-O, Omega, Theta sebagaimana dirumuskan pakem kelompok Desain dan Analisis Algoritma: kompleksitas waktu dan ruang dianalisis terpisah. Istilah penyusunnya — kompleksitas (Big-O; omega; theta — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam teknik analisis terkait kompleksitas (Big-O, Omega, Theta. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur kompleksitas (Big-O, Omega, Theta diringkas oleh pakem kelompok berikut: notasi Big-O adalah batas atas asimtotik pertumbuhan. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi kompleksitas (Big-O, Omega, Theta pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus kompleksitas (Big-O dari awal sampai akhir: rumusan soal, penerapan pakem divide and conquer memecah lalu menggabungkan solusi pada kompleksitas (Big-O, Omega, Theta, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data kompleksitas (Big-O yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang kompleksitas (Big-O, Omega, Theta dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini teknik analisis terkait kompleksitas (Big-O, Omega, Theta dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung kompleksitas (Big-O, Omega, Theta") dan subbab berikutnya ("Batas keabsahan dan kegagalan model kompleksitas (Big-O, Omega, Theta") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung kompleksitas (Big-O, Omega, Theta" sebagai bekal masuk; tanpa bekal itu, kompleksitas (Big-O, Omega, Theta kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model kompleksitas (Big-O, Omega, Theta", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Algoritma dan Struktur Data ditopang oleh pakem pemrograman dinamis menyimpan hasil subproblem yang tak bebas; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil kompleksitas (Big-O, Omega, Theta sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada kompleksitas (Big-O, Omega, Theta rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam teknik analisis terkait kompleksitas (Big-O, Omega, Theta. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem notasi Big-O adalah batas atas asimtotik pertumbuhan, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>D. Batas keabsahan dan kegagalan model kompleksitas (Big-O, Omega, Theta</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan kompleksitas (Big-O, Omega, Theta secara tepat dalam rangkaian teknik analisis terkait kompleksitas (Big-O, Omega, Theta. Pada akhir subbab, pembaca sanggup membedakan kompleksitas (Big-O dari omega dan memilih pendekatan yang tepat untuk masing-masing di dalam teknik analisis terkait kompleksitas (Big-O, Omega, Theta.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam teknik analisis terkait kompleksitas (Big-O, Omega, Theta</li>
    <li>Pokok kegagalan model kompleksitas (Big-O pada subbab ini</li>
    <li>Pokok omega pada subbab ini</li>
    <li>Kerangka: notasi Big-O adalah batas atas asimtotik pertumbuhan; kerangka kerja terkait: pemrograman dinamis menyimpan hasil subproblem yang tak bebas</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti kompleksitas (Big-O, Omega, Theta sebagaimana dirumuskan pakem kelompok Desain dan Analisis Algoritma: kompleksitas waktu dan ruang dianalisis terpisah. Istilah penyusunnya — kompleksitas (Big-O; omega; theta — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam teknik analisis terkait kompleksitas (Big-O, Omega, Theta. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur kompleksitas (Big-O, Omega, Theta diringkas oleh pakem kelompok berikut: notasi Big-O adalah batas atas asimtotik pertumbuhan. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi kompleksitas (Big-O, Omega, Theta pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus kompleksitas (Big-O dari awal sampai akhir: rumusan soal, penerapan pakem pemrograman dinamis menyimpan hasil subproblem yang tak bebas pada kompleksitas (Big-O, Omega, Theta, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data kompleksitas (Big-O yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang kompleksitas (Big-O, Omega, Theta dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam teknik analisis terkait kompleksitas (Big-O, Omega, Theta. Ruang subbab sebelumnya ("Penerapan kompleksitas (Big-O, Omega, Theta pada kasus nyata") dan subbab berikutnya ("Salah tafsir yang lazim mengenai kompleksitas (Big-O, Omega, Theta") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan kompleksitas (Big-O, Omega, Theta pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, kompleksitas (Big-O, Omega, Theta kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai kompleksitas (Big-O, Omega, Theta", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Algoritma dan Struktur Data ditopang oleh pakem divide and conquer memecah lalu menggabungkan solusi; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil kompleksitas (Big-O, Omega, Theta sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>E. Salah tafsir yang lazim mengenai kompleksitas (Big-O, Omega, Theta</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan kompleksitas (Big-O, Omega, Theta secara tepat dalam rangkaian teknik analisis terkait kompleksitas (Big-O, Omega, Theta. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai kompleksitas (Big-O — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai kompleksitas (Big-O dalam teknik analisis terkait kompleksitas (Big-O, Omega, Theta</li>
    <li>Pokok omega pada subbab ini</li>
    <li>Pokok theta pada subbab ini</li>
    <li>Kerangka: pemrograman dinamis menyimpan hasil subproblem yang tak bebas; dimensi hitung terkait: membuktikan kebenaran greedy adalah bagian tersulit</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti kompleksitas (Big-O, Omega, Theta sebagaimana dirumuskan pakem kelompok Desain dan Analisis Algoritma: notasi Big-O adalah batas atas asimtotik pertumbuhan. Pembaca dikenalkan pada kosakata pokoknya — kompleksitas (Big-O; omega; theta — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di teknik analisis terkait kompleksitas (Big-O, Omega, Theta, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur kompleksitas (Big-O, Omega, Theta diringkas oleh pakem kelompok berikut: kompleksitas waktu dan ruang dianalisis terpisah. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi kompleksitas (Big-O, Omega, Theta pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus kompleksitas (Big-O dari awal sampai akhir: rumusan soal, penerapan pakem membuktikan kebenaran greedy adalah bagian tersulit pada kompleksitas (Big-O, Omega, Theta, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data kompleksitas (Big-O yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang kompleksitas (Big-O, Omega, Theta dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam teknik analisis terkait kompleksitas (Big-O, Omega, Theta. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model kompleksitas (Big-O, Omega, Theta") dan subbab berikutnya ("Pertanyaan terbuka terkait kompleksitas (Big-O, Omega, Theta") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model kompleksitas (Big-O, Omega, Theta" sebagai bekal masuk; tanpa bekal itu, kompleksitas (Big-O, Omega, Theta kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait kompleksitas (Big-O, Omega, Theta", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Algoritma dan Struktur Data ditopang oleh pakem pemrograman dinamis menyimpan hasil subproblem yang tak bebas; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil kompleksitas (Big-O, Omega, Theta sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada kompleksitas (Big-O, Omega, Theta rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam teknik analisis terkait kompleksitas (Big-O, Omega, Theta. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem kompleksitas waktu dan ruang dianalisis terpisah, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>F. Pertanyaan terbuka terkait kompleksitas (Big-O, Omega, Theta</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan kompleksitas (Big-O, Omega, Theta secara tepat dalam rangkaian teknik analisis terkait kompleksitas (Big-O, Omega, Theta. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil kompleksitas (Big-O dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait kompleksitas (Big-O dalam teknik analisis terkait kompleksitas (Big-O, Omega, Theta</li>
    <li>Pokok omega pada subbab ini</li>
    <li>Pokok theta pada subbab ini</li>
    <li>Kerangka: pemrograman dinamis menyimpan hasil subproblem yang tak bebas; kerangka kerja terkait: divide and conquer memecah lalu menggabungkan solusi</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti kompleksitas (Big-O, Omega, Theta sebagaimana dirumuskan pakem kelompok Desain dan Analisis Algoritma: kompleksitas waktu dan ruang dianalisis terpisah. Pembaca dikenalkan pada kosakata pokoknya — kompleksitas (Big-O; omega; theta — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di teknik analisis terkait kompleksitas (Big-O, Omega, Theta, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur kompleksitas (Big-O, Omega, Theta diringkas oleh pakem kelompok berikut: notasi Big-O adalah batas atas asimtotik pertumbuhan. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi kompleksitas (Big-O, Omega, Theta pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus kompleksitas (Big-O dari awal sampai akhir: rumusan soal, penerapan pakem pemrograman dinamis menyimpan hasil subproblem yang tak bebas pada kompleksitas (Big-O, Omega, Theta, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data kompleksitas (Big-O yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang kompleksitas (Big-O, Omega, Theta dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini teknik analisis terkait kompleksitas (Big-O, Omega, Theta dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai kompleksitas (Big-O, Omega, Theta") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan kompleksitas (Big-O, Omega, Theta") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai kompleksitas (Big-O, Omega, Theta" sebagai bekal masuk; tanpa bekal itu, kompleksitas (Big-O, Omega, Theta kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan kompleksitas (Big-O, Omega, Theta", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Algoritma dan Struktur Data ditopang oleh pakem membuktikan kebenaran greedy adalah bagian tersulit; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil kompleksitas (Big-O, Omega, Theta sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>G. Teknik pengukuran yang terkait dengan kompleksitas (Big-O, Omega, Theta</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan kompleksitas (Big-O, Omega, Theta secara tepat dalam rangkaian teknik analisis terkait kompleksitas (Big-O, Omega, Theta. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil kompleksitas (Big-O dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan kompleksitas (Big-O dalam teknik analisis terkait kompleksitas (Big-O, Omega, Theta</li>
    <li>Pokok omega pada subbab ini</li>
    <li>Pokok theta pada subbab ini</li>
    <li>Kerangka: pemrograman dinamis menyimpan hasil subproblem yang tak bebas; dimensi hitung terkait: membuktikan kebenaran greedy adalah bagian tersulit</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: kompleksitas (Big-O, Omega, Theta dipahami mengikuti pakem kelompok Desain dan Analisis Algoritma — kompleksitas waktu dan ruang dianalisis terpisah. Istilah penyusunnya — kompleksitas (Big-O; omega; theta — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam teknik analisis terkait kompleksitas (Big-O, Omega, Theta. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada kompleksitas (Big-O, Omega, Theta bertumpu pada pakem kelompok ini: notasi Big-O adalah batas atas asimtotik pertumbuhan. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal kompleksitas (Big-O, Omega, Theta dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi teknik analisis terkait kompleksitas (Big-O, Omega, Theta diambil kasus yang memuat kompleksitas (Big-O, lalu kompleksitas (Big-O, Omega, Theta dikerjakan mengikuti pakem greedy memilih optimum lokal di setiap tahap sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data kompleksitas (Big-O dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga kompleksitas (Big-O, Omega, Theta harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam teknik analisis terkait kompleksitas (Big-O, Omega, Theta. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait kompleksitas (Big-O, Omega, Theta") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait kompleksitas (Big-O, Omega, Theta" sebagai bekal masuk; tanpa bekal itu, kompleksitas (Big-O, Omega, Theta kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal teknik analisis terkait kompleksitas (Big-O, Omega, Theta untuk dipakai pada bab berikutnya, "Model teoretis untuk worst/average/best case". Dalam susunan cabang Algoritma dan Struktur Data, subbab ini menempati simpul yang menghubungkan teknik analisis terkait kompleksitas (Big-O, Omega, Theta dengan pakem membuktikan kebenaran greedy adalah bagian tersulit; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada kompleksitas (Big-O, Omega, Theta, kekeliruan khas pembaca adalah tertukar antara kompleksitas (Big-O dan omega, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 15: Model teoretis untuk worst/average/best case</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Kompleksitas: Big-O, Omega, dan Theta" (Bidang Ilmu Komputer, cabang Algoritma dan Struktur Data, kelompok Desain dan Analisis Algoritma). Isi bab bergerak melalui pengertian worst/average/best case dan kedudukannya dalam bab ini; Bukti, data, dan contoh pendukung worst/average/best case; Penerapan worst/average/best case pada kasus nyata; Salah tafsir yang lazim mengenai worst/average/best case. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan model teoretis untuk worst/average/best case sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian worst/average/best case dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan worst/average/best case secara tepat dalam rangkaian model teoretis untuk worst/average/best case. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai worst/average/best case — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian worst/average/best case dalam model teoretis untuk worst/average/best case</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: pemrograman dinamis menyimpan hasil subproblem yang tak bebas; dimensi hitung terkait: divide and conquer memecah lalu menggabungkan solusi</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: worst/average/best case dipahami mengikuti pakem kelompok Desain dan Analisis Algoritma — notasi Big-O adalah batas atas asimtotik pertumbuhan. Istilah penyusunnya — worst/average/best case — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam model teoretis untuk worst/average/best case. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada worst/average/best case bertumpu pada pakem kelompok ini: pemrograman dinamis menyimpan hasil subproblem yang tak bebas. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal worst/average/best case dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi model teoretis untuk worst/average/best case diambil kasus yang memuat worst/average/best case, lalu worst/average/best case dikerjakan mengikuti pakem membuktikan kebenaran greedy adalah bagian tersulit sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data worst/average/best case dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga worst/average/best case harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini model teoretis untuk worst/average/best case dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung worst/average/best case") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, worst/average/best case meletakkan bekal bagi seluruh rangkaian model teoretis untuk worst/average/best case. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung worst/average/best case", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Algoritma dan Struktur Data, subbab ini menempati simpul yang menghubungkan model teoretis untuk worst/average/best case dengan pakem divide and conquer memecah lalu menggabungkan solusi; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung worst/average/best case</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan worst/average/best case secara tepat dalam rangkaian model teoretis untuk worst/average/best case. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil worst/average/best case dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam model teoretis untuk worst/average/best case</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung worst/average/best case pada subbab ini</li>
    <li>Kerangka: notasi Big-O adalah batas atas asimtotik pertumbuhan; kerangka kerja terkait: greedy memilih optimum lokal di setiap tahap</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti worst/average/best case sebagaimana dirumuskan pakem kelompok Desain dan Analisis Algoritma: kompleksitas waktu dan ruang dianalisis terpisah. Unsur istilah yang menyusunnya (worst/average/best case) diurai lebih dulu, sebab kekeliruan pada model teoretis untuk worst/average/best case umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur worst/average/best case diringkas oleh pakem kelompok berikut: membuktikan kebenaran greedy adalah bagian tersulit. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi worst/average/best case pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus worst/average/best case dari awal sampai akhir: rumusan soal, penerapan pakem greedy memilih optimum lokal di setiap tahap pada worst/average/best case, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data worst/average/best case yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang worst/average/best case dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam model teoretis untuk worst/average/best case. Ruang subbab sebelumnya ("Pengertian worst/average/best case dan kedudukannya dalam bab ini") dan subbab berikutnya ("Penerapan worst/average/best case pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian worst/average/best case dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, worst/average/best case kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan worst/average/best case pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Algoritma dan Struktur Data ditopang oleh pakem divide and conquer memecah lalu menggabungkan solusi; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil worst/average/best case sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>C. Penerapan worst/average/best case pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan worst/average/best case secara tepat dalam rangkaian model teoretis untuk worst/average/best case. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai worst/average/best case — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan worst/average/best case pada kasus nyata dalam model teoretis untuk worst/average/best case</li>
    <li>Kerangka: greedy memilih optimum lokal di setiap tahap; kerangka kerja terkait: membuktikan kebenaran greedy adalah bagian tersulit</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti worst/average/best case sebagaimana dirumuskan pakem kelompok Desain dan Analisis Algoritma: divide and conquer memecah lalu menggabungkan solusi. Istilah penyusunnya — worst/average/best case — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam model teoretis untuk worst/average/best case. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur worst/average/best case diringkas oleh pakem kelompok berikut: pemrograman dinamis menyimpan hasil subproblem yang tak bebas. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi worst/average/best case pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus worst/average/best case dari awal sampai akhir: rumusan soal, penerapan pakem notasi Big-O adalah batas atas asimtotik pertumbuhan pada worst/average/best case, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data worst/average/best case yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang worst/average/best case dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam model teoretis untuk worst/average/best case. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung worst/average/best case") dan subbab berikutnya ("Salah tafsir yang lazim mengenai worst/average/best case") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung worst/average/best case" sebagai bekal masuk; tanpa bekal itu, worst/average/best case kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai worst/average/best case", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Algoritma dan Struktur Data ditopang oleh pakem membuktikan kebenaran greedy adalah bagian tersulit; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil worst/average/best case sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada worst/average/best case rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam model teoretis untuk worst/average/best case. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem pemrograman dinamis menyimpan hasil subproblem yang tak bebas, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>D. Salah tafsir yang lazim mengenai worst/average/best case</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan worst/average/best case secara tepat dalam rangkaian model teoretis untuk worst/average/best case. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil worst/average/best case dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai worst/average/best case dalam model teoretis untuk worst/average/best case</li>
    <li>Kerangka: divide and conquer memecah lalu menggabungkan solusi; dimensi hitung terkait: greedy memilih optimum lokal di setiap tahap</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: worst/average/best case dipahami mengikuti pakem kelompok Desain dan Analisis Algoritma — notasi Big-O adalah batas atas asimtotik pertumbuhan. Unsur istilah yang menyusunnya (worst/average/best case) diurai lebih dulu, sebab kekeliruan pada model teoretis untuk worst/average/best case umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada worst/average/best case bertumpu pada pakem kelompok ini: greedy memilih optimum lokal di setiap tahap. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal worst/average/best case dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi model teoretis untuk worst/average/best case diambil kasus yang memuat worst/average/best case, lalu worst/average/best case dikerjakan mengikuti pakem kompleksitas waktu dan ruang dianalisis terpisah sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data worst/average/best case dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga worst/average/best case harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini model teoretis untuk worst/average/best case dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Penerapan worst/average/best case pada kasus nyata") dan subbab berikutnya ("Pertanyaan terbuka terkait worst/average/best case") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan worst/average/best case pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, worst/average/best case kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait worst/average/best case", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Algoritma dan Struktur Data, subbab ini menempati simpul yang menghubungkan model teoretis untuk worst/average/best case dengan pakem divide and conquer memecah lalu menggabungkan solusi; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada worst/average/best case, kekeliruan khas pembaca adalah tertukar antara worst/average/best case dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>E. Pertanyaan terbuka terkait worst/average/best case</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan worst/average/best case secara tepat dalam rangkaian model teoretis untuk worst/average/best case. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai worst/average/best case — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait worst/average/best case dalam model teoretis untuk worst/average/best case</li>
    <li>Kerangka: membuktikan kebenaran greedy adalah bagian tersulit; dimensi hitung terkait: greedy memilih optimum lokal di setiap tahap</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: worst/average/best case dipahami mengikuti pakem kelompok Desain dan Analisis Algoritma — pemrograman dinamis menyimpan hasil subproblem yang tak bebas. Pembaca dikenalkan pada kosakata pokoknya — worst/average/best case — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di model teoretis untuk worst/average/best case, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada worst/average/best case bertumpu pada pakem kelompok ini: membuktikan kebenaran greedy adalah bagian tersulit. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal worst/average/best case dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi model teoretis untuk worst/average/best case diambil kasus yang memuat worst/average/best case, lalu worst/average/best case dikerjakan mengikuti pakem kompleksitas waktu dan ruang dianalisis terpisah sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data worst/average/best case dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga worst/average/best case harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini model teoretis untuk worst/average/best case dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai worst/average/best case") dan subbab berikutnya ("Sejarah singkat pemahaman tentang worst/average/best case") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai worst/average/best case" sebagai bekal masuk; tanpa bekal itu, worst/average/best case kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang worst/average/best case", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Algoritma dan Struktur Data, subbab ini menempati simpul yang menghubungkan model teoretis untuk worst/average/best case dengan pakem greedy memilih optimum lokal di setiap tahap; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>F. Sejarah singkat pemahaman tentang worst/average/best case</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan worst/average/best case secara tepat dalam rangkaian model teoretis untuk worst/average/best case. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok worst/average/best case tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang worst/average/best case dalam model teoretis untuk worst/average/best case</li>
    <li>Kerangka: divide and conquer memecah lalu menggabungkan solusi; dimensi hitung terkait: greedy memilih optimum lokal di setiap tahap</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah worst/average/best case, dibaca persis dalam pakem kelompok Desain dan Analisis Algoritma: kompleksitas waktu dan ruang dianalisis terpisah. Unsur istilah yang menyusunnya (worst/average/best case) diurai lebih dulu, sebab kekeliruan pada model teoretis untuk worst/average/best case umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: divide and conquer memecah lalu menggabungkan solusi. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks worst/average/best case.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada worst/average/best case, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang model teoretis untuk worst/average/best case yang memuat worst/average/best case: diketahui dan ditanyakan ditulis lebih dulu, pakem notasi Big-O adalah batas atas asimtotik pertumbuhan diterapkan pada worst/average/best case baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada worst/average/best case diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada worst/average/best case, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam model teoretis untuk worst/average/best case. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait worst/average/best case") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan worst/average/best case") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait worst/average/best case" sebagai bekal masuk; tanpa bekal itu, worst/average/best case kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan worst/average/best case", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Algoritma dan Struktur Data, pokok ini bertumpu pada pakem pemrograman dinamis menyimpan hasil subproblem yang tak bebas dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>G. Teknik pengukuran yang terkait dengan worst/average/best case</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan worst/average/best case secara tepat dalam rangkaian model teoretis untuk worst/average/best case. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok worst/average/best case tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan worst/average/best case dalam model teoretis untuk worst/average/best case</li>
    <li>Kerangka: greedy memilih optimum lokal di setiap tahap; kerangka kerja terkait: notasi Big-O adalah batas atas asimtotik pertumbuhan</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: worst/average/best case dipahami mengikuti pakem kelompok Desain dan Analisis Algoritma — divide and conquer memecah lalu menggabungkan solusi. Unsur istilah yang menyusunnya (worst/average/best case) diurai lebih dulu, sebab kekeliruan pada model teoretis untuk worst/average/best case umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada worst/average/best case bertumpu pada pakem kelompok ini: membuktikan kebenaran greedy adalah bagian tersulit. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal worst/average/best case dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi model teoretis untuk worst/average/best case diambil kasus yang memuat worst/average/best case, lalu worst/average/best case dikerjakan mengikuti pakem pemrograman dinamis menyimpan hasil subproblem yang tak bebas sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data worst/average/best case dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga worst/average/best case harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam model teoretis untuk worst/average/best case. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang worst/average/best case") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang worst/average/best case" sebagai bekal masuk; tanpa bekal itu, worst/average/best case kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal model teoretis untuk worst/average/best case untuk dipakai pada bab berikutnya, "Mekanisme di balik worst/average/best case". Dalam susunan cabang Algoritma dan Struktur Data, subbab ini menempati simpul yang menghubungkan model teoretis untuk worst/average/best case dengan pakem greedy memilih optimum lokal di setiap tahap; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada worst/average/best case, kekeliruan khas pembaca adalah tertukar antara worst/average/best case dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 16: Mekanisme di balik worst/average/best case</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Kompleksitas: Big-O, Omega, dan Theta" (Bidang Ilmu Komputer, cabang Algoritma dan Struktur Data, kelompok Desain dan Analisis Algoritma). Isi bab bergerak melalui pengertian worst/average/best case dan kedudukannya dalam bab ini; Mekanisme worst/average/best case langkah demi langkah; Penerapan worst/average/best case pada kasus nyata; Pertanyaan terbuka terkait worst/average/best case. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan mekanisme di balik worst/average/best case sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian worst/average/best case dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan worst/average/best case secara tepat dalam rangkaian mekanisme di balik worst/average/best case. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil worst/average/best case dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian worst/average/best case dalam mekanisme di balik worst/average/best case</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: divide and conquer memecah lalu menggabungkan solusi; kerangka kerja terkait: kompleksitas waktu dan ruang dianalisis terpisah</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah worst/average/best case, dibaca persis dalam pakem kelompok Desain dan Analisis Algoritma: membuktikan kebenaran greedy adalah bagian tersulit. Pembaca dikenalkan pada kosakata pokoknya — worst/average/best case — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di mekanisme di balik worst/average/best case, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: kompleksitas waktu dan ruang dianalisis terpisah. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks worst/average/best case.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada worst/average/best case, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang mekanisme di balik worst/average/best case yang memuat worst/average/best case: diketahui dan ditanyakan ditulis lebih dulu, pakem greedy memilih optimum lokal di setiap tahap diterapkan pada worst/average/best case baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada worst/average/best case diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada worst/average/best case, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini mekanisme di balik worst/average/best case dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Mekanisme worst/average/best case langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, worst/average/best case meletakkan bekal bagi seluruh rangkaian mekanisme di balik worst/average/best case. Ke depan, hasilnya diteruskan ke "Mekanisme worst/average/best case langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Algoritma dan Struktur Data, pokok ini bertumpu pada pakem pemrograman dinamis menyimpan hasil subproblem yang tak bebas dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>B. Mekanisme worst/average/best case langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan worst/average/best case secara tepat dalam rangkaian mekanisme di balik worst/average/best case. Pada akhir subbab, pembaca sanggup membedakan worst/average/best case dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam mekanisme di balik worst/average/best case.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme worst/average/best case langkah demi langkah dalam mekanisme di balik worst/average/best case</li>
    <li>Kerangka: notasi Big-O adalah batas atas asimtotik pertumbuhan; kerangka kerja terkait: greedy memilih optimum lokal di setiap tahap</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: worst/average/best case dipahami mengikuti pakem kelompok Desain dan Analisis Algoritma — kompleksitas waktu dan ruang dianalisis terpisah. Unsur istilah yang menyusunnya (worst/average/best case) diurai lebih dulu, sebab kekeliruan pada mekanisme di balik worst/average/best case umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada worst/average/best case bertumpu pada pakem kelompok ini: greedy memilih optimum lokal di setiap tahap. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal worst/average/best case dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi mekanisme di balik worst/average/best case diambil kasus yang memuat worst/average/best case, lalu worst/average/best case dikerjakan mengikuti pakem divide and conquer memecah lalu menggabungkan solusi sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data worst/average/best case dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga worst/average/best case harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam mekanisme di balik worst/average/best case. Ruang subbab sebelumnya ("Pengertian worst/average/best case dan kedudukannya dalam bab ini") dan subbab berikutnya ("Penerapan worst/average/best case pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian worst/average/best case dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, worst/average/best case kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan worst/average/best case pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Algoritma dan Struktur Data, subbab ini menempati simpul yang menghubungkan mekanisme di balik worst/average/best case dengan pakem notasi Big-O adalah batas atas asimtotik pertumbuhan; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada worst/average/best case, kekeliruan khas pembaca adalah tertukar antara worst/average/best case dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>C. Penerapan worst/average/best case pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan worst/average/best case secara tepat dalam rangkaian mekanisme di balik worst/average/best case. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai worst/average/best case — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan worst/average/best case pada kasus nyata dalam mekanisme di balik worst/average/best case</li>
    <li>Kerangka: kompleksitas waktu dan ruang dianalisis terpisah; kerangka kerja terkait: notasi Big-O adalah batas atas asimtotik pertumbuhan</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti worst/average/best case sebagaimana dirumuskan pakem kelompok Desain dan Analisis Algoritma: membuktikan kebenaran greedy adalah bagian tersulit. Pembaca dikenalkan pada kosakata pokoknya — worst/average/best case — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di mekanisme di balik worst/average/best case, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur worst/average/best case diringkas oleh pakem kelompok berikut: pemrograman dinamis menyimpan hasil subproblem yang tak bebas. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi worst/average/best case pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus worst/average/best case dari awal sampai akhir: rumusan soal, penerapan pakem greedy memilih optimum lokal di setiap tahap pada worst/average/best case, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data worst/average/best case yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang worst/average/best case dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini mekanisme di balik worst/average/best case dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Mekanisme worst/average/best case langkah demi langkah") dan subbab berikutnya ("Pertanyaan terbuka terkait worst/average/best case") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme worst/average/best case langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, worst/average/best case kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait worst/average/best case", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Algoritma dan Struktur Data ditopang oleh pakem notasi Big-O adalah batas atas asimtotik pertumbuhan; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil worst/average/best case sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada worst/average/best case rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam mekanisme di balik worst/average/best case. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem pemrograman dinamis menyimpan hasil subproblem yang tak bebas, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>D. Pertanyaan terbuka terkait worst/average/best case</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan worst/average/best case secara tepat dalam rangkaian mekanisme di balik worst/average/best case. Pada akhir subbab, pembaca sanggup membedakan worst/average/best case dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam mekanisme di balik worst/average/best case.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait worst/average/best case dalam mekanisme di balik worst/average/best case</li>
    <li>Kerangka: membuktikan kebenaran greedy adalah bagian tersulit; kerangka kerja terkait: kompleksitas waktu dan ruang dianalisis terpisah</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: worst/average/best case dipahami mengikuti pakem kelompok Desain dan Analisis Algoritma — pemrograman dinamis menyimpan hasil subproblem yang tak bebas. Pembaca dikenalkan pada kosakata pokoknya — worst/average/best case — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di mekanisme di balik worst/average/best case, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada worst/average/best case bertumpu pada pakem kelompok ini: divide and conquer memecah lalu menggabungkan solusi. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal worst/average/best case dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi mekanisme di balik worst/average/best case diambil kasus yang memuat worst/average/best case, lalu worst/average/best case dikerjakan mengikuti pakem notasi Big-O adalah batas atas asimtotik pertumbuhan sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data worst/average/best case dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga worst/average/best case harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam mekanisme di balik worst/average/best case. Ruang subbab sebelumnya ("Penerapan worst/average/best case pada kasus nyata") dan subbab berikutnya ("Sejarah singkat pemahaman tentang worst/average/best case") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan worst/average/best case pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, worst/average/best case kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang worst/average/best case", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Algoritma dan Struktur Data, subbab ini menempati simpul yang menghubungkan mekanisme di balik worst/average/best case dengan pakem membuktikan kebenaran greedy adalah bagian tersulit; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>E. Sejarah singkat pemahaman tentang worst/average/best case</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan worst/average/best case secara tepat dalam rangkaian mekanisme di balik worst/average/best case. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil worst/average/best case dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang worst/average/best case dalam mekanisme di balik worst/average/best case</li>
    <li>Kerangka: divide and conquer memecah lalu menggabungkan solusi; kerangka kerja terkait: greedy memilih optimum lokal di setiap tahap</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: worst/average/best case dipahami mengikuti pakem kelompok Desain dan Analisis Algoritma — greedy memilih optimum lokal di setiap tahap. Pembaca dikenalkan pada kosakata pokoknya — worst/average/best case — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di mekanisme di balik worst/average/best case, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada worst/average/best case bertumpu pada pakem kelompok ini: kompleksitas waktu dan ruang dianalisis terpisah. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal worst/average/best case dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi mekanisme di balik worst/average/best case diambil kasus yang memuat worst/average/best case, lalu worst/average/best case dikerjakan mengikuti pakem notasi Big-O adalah batas atas asimtotik pertumbuhan sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data worst/average/best case dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga worst/average/best case harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam mekanisme di balik worst/average/best case. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait worst/average/best case") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan worst/average/best case") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait worst/average/best case" sebagai bekal masuk; tanpa bekal itu, worst/average/best case kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan worst/average/best case", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Algoritma dan Struktur Data, subbab ini menempati simpul yang menghubungkan mekanisme di balik worst/average/best case dengan pakem divide and conquer memecah lalu menggabungkan solusi; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>F. Teknik pengukuran yang terkait dengan worst/average/best case</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan worst/average/best case secara tepat dalam rangkaian mekanisme di balik worst/average/best case. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok worst/average/best case tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan worst/average/best case dalam mekanisme di balik worst/average/best case</li>
    <li>Kerangka: greedy memilih optimum lokal di setiap tahap; dimensi hitung terkait: divide and conquer memecah lalu menggabungkan solusi</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti worst/average/best case sebagaimana dirumuskan pakem kelompok Desain dan Analisis Algoritma: membuktikan kebenaran greedy adalah bagian tersulit. Unsur istilah yang menyusunnya (worst/average/best case) diurai lebih dulu, sebab kekeliruan pada mekanisme di balik worst/average/best case umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur worst/average/best case diringkas oleh pakem kelompok berikut: pemrograman dinamis menyimpan hasil subproblem yang tak bebas. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi worst/average/best case pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus worst/average/best case dari awal sampai akhir: rumusan soal, penerapan pakem greedy memilih optimum lokal di setiap tahap pada worst/average/best case, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data worst/average/best case yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang worst/average/best case dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini mekanisme di balik worst/average/best case dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang worst/average/best case") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang worst/average/best case" sebagai bekal masuk; tanpa bekal itu, worst/average/best case kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal mekanisme di balik worst/average/best case untuk dipakai pada bab berikutnya, "Model teoretis untuk waktu vs ruang". Kedudukan subbab ini pada cabang Algoritma dan Struktur Data ditopang oleh pakem divide and conquer memecah lalu menggabungkan solusi; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil worst/average/best case sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada worst/average/best case rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam mekanisme di balik worst/average/best case. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem pemrograman dinamis menyimpan hasil subproblem yang tak bebas, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

</details>

<details>
<summary><h2>Bab 17: Model teoretis untuk waktu vs ruang</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Kompleksitas: Big-O, Omega, dan Theta" (Bidang Ilmu Komputer, cabang Algoritma dan Struktur Data, kelompok Desain dan Analisis Algoritma). Isi bab bergerak melalui pengertian waktu vs ruang dan kedudukannya dalam bab ini; Bukti, data, dan contoh pendukung waktu vs ruang; Penerapan waktu vs ruang pada kasus nyata; Batas keabsahan dan kegagalan model waktu vs ruang. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan model teoretis untuk waktu vs ruang sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian waktu vs ruang dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan waktu vs ruang secara tepat dalam rangkaian model teoretis untuk waktu vs ruang. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok waktu vs ruang tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian waktu vs ruang dalam model teoretis untuk waktu vs ruang</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: notasi Big-O adalah batas atas asimtotik pertumbuhan; dimensi hitung terkait: pemrograman dinamis menyimpan hasil subproblem yang tak bebas</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: waktu vs ruang dipahami mengikuti pakem kelompok Desain dan Analisis Algoritma — kompleksitas waktu dan ruang dianalisis terpisah. Istilah penyusunnya — waktu vs ruang — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam model teoretis untuk waktu vs ruang. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada waktu vs ruang bertumpu pada pakem kelompok ini: membuktikan kebenaran greedy adalah bagian tersulit. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal waktu vs ruang dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi model teoretis untuk waktu vs ruang diambil kasus yang memuat waktu vs ruang, lalu waktu vs ruang dikerjakan mengikuti pakem greedy memilih optimum lokal di setiap tahap sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data waktu vs ruang dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga waktu vs ruang harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam model teoretis untuk waktu vs ruang. Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung waktu vs ruang") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, waktu vs ruang meletakkan bekal bagi seluruh rangkaian model teoretis untuk waktu vs ruang. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung waktu vs ruang", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Algoritma dan Struktur Data, subbab ini menempati simpul yang menghubungkan model teoretis untuk waktu vs ruang dengan pakem pemrograman dinamis menyimpan hasil subproblem yang tak bebas; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung waktu vs ruang</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan waktu vs ruang secara tepat dalam rangkaian model teoretis untuk waktu vs ruang. Pada akhir subbab, pembaca sanggup membedakan waktu vs ruang dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam model teoretis untuk waktu vs ruang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam model teoretis untuk waktu vs ruang</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung waktu vs ruang pada subbab ini</li>
    <li>Kerangka: pemrograman dinamis menyimpan hasil subproblem yang tak bebas; kerangka kerja terkait: greedy memilih optimum lokal di setiap tahap</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah waktu vs ruang, dibaca persis dalam pakem kelompok Desain dan Analisis Algoritma: kompleksitas waktu dan ruang dianalisis terpisah. Istilah penyusunnya — waktu vs ruang — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam model teoretis untuk waktu vs ruang. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: membuktikan kebenaran greedy adalah bagian tersulit. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks waktu vs ruang.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada waktu vs ruang, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang model teoretis untuk waktu vs ruang yang memuat waktu vs ruang: diketahui dan ditanyakan ditulis lebih dulu, pakem divide and conquer memecah lalu menggabungkan solusi diterapkan pada waktu vs ruang baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada waktu vs ruang diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada waktu vs ruang, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam model teoretis untuk waktu vs ruang. Ruang subbab sebelumnya ("Pengertian waktu vs ruang dan kedudukannya dalam bab ini") dan subbab berikutnya ("Penerapan waktu vs ruang pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian waktu vs ruang dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, waktu vs ruang kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan waktu vs ruang pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Algoritma dan Struktur Data, pokok ini bertumpu pada pakem greedy memilih optimum lokal di setiap tahap dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>C. Penerapan waktu vs ruang pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan waktu vs ruang secara tepat dalam rangkaian model teoretis untuk waktu vs ruang. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil waktu vs ruang dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan waktu vs ruang pada kasus nyata dalam model teoretis untuk waktu vs ruang</li>
    <li>Kerangka: kompleksitas waktu dan ruang dianalisis terpisah; kerangka kerja terkait: membuktikan kebenaran greedy adalah bagian tersulit</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti waktu vs ruang sebagaimana dirumuskan pakem kelompok Desain dan Analisis Algoritma: kompleksitas waktu dan ruang dianalisis terpisah. Istilah penyusunnya — waktu vs ruang — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam model teoretis untuk waktu vs ruang. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur waktu vs ruang diringkas oleh pakem kelompok berikut: divide and conquer memecah lalu menggabungkan solusi. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi waktu vs ruang pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus waktu vs ruang dari awal sampai akhir: rumusan soal, penerapan pakem notasi Big-O adalah batas atas asimtotik pertumbuhan pada waktu vs ruang, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data waktu vs ruang yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang waktu vs ruang dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam model teoretis untuk waktu vs ruang. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung waktu vs ruang") dan subbab berikutnya ("Batas keabsahan dan kegagalan model waktu vs ruang") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung waktu vs ruang" sebagai bekal masuk; tanpa bekal itu, waktu vs ruang kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model waktu vs ruang", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Algoritma dan Struktur Data ditopang oleh pakem membuktikan kebenaran greedy adalah bagian tersulit; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil waktu vs ruang sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada waktu vs ruang rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam model teoretis untuk waktu vs ruang. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem divide and conquer memecah lalu menggabungkan solusi, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>D. Batas keabsahan dan kegagalan model waktu vs ruang</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan waktu vs ruang secara tepat dalam rangkaian model teoretis untuk waktu vs ruang. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok waktu vs ruang tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam model teoretis untuk waktu vs ruang</li>
    <li>Pokok kegagalan model waktu vs ruang pada subbab ini</li>
    <li>Kerangka: kompleksitas waktu dan ruang dianalisis terpisah; dimensi hitung terkait: membuktikan kebenaran greedy adalah bagian tersulit</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: waktu vs ruang dipahami mengikuti pakem kelompok Desain dan Analisis Algoritma — kompleksitas waktu dan ruang dianalisis terpisah. Unsur istilah yang menyusunnya (waktu vs ruang) diurai lebih dulu, sebab kekeliruan pada model teoretis untuk waktu vs ruang umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada waktu vs ruang bertumpu pada pakem kelompok ini: pemrograman dinamis menyimpan hasil subproblem yang tak bebas. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal waktu vs ruang dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi model teoretis untuk waktu vs ruang diambil kasus yang memuat waktu vs ruang, lalu waktu vs ruang dikerjakan mengikuti pakem greedy memilih optimum lokal di setiap tahap sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data waktu vs ruang dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga waktu vs ruang harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini model teoretis untuk waktu vs ruang dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Penerapan waktu vs ruang pada kasus nyata") dan subbab berikutnya ("Sejarah singkat pemahaman tentang waktu vs ruang") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan waktu vs ruang pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, waktu vs ruang kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang waktu vs ruang", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Algoritma dan Struktur Data, subbab ini menempati simpul yang menghubungkan model teoretis untuk waktu vs ruang dengan pakem notasi Big-O adalah batas atas asimtotik pertumbuhan; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>E. Sejarah singkat pemahaman tentang waktu vs ruang</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan waktu vs ruang secara tepat dalam rangkaian model teoretis untuk waktu vs ruang. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil waktu vs ruang dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang waktu vs ruang dalam model teoretis untuk waktu vs ruang</li>
    <li>Kerangka: pemrograman dinamis menyimpan hasil subproblem yang tak bebas; dimensi hitung terkait: kompleksitas waktu dan ruang dianalisis terpisah</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: waktu vs ruang dipahami mengikuti pakem kelompok Desain dan Analisis Algoritma — kompleksitas waktu dan ruang dianalisis terpisah. Pembaca dikenalkan pada kosakata pokoknya — waktu vs ruang — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di model teoretis untuk waktu vs ruang, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada waktu vs ruang bertumpu pada pakem kelompok ini: membuktikan kebenaran greedy adalah bagian tersulit. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal waktu vs ruang dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi model teoretis untuk waktu vs ruang diambil kasus yang memuat waktu vs ruang, lalu waktu vs ruang dikerjakan mengikuti pakem divide and conquer memecah lalu menggabungkan solusi sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data waktu vs ruang dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga waktu vs ruang harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini model teoretis untuk waktu vs ruang dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model waktu vs ruang") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model waktu vs ruang" sebagai bekal masuk; tanpa bekal itu, waktu vs ruang kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal model teoretis untuk waktu vs ruang untuk dipakai pada bab berikutnya, "Pertanyaan terbuka seputar amortized)". Dalam susunan cabang Algoritma dan Struktur Data, subbab ini menempati simpul yang menghubungkan model teoretis untuk waktu vs ruang dengan pakem pemrograman dinamis menyimpan hasil subproblem yang tak bebas; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 18: Pertanyaan terbuka seputar amortized)</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Kompleksitas: Big-O, Omega, dan Theta" (Bidang Ilmu Komputer, cabang Algoritma dan Struktur Data, kelompok Desain dan Analisis Algoritma). Isi bab bergerak melalui mekanisme amortized) langkah demi langkah; Bukti, data, dan contoh pendukung amortized); Penerapan amortized) pada kasus nyata; Pertanyaan terbuka terkait amortized). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan pertanyaan terbuka seputar amortized) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Mekanisme amortized) langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan amortized) secara tepat dalam rangkaian pertanyaan terbuka seputar amortized). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai amortized) — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme amortized) langkah demi langkah dalam pertanyaan terbuka seputar amortized)</li>
    <li>Kerangka: pemrograman dinamis menyimpan hasil subproblem yang tak bebas; dimensi hitung terkait: divide and conquer memecah lalu menggabungkan solusi</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti amortized) sebagaimana dirumuskan pakem kelompok Desain dan Analisis Algoritma: notasi Big-O adalah batas atas asimtotik pertumbuhan. Istilah penyusunnya — amortized) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam pertanyaan terbuka seputar amortized). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur amortized) diringkas oleh pakem kelompok berikut: greedy memilih optimum lokal di setiap tahap. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi amortized) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus amortized) dari awal sampai akhir: rumusan soal, penerapan pakem divide and conquer memecah lalu menggabungkan solusi pada amortized), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data amortized) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang amortized) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pertanyaan terbuka seputar amortized). Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung amortized)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, amortized) meletakkan bekal bagi seluruh rangkaian pertanyaan terbuka seputar amortized). Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung amortized)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Algoritma dan Struktur Data ditopang oleh pakem membuktikan kebenaran greedy adalah bagian tersulit; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil amortized) sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada amortized) rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam pertanyaan terbuka seputar amortized). Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem greedy memilih optimum lokal di setiap tahap, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung amortized)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan amortized) secara tepat dalam rangkaian pertanyaan terbuka seputar amortized). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok amortized) tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam pertanyaan terbuka seputar amortized)</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung amortized) pada subbab ini</li>
    <li>Kerangka: divide and conquer memecah lalu menggabungkan solusi; dimensi hitung terkait: pemrograman dinamis menyimpan hasil subproblem yang tak bebas</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah amortized), dibaca persis dalam pakem kelompok Desain dan Analisis Algoritma: greedy memilih optimum lokal di setiap tahap. Pembaca dikenalkan pada kosakata pokoknya — amortized) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di pertanyaan terbuka seputar amortized), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: kompleksitas waktu dan ruang dianalisis terpisah. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks amortized).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada amortized), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang pertanyaan terbuka seputar amortized) yang memuat amortized): diketahui dan ditanyakan ditulis lebih dulu, pakem membuktikan kebenaran greedy adalah bagian tersulit diterapkan pada amortized) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada amortized) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada amortized), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini pertanyaan terbuka seputar amortized) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Mekanisme amortized) langkah demi langkah") dan subbab berikutnya ("Penerapan amortized) pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme amortized) langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, amortized) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan amortized) pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Algoritma dan Struktur Data, pokok ini bertumpu pada pakem notasi Big-O adalah batas atas asimtotik pertumbuhan dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>C. Penerapan amortized) pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan amortized) secara tepat dalam rangkaian pertanyaan terbuka seputar amortized). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai amortized) — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan amortized) pada kasus nyata dalam pertanyaan terbuka seputar amortized)</li>
    <li>Kerangka: notasi Big-O adalah batas atas asimtotik pertumbuhan; dimensi hitung terkait: divide and conquer memecah lalu menggabungkan solusi</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah amortized), dibaca persis dalam pakem kelompok Desain dan Analisis Algoritma: membuktikan kebenaran greedy adalah bagian tersulit. Pembaca dikenalkan pada kosakata pokoknya — amortized) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di pertanyaan terbuka seputar amortized), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: greedy memilih optimum lokal di setiap tahap. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks amortized).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada amortized), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang pertanyaan terbuka seputar amortized) yang memuat amortized): diketahui dan ditanyakan ditulis lebih dulu, pakem divide and conquer memecah lalu menggabungkan solusi diterapkan pada amortized) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada amortized) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada amortized), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini pertanyaan terbuka seputar amortized) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung amortized)") dan subbab berikutnya ("Pertanyaan terbuka terkait amortized)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung amortized)" sebagai bekal masuk; tanpa bekal itu, amortized) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait amortized)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Algoritma dan Struktur Data, pokok ini bertumpu pada pakem pemrograman dinamis menyimpan hasil subproblem yang tak bebas dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada amortized) ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (greedy memilih optimum lokal di setiap tahap); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>D. Pertanyaan terbuka terkait amortized)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan amortized) secara tepat dalam rangkaian pertanyaan terbuka seputar amortized). Pada akhir subbab, pembaca sanggup membedakan amortized) dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam pertanyaan terbuka seputar amortized).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait amortized) dalam pertanyaan terbuka seputar amortized)</li>
    <li>Kerangka: kompleksitas waktu dan ruang dianalisis terpisah; dimensi hitung terkait: notasi Big-O adalah batas atas asimtotik pertumbuhan</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah amortized), dibaca persis dalam pakem kelompok Desain dan Analisis Algoritma: notasi Big-O adalah batas atas asimtotik pertumbuhan. Unsur istilah yang menyusunnya (amortized)) diurai lebih dulu, sebab kekeliruan pada pertanyaan terbuka seputar amortized) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: kompleksitas waktu dan ruang dianalisis terpisah. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks amortized).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada amortized), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang pertanyaan terbuka seputar amortized) yang memuat amortized): diketahui dan ditanyakan ditulis lebih dulu, pakem membuktikan kebenaran greedy adalah bagian tersulit diterapkan pada amortized) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada amortized) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada amortized), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini pertanyaan terbuka seputar amortized) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Penerapan amortized) pada kasus nyata") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam amortized)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan amortized) pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, amortized) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam amortized)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Algoritma dan Struktur Data, pokok ini bertumpu pada pakem pemrograman dinamis menyimpan hasil subproblem yang tak bebas dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>E. Perbandingan dengan pendekatan lain dalam amortized)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan amortized) secara tepat dalam rangkaian pertanyaan terbuka seputar amortized). Pada akhir subbab, pembaca sanggup membedakan amortized) dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam pertanyaan terbuka seputar amortized).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam amortized) dalam pertanyaan terbuka seputar amortized)</li>
    <li>Kerangka: divide and conquer memecah lalu menggabungkan solusi; kerangka kerja terkait: pemrograman dinamis menyimpan hasil subproblem yang tak bebas</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti amortized) sebagaimana dirumuskan pakem kelompok Desain dan Analisis Algoritma: greedy memilih optimum lokal di setiap tahap. Pembaca dikenalkan pada kosakata pokoknya — amortized) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di pertanyaan terbuka seputar amortized), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur amortized) diringkas oleh pakem kelompok berikut: notasi Big-O adalah batas atas asimtotik pertumbuhan. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi amortized) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus amortized) dari awal sampai akhir: rumusan soal, penerapan pakem divide and conquer memecah lalu menggabungkan solusi pada amortized), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data amortized) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang amortized) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pertanyaan terbuka seputar amortized). Ruang subbab sebelumnya ("Pertanyaan terbuka terkait amortized)") dan subbab berikutnya ("Sintesis sementara mengenai amortized)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait amortized)" sebagai bekal masuk; tanpa bekal itu, amortized) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai amortized)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Algoritma dan Struktur Data ditopang oleh pakem kompleksitas waktu dan ruang dianalisis terpisah; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil amortized) sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>F. Sintesis sementara mengenai amortized)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan amortized) secara tepat dalam rangkaian pertanyaan terbuka seputar amortized). Pada akhir subbab, pembaca sanggup membedakan amortized) dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam pertanyaan terbuka seputar amortized).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai amortized) dalam pertanyaan terbuka seputar amortized)</li>
    <li>Kerangka: greedy memilih optimum lokal di setiap tahap; dimensi hitung terkait: pemrograman dinamis menyimpan hasil subproblem yang tak bebas</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti amortized) sebagaimana dirumuskan pakem kelompok Desain dan Analisis Algoritma: membuktikan kebenaran greedy adalah bagian tersulit. Pembaca dikenalkan pada kosakata pokoknya — amortized) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di pertanyaan terbuka seputar amortized), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur amortized) diringkas oleh pakem kelompok berikut: notasi Big-O adalah batas atas asimtotik pertumbuhan. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi amortized) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus amortized) dari awal sampai akhir: rumusan soal, penerapan pakem greedy memilih optimum lokal di setiap tahap pada amortized), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data amortized) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang amortized) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pertanyaan terbuka seputar amortized). Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam amortized)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Perbandingan dengan pendekatan lain dalam amortized)" sebagai bekal masuk; tanpa bekal itu, amortized) kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal pertanyaan terbuka seputar amortized) untuk dipakai pada bab berikutnya, "Besaran dan hubungan kunci pada worst/average/best case". Kedudukan subbab ini pada cabang Algoritma dan Struktur Data ditopang oleh pakem pemrograman dinamis menyimpan hasil subproblem yang tak bebas; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil amortized) sebagai bahan mentahnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 19: Besaran dan hubungan kunci pada worst/average/best case</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Kompleksitas: Big-O, Omega, dan Theta" (Bidang Ilmu Komputer, cabang Algoritma dan Struktur Data, kelompok Desain dan Analisis Algoritma). Isi bab bergerak melalui mekanisme worst/average/best case langkah demi langkah; Salah tafsir yang lazim mengenai worst/average/best case; Teknik pengukuran yang terkait dengan worst/average/best case; Perbandingan dengan pendekatan lain dalam worst/average/best case. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan besaran dan hubungan kunci pada worst/average/best case sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Mekanisme worst/average/best case langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan worst/average/best case secara tepat dalam rangkaian besaran dan hubungan kunci pada worst/average/best case. Pada akhir subbab, pembaca sanggup membedakan worst/average/best case dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam besaran dan hubungan kunci pada worst/average/best case.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme worst/average/best case langkah demi langkah dalam besaran dan hubungan kunci pada worst/average/best case</li>
    <li>Kerangka: kompleksitas waktu dan ruang dianalisis terpisah; kerangka kerja terkait: membuktikan kebenaran greedy adalah bagian tersulit</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah worst/average/best case, dibaca persis dalam pakem kelompok Desain dan Analisis Algoritma: notasi Big-O adalah batas atas asimtotik pertumbuhan. Istilah penyusunnya — worst/average/best case — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam besaran dan hubungan kunci pada worst/average/best case. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: membuktikan kebenaran greedy adalah bagian tersulit. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks worst/average/best case.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada worst/average/best case, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang besaran dan hubungan kunci pada worst/average/best case yang memuat worst/average/best case: diketahui dan ditanyakan ditulis lebih dulu, pakem divide and conquer memecah lalu menggabungkan solusi diterapkan pada worst/average/best case baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada worst/average/best case diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada worst/average/best case, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini besaran dan hubungan kunci pada worst/average/best case dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Salah tafsir yang lazim mengenai worst/average/best case") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, worst/average/best case meletakkan bekal bagi seluruh rangkaian besaran dan hubungan kunci pada worst/average/best case. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai worst/average/best case", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Algoritma dan Struktur Data, pokok ini bertumpu pada pakem greedy memilih optimum lokal di setiap tahap dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada worst/average/best case ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (membuktikan kebenaran greedy adalah bagian tersulit); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>B. Salah tafsir yang lazim mengenai worst/average/best case</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan worst/average/best case secara tepat dalam rangkaian besaran dan hubungan kunci pada worst/average/best case. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai worst/average/best case — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai worst/average/best case dalam besaran dan hubungan kunci pada worst/average/best case</li>
    <li>Kerangka: kompleksitas waktu dan ruang dianalisis terpisah; dimensi hitung terkait: pemrograman dinamis menyimpan hasil subproblem yang tak bebas</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti worst/average/best case sebagaimana dirumuskan pakem kelompok Desain dan Analisis Algoritma: notasi Big-O adalah batas atas asimtotik pertumbuhan. Unsur istilah yang menyusunnya (worst/average/best case) diurai lebih dulu, sebab kekeliruan pada besaran dan hubungan kunci pada worst/average/best case umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur worst/average/best case diringkas oleh pakem kelompok berikut: membuktikan kebenaran greedy adalah bagian tersulit. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi worst/average/best case pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus worst/average/best case dari awal sampai akhir: rumusan soal, penerapan pakem greedy memilih optimum lokal di setiap tahap pada worst/average/best case, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data worst/average/best case yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang worst/average/best case dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam besaran dan hubungan kunci pada worst/average/best case. Ruang subbab sebelumnya ("Mekanisme worst/average/best case langkah demi langkah") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan worst/average/best case") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme worst/average/best case langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, worst/average/best case kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan worst/average/best case", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Algoritma dan Struktur Data ditopang oleh pakem divide and conquer memecah lalu menggabungkan solusi; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil worst/average/best case sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada worst/average/best case rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam besaran dan hubungan kunci pada worst/average/best case. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem membuktikan kebenaran greedy adalah bagian tersulit, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>C. Teknik pengukuran yang terkait dengan worst/average/best case</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan worst/average/best case secara tepat dalam rangkaian besaran dan hubungan kunci pada worst/average/best case. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok worst/average/best case tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan worst/average/best case dalam besaran dan hubungan kunci pada worst/average/best case</li>
    <li>Kerangka: notasi Big-O adalah batas atas asimtotik pertumbuhan; dimensi hitung terkait: divide and conquer memecah lalu menggabungkan solusi</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: worst/average/best case dipahami mengikuti pakem kelompok Desain dan Analisis Algoritma — kompleksitas waktu dan ruang dianalisis terpisah. Unsur istilah yang menyusunnya (worst/average/best case) diurai lebih dulu, sebab kekeliruan pada besaran dan hubungan kunci pada worst/average/best case umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada worst/average/best case bertumpu pada pakem kelompok ini: membuktikan kebenaran greedy adalah bagian tersulit. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal worst/average/best case dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi besaran dan hubungan kunci pada worst/average/best case diambil kasus yang memuat worst/average/best case, lalu worst/average/best case dikerjakan mengikuti pakem greedy memilih optimum lokal di setiap tahap sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data worst/average/best case dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga worst/average/best case harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam besaran dan hubungan kunci pada worst/average/best case. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai worst/average/best case") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam worst/average/best case") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai worst/average/best case" sebagai bekal masuk; tanpa bekal itu, worst/average/best case kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam worst/average/best case", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Algoritma dan Struktur Data, subbab ini menempati simpul yang menghubungkan besaran dan hubungan kunci pada worst/average/best case dengan pakem pemrograman dinamis menyimpan hasil subproblem yang tak bebas; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada worst/average/best case, kekeliruan khas pembaca adalah tertukar antara worst/average/best case dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>D. Perbandingan dengan pendekatan lain dalam worst/average/best case</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan worst/average/best case secara tepat dalam rangkaian besaran dan hubungan kunci pada worst/average/best case. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil worst/average/best case dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam worst/average/best case dalam besaran dan hubungan kunci pada worst/average/best case</li>
    <li>Kerangka: greedy memilih optimum lokal di setiap tahap; dimensi hitung terkait: kompleksitas waktu dan ruang dianalisis terpisah</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti worst/average/best case sebagaimana dirumuskan pakem kelompok Desain dan Analisis Algoritma: greedy memilih optimum lokal di setiap tahap. Istilah penyusunnya — worst/average/best case — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam besaran dan hubungan kunci pada worst/average/best case. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur worst/average/best case diringkas oleh pakem kelompok berikut: divide and conquer memecah lalu menggabungkan solusi. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi worst/average/best case pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus worst/average/best case dari awal sampai akhir: rumusan soal, penerapan pakem membuktikan kebenaran greedy adalah bagian tersulit pada worst/average/best case, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data worst/average/best case yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang worst/average/best case dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini besaran dan hubungan kunci pada worst/average/best case dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan worst/average/best case") dan subbab berikutnya ("Sintesis sementara mengenai worst/average/best case") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan worst/average/best case" sebagai bekal masuk; tanpa bekal itu, worst/average/best case kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai worst/average/best case", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Algoritma dan Struktur Data ditopang oleh pakem notasi Big-O adalah batas atas asimtotik pertumbuhan; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil worst/average/best case sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>E. Sintesis sementara mengenai worst/average/best case</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan worst/average/best case secara tepat dalam rangkaian besaran dan hubungan kunci pada worst/average/best case. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai worst/average/best case — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai worst/average/best case dalam besaran dan hubungan kunci pada worst/average/best case</li>
    <li>Kerangka: divide and conquer memecah lalu menggabungkan solusi; kerangka kerja terkait: membuktikan kebenaran greedy adalah bagian tersulit</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah worst/average/best case, dibaca persis dalam pakem kelompok Desain dan Analisis Algoritma: membuktikan kebenaran greedy adalah bagian tersulit. Pembaca dikenalkan pada kosakata pokoknya — worst/average/best case — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di besaran dan hubungan kunci pada worst/average/best case, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: divide and conquer memecah lalu menggabungkan solusi. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks worst/average/best case.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada worst/average/best case, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang besaran dan hubungan kunci pada worst/average/best case yang memuat worst/average/best case: diketahui dan ditanyakan ditulis lebih dulu, pakem notasi Big-O adalah batas atas asimtotik pertumbuhan diterapkan pada worst/average/best case baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada worst/average/best case diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada worst/average/best case, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam besaran dan hubungan kunci pada worst/average/best case. Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam worst/average/best case") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Perbandingan dengan pendekatan lain dalam worst/average/best case" sebagai bekal masuk; tanpa bekal itu, worst/average/best case kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal besaran dan hubungan kunci pada worst/average/best case untuk dipakai pada bab berikutnya, "Batas keabsahan uraian tentang kompleksitas (Big-O, Omega, Theta". Pada peta cabang Algoritma dan Struktur Data, pokok ini bertumpu pada pakem pemrograman dinamis menyimpan hasil subproblem yang tak bebas dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 20: Batas keabsahan uraian tentang kompleksitas (Big-O, Omega, Theta</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Kompleksitas: Big-O, Omega, dan Theta" (Bidang Ilmu Komputer, cabang Algoritma dan Struktur Data, kelompok Desain dan Analisis Algoritma). Isi bab bergerak melalui bukti, data, dan contoh pendukung kompleksitas (Big-O, Omega, Theta; Batas keabsahan dan kegagalan model kompleksitas (Big-O, Omega, Theta; Salah tafsir yang lazim mengenai kompleksitas (Big-O, Omega, Theta; Teknik pengukuran yang terkait dengan kompleksitas (Big-O, Omega, Theta. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan batas keabsahan uraian tentang kompleksitas (Big-O, Omega, Theta sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Bukti, data, dan contoh pendukung kompleksitas (Big-O, Omega, Theta</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan kompleksitas (Big-O, Omega, Theta secara tepat dalam rangkaian batas keabsahan uraian tentang kompleksitas (Big-O, Omega, Theta. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai kompleksitas (Big-O — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam batas keabsahan uraian tentang kompleksitas (Big-O, Omega, Theta</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung kompleksitas (Big-O pada subbab ini</li>
    <li>Kerangka: notasi Big-O adalah batas atas asimtotik pertumbuhan; dimensi hitung terkait: pemrograman dinamis menyimpan hasil subproblem yang tak bebas</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti kompleksitas (Big-O, Omega, Theta sebagaimana dirumuskan pakem kelompok Desain dan Analisis Algoritma: notasi Big-O adalah batas atas asimtotik pertumbuhan. Istilah penyusunnya — kompleksitas (Big-O; omega; theta — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam batas keabsahan uraian tentang kompleksitas (Big-O, Omega, Theta. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur kompleksitas (Big-O, Omega, Theta diringkas oleh pakem kelompok berikut: kompleksitas waktu dan ruang dianalisis terpisah. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi kompleksitas (Big-O, Omega, Theta pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus kompleksitas (Big-O dari awal sampai akhir: rumusan soal, penerapan pakem greedy memilih optimum lokal di setiap tahap pada kompleksitas (Big-O, Omega, Theta, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data kompleksitas (Big-O yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang kompleksitas (Big-O, Omega, Theta dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam batas keabsahan uraian tentang kompleksitas (Big-O, Omega, Theta. Ruang subbab berikutnya ("Batas keabsahan dan kegagalan model kompleksitas (Big-O, Omega, Theta") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, kompleksitas (Big-O, Omega, Theta meletakkan bekal bagi seluruh rangkaian batas keabsahan uraian tentang kompleksitas (Big-O, Omega, Theta. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model kompleksitas (Big-O, Omega, Theta", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Algoritma dan Struktur Data ditopang oleh pakem divide and conquer memecah lalu menggabungkan solusi; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil kompleksitas (Big-O, Omega, Theta sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>B. Batas keabsahan dan kegagalan model kompleksitas (Big-O, Omega, Theta</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan kompleksitas (Big-O, Omega, Theta secara tepat dalam rangkaian batas keabsahan uraian tentang kompleksitas (Big-O, Omega, Theta. Pada akhir subbab, pembaca sanggup membedakan kompleksitas (Big-O dari omega dan memilih pendekatan yang tepat untuk masing-masing di dalam batas keabsahan uraian tentang kompleksitas (Big-O, Omega, Theta.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam batas keabsahan uraian tentang kompleksitas (Big-O, Omega, Theta</li>
    <li>Pokok kegagalan model kompleksitas (Big-O pada subbab ini</li>
    <li>Pokok omega pada subbab ini</li>
    <li>Kerangka: membuktikan kebenaran greedy adalah bagian tersulit; kerangka kerja terkait: kompleksitas waktu dan ruang dianalisis terpisah</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah kompleksitas (Big-O, Omega, Theta, dibaca persis dalam pakem kelompok Desain dan Analisis Algoritma: notasi Big-O adalah batas atas asimtotik pertumbuhan. Unsur istilah yang menyusunnya (kompleksitas (Big-O; omega; theta) diurai lebih dulu, sebab kekeliruan pada batas keabsahan uraian tentang kompleksitas (Big-O, Omega, Theta umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: kompleksitas waktu dan ruang dianalisis terpisah. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks kompleksitas (Big-O, Omega, Theta.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada kompleksitas (Big-O, Omega, Theta, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang batas keabsahan uraian tentang kompleksitas (Big-O, Omega, Theta yang memuat kompleksitas (Big-O: diketahui dan ditanyakan ditulis lebih dulu, pakem pemrograman dinamis menyimpan hasil subproblem yang tak bebas diterapkan pada kompleksitas (Big-O, Omega, Theta baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada kompleksitas (Big-O diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada kompleksitas (Big-O, Omega, Theta, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam batas keabsahan uraian tentang kompleksitas (Big-O, Omega, Theta. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung kompleksitas (Big-O, Omega, Theta") dan subbab berikutnya ("Salah tafsir yang lazim mengenai kompleksitas (Big-O, Omega, Theta") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung kompleksitas (Big-O, Omega, Theta" sebagai bekal masuk; tanpa bekal itu, kompleksitas (Big-O, Omega, Theta kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai kompleksitas (Big-O, Omega, Theta", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Algoritma dan Struktur Data, pokok ini bertumpu pada pakem greedy memilih optimum lokal di setiap tahap dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>C. Salah tafsir yang lazim mengenai kompleksitas (Big-O, Omega, Theta</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan kompleksitas (Big-O, Omega, Theta secara tepat dalam rangkaian batas keabsahan uraian tentang kompleksitas (Big-O, Omega, Theta. Pada akhir subbab, pembaca sanggup membedakan kompleksitas (Big-O dari omega dan memilih pendekatan yang tepat untuk masing-masing di dalam batas keabsahan uraian tentang kompleksitas (Big-O, Omega, Theta.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai kompleksitas (Big-O dalam batas keabsahan uraian tentang kompleksitas (Big-O, Omega, Theta</li>
    <li>Pokok omega pada subbab ini</li>
    <li>Pokok theta pada subbab ini</li>
    <li>Kerangka: pemrograman dinamis menyimpan hasil subproblem yang tak bebas; dimensi hitung terkait: kompleksitas waktu dan ruang dianalisis terpisah</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti kompleksitas (Big-O, Omega, Theta sebagaimana dirumuskan pakem kelompok Desain dan Analisis Algoritma: notasi Big-O adalah batas atas asimtotik pertumbuhan. Pembaca dikenalkan pada kosakata pokoknya — kompleksitas (Big-O; omega; theta — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di batas keabsahan uraian tentang kompleksitas (Big-O, Omega, Theta, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur kompleksitas (Big-O, Omega, Theta diringkas oleh pakem kelompok berikut: kompleksitas waktu dan ruang dianalisis terpisah. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi kompleksitas (Big-O, Omega, Theta pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus kompleksitas (Big-O dari awal sampai akhir: rumusan soal, penerapan pakem membuktikan kebenaran greedy adalah bagian tersulit pada kompleksitas (Big-O, Omega, Theta, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data kompleksitas (Big-O yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang kompleksitas (Big-O, Omega, Theta dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam batas keabsahan uraian tentang kompleksitas (Big-O, Omega, Theta. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model kompleksitas (Big-O, Omega, Theta") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan kompleksitas (Big-O, Omega, Theta") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model kompleksitas (Big-O, Omega, Theta" sebagai bekal masuk; tanpa bekal itu, kompleksitas (Big-O, Omega, Theta kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan kompleksitas (Big-O, Omega, Theta", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Algoritma dan Struktur Data ditopang oleh pakem divide and conquer memecah lalu menggabungkan solusi; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil kompleksitas (Big-O, Omega, Theta sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada kompleksitas (Big-O, Omega, Theta rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam batas keabsahan uraian tentang kompleksitas (Big-O, Omega, Theta. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem kompleksitas waktu dan ruang dianalisis terpisah, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>D. Teknik pengukuran yang terkait dengan kompleksitas (Big-O, Omega, Theta</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan kompleksitas (Big-O, Omega, Theta secara tepat dalam rangkaian batas keabsahan uraian tentang kompleksitas (Big-O, Omega, Theta. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai kompleksitas (Big-O — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan kompleksitas (Big-O dalam batas keabsahan uraian tentang kompleksitas (Big-O, Omega, Theta</li>
    <li>Pokok omega pada subbab ini</li>
    <li>Pokok theta pada subbab ini</li>
    <li>Kerangka: greedy memilih optimum lokal di setiap tahap; dimensi hitung terkait: membuktikan kebenaran greedy adalah bagian tersulit</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: kompleksitas (Big-O, Omega, Theta dipahami mengikuti pakem kelompok Desain dan Analisis Algoritma — notasi Big-O adalah batas atas asimtotik pertumbuhan. Pembaca dikenalkan pada kosakata pokoknya — kompleksitas (Big-O; omega; theta — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di batas keabsahan uraian tentang kompleksitas (Big-O, Omega, Theta, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada kompleksitas (Big-O, Omega, Theta bertumpu pada pakem kelompok ini: kompleksitas waktu dan ruang dianalisis terpisah. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal kompleksitas (Big-O, Omega, Theta dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi batas keabsahan uraian tentang kompleksitas (Big-O, Omega, Theta diambil kasus yang memuat kompleksitas (Big-O, lalu kompleksitas (Big-O, Omega, Theta dikerjakan mengikuti pakem greedy memilih optimum lokal di setiap tahap sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data kompleksitas (Big-O dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga kompleksitas (Big-O, Omega, Theta harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam batas keabsahan uraian tentang kompleksitas (Big-O, Omega, Theta. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai kompleksitas (Big-O, Omega, Theta") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam kompleksitas (Big-O, Omega, Theta") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai kompleksitas (Big-O, Omega, Theta" sebagai bekal masuk; tanpa bekal itu, kompleksitas (Big-O, Omega, Theta kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam kompleksitas (Big-O, Omega, Theta", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Algoritma dan Struktur Data, subbab ini menempati simpul yang menghubungkan batas keabsahan uraian tentang kompleksitas (Big-O, Omega, Theta dengan pakem membuktikan kebenaran greedy adalah bagian tersulit; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada kompleksitas (Big-O, Omega, Theta, kekeliruan khas pembaca adalah tertukar antara kompleksitas (Big-O dan omega, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>E. Perbandingan dengan pendekatan lain dalam kompleksitas (Big-O, Omega, Theta</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan kompleksitas (Big-O, Omega, Theta secara tepat dalam rangkaian batas keabsahan uraian tentang kompleksitas (Big-O, Omega, Theta. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil kompleksitas (Big-O dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam kompleksitas (Big-O dalam batas keabsahan uraian tentang kompleksitas (Big-O, Omega, Theta</li>
    <li>Pokok omega pada subbab ini</li>
    <li>Pokok theta pada subbab ini</li>
    <li>Kerangka: pemrograman dinamis menyimpan hasil subproblem yang tak bebas; dimensi hitung terkait: greedy memilih optimum lokal di setiap tahap</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: kompleksitas (Big-O, Omega, Theta dipahami mengikuti pakem kelompok Desain dan Analisis Algoritma — notasi Big-O adalah batas atas asimtotik pertumbuhan. Unsur istilah yang menyusunnya (kompleksitas (Big-O; omega; theta) diurai lebih dulu, sebab kekeliruan pada batas keabsahan uraian tentang kompleksitas (Big-O, Omega, Theta umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada kompleksitas (Big-O, Omega, Theta bertumpu pada pakem kelompok ini: kompleksitas waktu dan ruang dianalisis terpisah. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal kompleksitas (Big-O, Omega, Theta dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi batas keabsahan uraian tentang kompleksitas (Big-O, Omega, Theta diambil kasus yang memuat kompleksitas (Big-O, lalu kompleksitas (Big-O, Omega, Theta dikerjakan mengikuti pakem greedy memilih optimum lokal di setiap tahap sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data kompleksitas (Big-O dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga kompleksitas (Big-O, Omega, Theta harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam batas keabsahan uraian tentang kompleksitas (Big-O, Omega, Theta. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan kompleksitas (Big-O, Omega, Theta") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan kompleksitas (Big-O, Omega, Theta" sebagai bekal masuk; tanpa bekal itu, kompleksitas (Big-O, Omega, Theta kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal batas keabsahan uraian tentang kompleksitas (Big-O, Omega, Theta untuk dipakai pada bab berikutnya, "Kompleksitas (Big-O, Omega, Theta". Dalam susunan cabang Algoritma dan Struktur Data, subbab ini menempati simpul yang menghubungkan batas keabsahan uraian tentang kompleksitas (Big-O, Omega, Theta dengan pakem membuktikan kebenaran greedy adalah bagian tersulit; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 21: Kompleksitas (Big-O, Omega, Theta</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Kompleksitas: Big-O, Omega, dan Theta" (Bidang Ilmu Komputer, cabang Algoritma dan Struktur Data, kelompok Desain dan Analisis Algoritma). Isi bab bergerak melalui pengertian kompleksitas (Big-O, Omega, Theta dan kedudukannya dalam bab ini; Bukti, data, dan contoh pendukung kompleksitas (Big-O, Omega, Theta; Batas keabsahan dan kegagalan model kompleksitas (Big-O, Omega, Theta; Pertanyaan terbuka terkait kompleksitas (Big-O, Omega, Theta. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan kompleksitas (Big-O, Omega, Theta sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian kompleksitas (Big-O, Omega, Theta dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan kompleksitas (Big-O, Omega, Theta secara tepat dalam rangkaian kompleksitas (Big-O, Omega, Theta. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil kompleksitas (Big-O dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian kompleksitas (Big-O dalam kompleksitas (Big-O, Omega, Theta</li>
    <li>Pokok omega pada subbab ini</li>
    <li>Pokok theta pada subbab ini</li>
    <li>Kerangka: divide and conquer memecah lalu menggabungkan solusi; kerangka kerja terkait: notasi Big-O adalah batas atas asimtotik pertumbuhan</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti kompleksitas (Big-O, Omega, Theta sebagaimana dirumuskan pakem kelompok Desain dan Analisis Algoritma: kompleksitas waktu dan ruang dianalisis terpisah. Istilah penyusunnya — kompleksitas (Big-O; omega; theta — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam kompleksitas (Big-O, Omega, Theta. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur kompleksitas (Big-O, Omega, Theta diringkas oleh pakem kelompok berikut: notasi Big-O adalah batas atas asimtotik pertumbuhan. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi kompleksitas (Big-O, Omega, Theta pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus kompleksitas (Big-O dari awal sampai akhir: rumusan soal, penerapan pakem membuktikan kebenaran greedy adalah bagian tersulit pada kompleksitas (Big-O, Omega, Theta, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data kompleksitas (Big-O yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang kompleksitas (Big-O, Omega, Theta dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam kompleksitas (Big-O, Omega, Theta. Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung kompleksitas (Big-O, Omega, Theta") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, kompleksitas (Big-O, Omega, Theta meletakkan bekal bagi seluruh rangkaian kompleksitas (Big-O, Omega, Theta. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung kompleksitas (Big-O, Omega, Theta", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Algoritma dan Struktur Data ditopang oleh pakem pemrograman dinamis menyimpan hasil subproblem yang tak bebas; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil kompleksitas (Big-O, Omega, Theta sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung kompleksitas (Big-O, Omega, Theta</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan kompleksitas (Big-O, Omega, Theta secara tepat dalam rangkaian kompleksitas (Big-O, Omega, Theta. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai kompleksitas (Big-O — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam kompleksitas (Big-O, Omega, Theta</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung kompleksitas (Big-O pada subbab ini</li>
    <li>Kerangka: pemrograman dinamis menyimpan hasil subproblem yang tak bebas; kerangka kerja terkait: greedy memilih optimum lokal di setiap tahap</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah kompleksitas (Big-O, Omega, Theta, dibaca persis dalam pakem kelompok Desain dan Analisis Algoritma: notasi Big-O adalah batas atas asimtotik pertumbuhan. Pembaca dikenalkan pada kosakata pokoknya — kompleksitas (Big-O; omega; theta — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di kompleksitas (Big-O, Omega, Theta, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: kompleksitas waktu dan ruang dianalisis terpisah. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks kompleksitas (Big-O, Omega, Theta.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada kompleksitas (Big-O, Omega, Theta, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang kompleksitas (Big-O, Omega, Theta yang memuat kompleksitas (Big-O: diketahui dan ditanyakan ditulis lebih dulu, pakem divide and conquer memecah lalu menggabungkan solusi diterapkan pada kompleksitas (Big-O, Omega, Theta baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada kompleksitas (Big-O diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada kompleksitas (Big-O, Omega, Theta, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam kompleksitas (Big-O, Omega, Theta. Ruang subbab sebelumnya ("Pengertian kompleksitas (Big-O, Omega, Theta dan kedudukannya dalam bab ini") dan subbab berikutnya ("Batas keabsahan dan kegagalan model kompleksitas (Big-O, Omega, Theta") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian kompleksitas (Big-O, Omega, Theta dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, kompleksitas (Big-O, Omega, Theta kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model kompleksitas (Big-O, Omega, Theta", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Algoritma dan Struktur Data, pokok ini bertumpu pada pakem greedy memilih optimum lokal di setiap tahap dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>C. Batas keabsahan dan kegagalan model kompleksitas (Big-O, Omega, Theta</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan kompleksitas (Big-O, Omega, Theta secara tepat dalam rangkaian kompleksitas (Big-O, Omega, Theta. Pada akhir subbab, pembaca sanggup membedakan kompleksitas (Big-O dari omega dan memilih pendekatan yang tepat untuk masing-masing di dalam kompleksitas (Big-O, Omega, Theta.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam kompleksitas (Big-O, Omega, Theta</li>
    <li>Pokok kegagalan model kompleksitas (Big-O pada subbab ini</li>
    <li>Pokok omega pada subbab ini</li>
    <li>Kerangka: pemrograman dinamis menyimpan hasil subproblem yang tak bebas; dimensi hitung terkait: divide and conquer memecah lalu menggabungkan solusi</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti kompleksitas (Big-O, Omega, Theta sebagaimana dirumuskan pakem kelompok Desain dan Analisis Algoritma: notasi Big-O adalah batas atas asimtotik pertumbuhan. Istilah penyusunnya — kompleksitas (Big-O; omega; theta — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam kompleksitas (Big-O, Omega, Theta. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur kompleksitas (Big-O, Omega, Theta diringkas oleh pakem kelompok berikut: kompleksitas waktu dan ruang dianalisis terpisah. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi kompleksitas (Big-O, Omega, Theta pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus kompleksitas (Big-O dari awal sampai akhir: rumusan soal, penerapan pakem divide and conquer memecah lalu menggabungkan solusi pada kompleksitas (Big-O, Omega, Theta, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data kompleksitas (Big-O yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang kompleksitas (Big-O, Omega, Theta dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam kompleksitas (Big-O, Omega, Theta. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung kompleksitas (Big-O, Omega, Theta") dan subbab berikutnya ("Pertanyaan terbuka terkait kompleksitas (Big-O, Omega, Theta") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung kompleksitas (Big-O, Omega, Theta" sebagai bekal masuk; tanpa bekal itu, kompleksitas (Big-O, Omega, Theta kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait kompleksitas (Big-O, Omega, Theta", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Algoritma dan Struktur Data ditopang oleh pakem membuktikan kebenaran greedy adalah bagian tersulit; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil kompleksitas (Big-O, Omega, Theta sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>D. Pertanyaan terbuka terkait kompleksitas (Big-O, Omega, Theta</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan kompleksitas (Big-O, Omega, Theta secara tepat dalam rangkaian kompleksitas (Big-O, Omega, Theta. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai kompleksitas (Big-O — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait kompleksitas (Big-O dalam kompleksitas (Big-O, Omega, Theta</li>
    <li>Pokok omega pada subbab ini</li>
    <li>Pokok theta pada subbab ini</li>
    <li>Kerangka: membuktikan kebenaran greedy adalah bagian tersulit; kerangka kerja terkait: notasi Big-O adalah batas atas asimtotik pertumbuhan</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: kompleksitas (Big-O, Omega, Theta dipahami mengikuti pakem kelompok Desain dan Analisis Algoritma — notasi Big-O adalah batas atas asimtotik pertumbuhan. Istilah penyusunnya — kompleksitas (Big-O; omega; theta — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam kompleksitas (Big-O, Omega, Theta. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada kompleksitas (Big-O, Omega, Theta bertumpu pada pakem kelompok ini: kompleksitas waktu dan ruang dianalisis terpisah. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal kompleksitas (Big-O, Omega, Theta dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi kompleksitas (Big-O, Omega, Theta diambil kasus yang memuat kompleksitas (Big-O, lalu kompleksitas (Big-O, Omega, Theta dikerjakan mengikuti pakem divide and conquer memecah lalu menggabungkan solusi sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data kompleksitas (Big-O dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga kompleksitas (Big-O, Omega, Theta harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini kompleksitas (Big-O, Omega, Theta dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model kompleksitas (Big-O, Omega, Theta") dan subbab berikutnya ("Sejarah singkat pemahaman tentang kompleksitas (Big-O, Omega, Theta") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model kompleksitas (Big-O, Omega, Theta" sebagai bekal masuk; tanpa bekal itu, kompleksitas (Big-O, Omega, Theta kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang kompleksitas (Big-O, Omega, Theta", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Algoritma dan Struktur Data, subbab ini menempati simpul yang menghubungkan kompleksitas (Big-O, Omega, Theta dengan pakem pemrograman dinamis menyimpan hasil subproblem yang tak bebas; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>E. Sejarah singkat pemahaman tentang kompleksitas (Big-O, Omega, Theta</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan kompleksitas (Big-O, Omega, Theta secara tepat dalam rangkaian kompleksitas (Big-O, Omega, Theta. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil kompleksitas (Big-O dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang kompleksitas (Big-O dalam kompleksitas (Big-O, Omega, Theta</li>
    <li>Pokok omega pada subbab ini</li>
    <li>Pokok theta pada subbab ini</li>
    <li>Kerangka: divide and conquer memecah lalu menggabungkan solusi; kerangka kerja terkait: greedy memilih optimum lokal di setiap tahap</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: kompleksitas (Big-O, Omega, Theta dipahami mengikuti pakem kelompok Desain dan Analisis Algoritma — kompleksitas waktu dan ruang dianalisis terpisah. Istilah penyusunnya — kompleksitas (Big-O; omega; theta — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam kompleksitas (Big-O, Omega, Theta. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada kompleksitas (Big-O, Omega, Theta bertumpu pada pakem kelompok ini: notasi Big-O adalah batas atas asimtotik pertumbuhan. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal kompleksitas (Big-O, Omega, Theta dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi kompleksitas (Big-O, Omega, Theta diambil kasus yang memuat kompleksitas (Big-O, lalu kompleksitas (Big-O, Omega, Theta dikerjakan mengikuti pakem divide and conquer memecah lalu menggabungkan solusi sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data kompleksitas (Big-O dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga kompleksitas (Big-O, Omega, Theta harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam kompleksitas (Big-O, Omega, Theta. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait kompleksitas (Big-O, Omega, Theta") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan kompleksitas (Big-O, Omega, Theta") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait kompleksitas (Big-O, Omega, Theta" sebagai bekal masuk; tanpa bekal itu, kompleksitas (Big-O, Omega, Theta kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan kompleksitas (Big-O, Omega, Theta", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Algoritma dan Struktur Data, subbab ini menempati simpul yang menghubungkan kompleksitas (Big-O, Omega, Theta dengan pakem membuktikan kebenaran greedy adalah bagian tersulit; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>F. Teknik pengukuran yang terkait dengan kompleksitas (Big-O, Omega, Theta</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan kompleksitas (Big-O, Omega, Theta secara tepat dalam rangkaian kompleksitas (Big-O, Omega, Theta. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok kompleksitas (Big-O tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan kompleksitas (Big-O dalam kompleksitas (Big-O, Omega, Theta</li>
    <li>Pokok omega pada subbab ini</li>
    <li>Pokok theta pada subbab ini</li>
    <li>Kerangka: divide and conquer memecah lalu menggabungkan solusi; dimensi hitung terkait: pemrograman dinamis menyimpan hasil subproblem yang tak bebas</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah kompleksitas (Big-O, Omega, Theta, dibaca persis dalam pakem kelompok Desain dan Analisis Algoritma: kompleksitas waktu dan ruang dianalisis terpisah. Pembaca dikenalkan pada kosakata pokoknya — kompleksitas (Big-O; omega; theta — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di kompleksitas (Big-O, Omega, Theta, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: notasi Big-O adalah batas atas asimtotik pertumbuhan. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks kompleksitas (Big-O, Omega, Theta.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada kompleksitas (Big-O, Omega, Theta, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang kompleksitas (Big-O, Omega, Theta yang memuat kompleksitas (Big-O: diketahui dan ditanyakan ditulis lebih dulu, pakem pemrograman dinamis menyimpan hasil subproblem yang tak bebas diterapkan pada kompleksitas (Big-O, Omega, Theta baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada kompleksitas (Big-O diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada kompleksitas (Big-O, Omega, Theta, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam kompleksitas (Big-O, Omega, Theta. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang kompleksitas (Big-O, Omega, Theta") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam kompleksitas (Big-O, Omega, Theta") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang kompleksitas (Big-O, Omega, Theta" sebagai bekal masuk; tanpa bekal itu, kompleksitas (Big-O, Omega, Theta kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam kompleksitas (Big-O, Omega, Theta", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Algoritma dan Struktur Data, pokok ini bertumpu pada pakem divide and conquer memecah lalu menggabungkan solusi dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada kompleksitas (Big-O, Omega, Theta ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (notasi Big-O adalah batas atas asimtotik pertumbuhan); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>G. Perbandingan dengan pendekatan lain dalam kompleksitas (Big-O, Omega, Theta</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan kompleksitas (Big-O, Omega, Theta secara tepat dalam rangkaian kompleksitas (Big-O, Omega, Theta. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil kompleksitas (Big-O dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam kompleksitas (Big-O dalam kompleksitas (Big-O, Omega, Theta</li>
    <li>Pokok omega pada subbab ini</li>
    <li>Pokok theta pada subbab ini</li>
    <li>Kerangka: kompleksitas waktu dan ruang dianalisis terpisah; kerangka kerja terkait: pemrograman dinamis menyimpan hasil subproblem yang tak bebas</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti kompleksitas (Big-O, Omega, Theta sebagaimana dirumuskan pakem kelompok Desain dan Analisis Algoritma: notasi Big-O adalah batas atas asimtotik pertumbuhan. Pembaca dikenalkan pada kosakata pokoknya — kompleksitas (Big-O; omega; theta — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di kompleksitas (Big-O, Omega, Theta, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur kompleksitas (Big-O, Omega, Theta diringkas oleh pakem kelompok berikut: kompleksitas waktu dan ruang dianalisis terpisah. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi kompleksitas (Big-O, Omega, Theta pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus kompleksitas (Big-O dari awal sampai akhir: rumusan soal, penerapan pakem greedy memilih optimum lokal di setiap tahap pada kompleksitas (Big-O, Omega, Theta, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data kompleksitas (Big-O yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang kompleksitas (Big-O, Omega, Theta dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam kompleksitas (Big-O, Omega, Theta. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan kompleksitas (Big-O, Omega, Theta") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan kompleksitas (Big-O, Omega, Theta" sebagai bekal masuk; tanpa bekal itu, kompleksitas (Big-O, Omega, Theta kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal kompleksitas (Big-O, Omega, Theta untuk dipakai pada bab berikutnya, "Perbandingan pendekatan dalam memahami waktu vs ruang". Kedudukan subbab ini pada cabang Algoritma dan Struktur Data ditopang oleh pakem divide and conquer memecah lalu menggabungkan solusi; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil kompleksitas (Big-O, Omega, Theta sebagai bahan mentahnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 22: Perbandingan pendekatan dalam memahami waktu vs ruang</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Kompleksitas: Big-O, Omega, dan Theta" (Bidang Ilmu Komputer, cabang Algoritma dan Struktur Data, kelompok Desain dan Analisis Algoritma). Isi bab bergerak melalui bukti, data, dan contoh pendukung waktu vs ruang; Batas keabsahan dan kegagalan model waktu vs ruang; Salah tafsir yang lazim mengenai waktu vs ruang; Pertanyaan terbuka terkait waktu vs ruang. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan perbandingan pendekatan dalam memahami waktu vs ruang sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Bukti, data, dan contoh pendukung waktu vs ruang</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan waktu vs ruang secara tepat dalam rangkaian perbandingan pendekatan dalam memahami waktu vs ruang. Pada akhir subbab, pembaca sanggup membedakan waktu vs ruang dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam perbandingan pendekatan dalam memahami waktu vs ruang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam perbandingan pendekatan dalam memahami waktu vs ruang</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung waktu vs ruang pada subbab ini</li>
    <li>Kerangka: greedy memilih optimum lokal di setiap tahap; kerangka kerja terkait: membuktikan kebenaran greedy adalah bagian tersulit</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti waktu vs ruang sebagaimana dirumuskan pakem kelompok Desain dan Analisis Algoritma: kompleksitas waktu dan ruang dianalisis terpisah. Istilah penyusunnya — waktu vs ruang — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam perbandingan pendekatan dalam memahami waktu vs ruang. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur waktu vs ruang diringkas oleh pakem kelompok berikut: notasi Big-O adalah batas atas asimtotik pertumbuhan. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi waktu vs ruang pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus waktu vs ruang dari awal sampai akhir: rumusan soal, penerapan pakem greedy memilih optimum lokal di setiap tahap pada waktu vs ruang, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data waktu vs ruang yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang waktu vs ruang dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam perbandingan pendekatan dalam memahami waktu vs ruang. Ruang subbab berikutnya ("Batas keabsahan dan kegagalan model waktu vs ruang") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, waktu vs ruang meletakkan bekal bagi seluruh rangkaian perbandingan pendekatan dalam memahami waktu vs ruang. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model waktu vs ruang", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Algoritma dan Struktur Data ditopang oleh pakem divide and conquer memecah lalu menggabungkan solusi; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil waktu vs ruang sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>B. Batas keabsahan dan kegagalan model waktu vs ruang</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan waktu vs ruang secara tepat dalam rangkaian perbandingan pendekatan dalam memahami waktu vs ruang. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai waktu vs ruang — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam perbandingan pendekatan dalam memahami waktu vs ruang</li>
    <li>Pokok kegagalan model waktu vs ruang pada subbab ini</li>
    <li>Kerangka: divide and conquer memecah lalu menggabungkan solusi; dimensi hitung terkait: kompleksitas waktu dan ruang dianalisis terpisah</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti waktu vs ruang sebagaimana dirumuskan pakem kelompok Desain dan Analisis Algoritma: kompleksitas waktu dan ruang dianalisis terpisah. Unsur istilah yang menyusunnya (waktu vs ruang) diurai lebih dulu, sebab kekeliruan pada perbandingan pendekatan dalam memahami waktu vs ruang umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur waktu vs ruang diringkas oleh pakem kelompok berikut: divide and conquer memecah lalu menggabungkan solusi. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi waktu vs ruang pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus waktu vs ruang dari awal sampai akhir: rumusan soal, penerapan pakem pemrograman dinamis menyimpan hasil subproblem yang tak bebas pada waktu vs ruang, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data waktu vs ruang yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang waktu vs ruang dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam perbandingan pendekatan dalam memahami waktu vs ruang. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung waktu vs ruang") dan subbab berikutnya ("Salah tafsir yang lazim mengenai waktu vs ruang") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung waktu vs ruang" sebagai bekal masuk; tanpa bekal itu, waktu vs ruang kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai waktu vs ruang", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Algoritma dan Struktur Data ditopang oleh pakem notasi Big-O adalah batas atas asimtotik pertumbuhan; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil waktu vs ruang sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>C. Salah tafsir yang lazim mengenai waktu vs ruang</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan waktu vs ruang secara tepat dalam rangkaian perbandingan pendekatan dalam memahami waktu vs ruang. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok waktu vs ruang tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai waktu vs ruang dalam perbandingan pendekatan dalam memahami waktu vs ruang</li>
    <li>Kerangka: greedy memilih optimum lokal di setiap tahap; kerangka kerja terkait: membuktikan kebenaran greedy adalah bagian tersulit</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: waktu vs ruang dipahami mengikuti pakem kelompok Desain dan Analisis Algoritma — kompleksitas waktu dan ruang dianalisis terpisah. Unsur istilah yang menyusunnya (waktu vs ruang) diurai lebih dulu, sebab kekeliruan pada perbandingan pendekatan dalam memahami waktu vs ruang umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada waktu vs ruang bertumpu pada pakem kelompok ini: greedy memilih optimum lokal di setiap tahap. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal waktu vs ruang dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi perbandingan pendekatan dalam memahami waktu vs ruang diambil kasus yang memuat waktu vs ruang, lalu waktu vs ruang dikerjakan mengikuti pakem pemrograman dinamis menyimpan hasil subproblem yang tak bebas sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data waktu vs ruang dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga waktu vs ruang harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini perbandingan pendekatan dalam memahami waktu vs ruang dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model waktu vs ruang") dan subbab berikutnya ("Pertanyaan terbuka terkait waktu vs ruang") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model waktu vs ruang" sebagai bekal masuk; tanpa bekal itu, waktu vs ruang kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait waktu vs ruang", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Algoritma dan Struktur Data, subbab ini menempati simpul yang menghubungkan perbandingan pendekatan dalam memahami waktu vs ruang dengan pakem notasi Big-O adalah batas atas asimtotik pertumbuhan; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada waktu vs ruang, kekeliruan khas pembaca adalah tertukar antara waktu vs ruang dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>D. Pertanyaan terbuka terkait waktu vs ruang</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan waktu vs ruang secara tepat dalam rangkaian perbandingan pendekatan dalam memahami waktu vs ruang. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok waktu vs ruang tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait waktu vs ruang dalam perbandingan pendekatan dalam memahami waktu vs ruang</li>
    <li>Kerangka: pemrograman dinamis menyimpan hasil subproblem yang tak bebas; kerangka kerja terkait: divide and conquer memecah lalu menggabungkan solusi</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti waktu vs ruang sebagaimana dirumuskan pakem kelompok Desain dan Analisis Algoritma: kompleksitas waktu dan ruang dianalisis terpisah. Pembaca dikenalkan pada kosakata pokoknya — waktu vs ruang — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di perbandingan pendekatan dalam memahami waktu vs ruang, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur waktu vs ruang diringkas oleh pakem kelompok berikut: greedy memilih optimum lokal di setiap tahap. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi waktu vs ruang pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus waktu vs ruang dari awal sampai akhir: rumusan soal, penerapan pakem divide and conquer memecah lalu menggabungkan solusi pada waktu vs ruang, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data waktu vs ruang yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang waktu vs ruang dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam perbandingan pendekatan dalam memahami waktu vs ruang. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai waktu vs ruang") dan subbab berikutnya ("Sejarah singkat pemahaman tentang waktu vs ruang") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai waktu vs ruang" sebagai bekal masuk; tanpa bekal itu, waktu vs ruang kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang waktu vs ruang", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Algoritma dan Struktur Data ditopang oleh pakem pemrograman dinamis menyimpan hasil subproblem yang tak bebas; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil waktu vs ruang sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>E. Sejarah singkat pemahaman tentang waktu vs ruang</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan waktu vs ruang secara tepat dalam rangkaian perbandingan pendekatan dalam memahami waktu vs ruang. Pada akhir subbab, pembaca sanggup membedakan waktu vs ruang dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam perbandingan pendekatan dalam memahami waktu vs ruang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang waktu vs ruang dalam perbandingan pendekatan dalam memahami waktu vs ruang</li>
    <li>Kerangka: membuktikan kebenaran greedy adalah bagian tersulit; dimensi hitung terkait: greedy memilih optimum lokal di setiap tahap</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti waktu vs ruang sebagaimana dirumuskan pakem kelompok Desain dan Analisis Algoritma: kompleksitas waktu dan ruang dianalisis terpisah. Unsur istilah yang menyusunnya (waktu vs ruang) diurai lebih dulu, sebab kekeliruan pada perbandingan pendekatan dalam memahami waktu vs ruang umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur waktu vs ruang diringkas oleh pakem kelompok berikut: divide and conquer memecah lalu menggabungkan solusi. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi waktu vs ruang pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus waktu vs ruang dari awal sampai akhir: rumusan soal, penerapan pakem pemrograman dinamis menyimpan hasil subproblem yang tak bebas pada waktu vs ruang, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data waktu vs ruang yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang waktu vs ruang dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini perbandingan pendekatan dalam memahami waktu vs ruang dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait waktu vs ruang") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam waktu vs ruang") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait waktu vs ruang" sebagai bekal masuk; tanpa bekal itu, waktu vs ruang kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam waktu vs ruang", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Algoritma dan Struktur Data ditopang oleh pakem notasi Big-O adalah batas atas asimtotik pertumbuhan; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil waktu vs ruang sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>F. Perbandingan dengan pendekatan lain dalam waktu vs ruang</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan waktu vs ruang secara tepat dalam rangkaian perbandingan pendekatan dalam memahami waktu vs ruang. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil waktu vs ruang dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam waktu vs ruang dalam perbandingan pendekatan dalam memahami waktu vs ruang</li>
    <li>Kerangka: divide and conquer memecah lalu menggabungkan solusi; dimensi hitung terkait: kompleksitas waktu dan ruang dianalisis terpisah</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah waktu vs ruang, dibaca persis dalam pakem kelompok Desain dan Analisis Algoritma: kompleksitas waktu dan ruang dianalisis terpisah. Unsur istilah yang menyusunnya (waktu vs ruang) diurai lebih dulu, sebab kekeliruan pada perbandingan pendekatan dalam memahami waktu vs ruang umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: pemrograman dinamis menyimpan hasil subproblem yang tak bebas. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks waktu vs ruang.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada waktu vs ruang, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang perbandingan pendekatan dalam memahami waktu vs ruang yang memuat waktu vs ruang: diketahui dan ditanyakan ditulis lebih dulu, pakem greedy memilih optimum lokal di setiap tahap diterapkan pada waktu vs ruang baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada waktu vs ruang diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada waktu vs ruang, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam perbandingan pendekatan dalam memahami waktu vs ruang. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang waktu vs ruang") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang waktu vs ruang" sebagai bekal masuk; tanpa bekal itu, waktu vs ruang kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal perbandingan pendekatan dalam memahami waktu vs ruang untuk dipakai pada bab berikutnya, "Sintesis dan pertanyaan terbuka: kompleksitas: Big-O, Omega, dan Theta". Pada peta cabang Algoritma dan Struktur Data, pokok ini bertumpu pada pakem divide and conquer memecah lalu menggabungkan solusi dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 23: Sintesis dan pertanyaan terbuka: kompleksitas: Big-O, Omega, dan Theta</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Kompleksitas: Big-O, Omega, dan Theta" (Bidang Ilmu Komputer, cabang Algoritma dan Struktur Data, kelompok Desain dan Analisis Algoritma). Isi bab bergerak melalui pengertian sintesis dan pertanyaan terbuka buku ini dan kedudukannya dalam bab ini; Bukti, data, dan contoh pendukung sintesis dan pertanyaan terbuka buku ini; Penerapan sintesis dan pertanyaan terbuka buku ini pada kasus nyata; Batas keabsahan dan kegagalan model sintesis dan pertanyaan terbuka buku ini. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan sintesis dan pertanyaan terbuka: kompleksitas: Big-O, Omega, dan Theta sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian sintesis dan pertanyaan terbuka buku ini dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: kompleksitas: Big-O, Omega, dan Theta. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok sintesis tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian sintesis dalam sintesis dan pertanyaan terbuka: kompleksitas: Big-O, Omega, dan Theta</li>
    <li>Pokok pertanyaan terbuka buku ini pada subbab ini</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: pemrograman dinamis menyimpan hasil subproblem yang tak bebas; dimensi hitung terkait: notasi Big-O adalah batas atas asimtotik pertumbuhan</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah sintesis dan pertanyaan terbuka buku ini, dibaca persis dalam pakem kelompok Desain dan Analisis Algoritma: kompleksitas waktu dan ruang dianalisis terpisah. Pembaca dikenalkan pada kosakata pokoknya — sintesis; pertanyaan terbuka buku ini — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di sintesis dan pertanyaan terbuka: kompleksitas: Big-O, Omega, dan Theta, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: notasi Big-O adalah batas atas asimtotik pertumbuhan. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks sintesis dan pertanyaan terbuka buku ini.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada sintesis dan pertanyaan terbuka buku ini, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang sintesis dan pertanyaan terbuka: kompleksitas: Big-O, Omega, dan Theta yang memuat sintesis: diketahui dan ditanyakan ditulis lebih dulu, pakem divide and conquer memecah lalu menggabungkan solusi diterapkan pada sintesis dan pertanyaan terbuka buku ini baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada sintesis diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada sintesis dan pertanyaan terbuka buku ini, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini sintesis dan pertanyaan terbuka: kompleksitas: Big-O, Omega, dan Theta dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, sintesis dan pertanyaan terbuka buku ini meletakkan bekal bagi seluruh rangkaian sintesis dan pertanyaan terbuka: kompleksitas: Big-O, Omega, dan Theta. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung sintesis dan pertanyaan terbuka buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Algoritma dan Struktur Data, pokok ini bertumpu pada pakem greedy memilih optimum lokal di setiap tahap dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung sintesis dan pertanyaan terbuka buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: kompleksitas: Big-O, Omega, dan Theta. Pada akhir subbab, pembaca sanggup membedakan sintesis dari pertanyaan terbuka buku ini dan memilih pendekatan yang tepat untuk masing-masing di dalam sintesis dan pertanyaan terbuka: kompleksitas: Big-O, Omega, dan Theta.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam sintesis dan pertanyaan terbuka: kompleksitas: Big-O, Omega, dan Theta</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung sintesis pada subbab ini</li>
    <li>Kerangka: membuktikan kebenaran greedy adalah bagian tersulit; kerangka kerja terkait: notasi Big-O adalah batas atas asimtotik pertumbuhan</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah sintesis dan pertanyaan terbuka buku ini, dibaca persis dalam pakem kelompok Desain dan Analisis Algoritma: notasi Big-O adalah batas atas asimtotik pertumbuhan. Istilah penyusunnya — sintesis; pertanyaan terbuka buku ini — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam sintesis dan pertanyaan terbuka: kompleksitas: Big-O, Omega, dan Theta. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: kompleksitas waktu dan ruang dianalisis terpisah. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks sintesis dan pertanyaan terbuka buku ini.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada sintesis dan pertanyaan terbuka buku ini, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang sintesis dan pertanyaan terbuka: kompleksitas: Big-O, Omega, dan Theta yang memuat sintesis: diketahui dan ditanyakan ditulis lebih dulu, pakem membuktikan kebenaran greedy adalah bagian tersulit diterapkan pada sintesis dan pertanyaan terbuka buku ini baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada sintesis diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada sintesis dan pertanyaan terbuka buku ini, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam sintesis dan pertanyaan terbuka: kompleksitas: Big-O, Omega, dan Theta. Ruang subbab sebelumnya ("Pengertian sintesis dan pertanyaan terbuka buku ini dan kedudukannya dalam bab ini") dan subbab berikutnya ("Penerapan sintesis dan pertanyaan terbuka buku ini pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian sintesis dan pertanyaan terbuka buku ini dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, sintesis dan pertanyaan terbuka buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan sintesis dan pertanyaan terbuka buku ini pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Algoritma dan Struktur Data, pokok ini bertumpu pada pakem greedy memilih optimum lokal di setiap tahap dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>C. Penerapan sintesis dan pertanyaan terbuka buku ini pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: kompleksitas: Big-O, Omega, dan Theta. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai sintesis — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan sintesis dalam sintesis dan pertanyaan terbuka: kompleksitas: Big-O, Omega, dan Theta</li>
    <li>Pokok pertanyaan terbuka buku ini pada kasus nyata pada subbab ini</li>
    <li>Kerangka: pemrograman dinamis menyimpan hasil subproblem yang tak bebas; dimensi hitung terkait: divide and conquer memecah lalu menggabungkan solusi</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah sintesis dan pertanyaan terbuka buku ini, dibaca persis dalam pakem kelompok Desain dan Analisis Algoritma: notasi Big-O adalah batas atas asimtotik pertumbuhan. Pembaca dikenalkan pada kosakata pokoknya — sintesis; pertanyaan terbuka buku ini — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di sintesis dan pertanyaan terbuka: kompleksitas: Big-O, Omega, dan Theta, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: kompleksitas waktu dan ruang dianalisis terpisah. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks sintesis dan pertanyaan terbuka buku ini.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada sintesis dan pertanyaan terbuka buku ini, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang sintesis dan pertanyaan terbuka: kompleksitas: Big-O, Omega, dan Theta yang memuat sintesis: diketahui dan ditanyakan ditulis lebih dulu, pakem greedy memilih optimum lokal di setiap tahap diterapkan pada sintesis dan pertanyaan terbuka buku ini baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada sintesis diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada sintesis dan pertanyaan terbuka buku ini, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini sintesis dan pertanyaan terbuka: kompleksitas: Big-O, Omega, dan Theta dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung sintesis dan pertanyaan terbuka buku ini") dan subbab berikutnya ("Batas keabsahan dan kegagalan model sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung sintesis dan pertanyaan terbuka buku ini" sebagai bekal masuk; tanpa bekal itu, sintesis dan pertanyaan terbuka buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model sintesis dan pertanyaan terbuka buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Algoritma dan Struktur Data, pokok ini bertumpu pada pakem divide and conquer memecah lalu menggabungkan solusi dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada sintesis dan pertanyaan terbuka buku ini ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (kompleksitas waktu dan ruang dianalisis terpisah); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>D. Batas keabsahan dan kegagalan model sintesis dan pertanyaan terbuka buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: kompleksitas: Big-O, Omega, dan Theta. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai sintesis — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam sintesis dan pertanyaan terbuka: kompleksitas: Big-O, Omega, dan Theta</li>
    <li>Pokok kegagalan model sintesis pada subbab ini</li>
    <li>Pokok pertanyaan terbuka buku ini pada subbab ini</li>
    <li>Kerangka: divide and conquer memecah lalu menggabungkan solusi; dimensi hitung terkait: notasi Big-O adalah batas atas asimtotik pertumbuhan</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti sintesis dan pertanyaan terbuka buku ini sebagaimana dirumuskan pakem kelompok Desain dan Analisis Algoritma: kompleksitas waktu dan ruang dianalisis terpisah. Istilah penyusunnya — sintesis; pertanyaan terbuka buku ini — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam sintesis dan pertanyaan terbuka: kompleksitas: Big-O, Omega, dan Theta. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur sintesis dan pertanyaan terbuka buku ini diringkas oleh pakem kelompok berikut: notasi Big-O adalah batas atas asimtotik pertumbuhan. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi sintesis dan pertanyaan terbuka buku ini pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus sintesis dari awal sampai akhir: rumusan soal, penerapan pakem divide and conquer memecah lalu menggabungkan solusi pada sintesis dan pertanyaan terbuka buku ini, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data sintesis yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang sintesis dan pertanyaan terbuka buku ini dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam sintesis dan pertanyaan terbuka: kompleksitas: Big-O, Omega, dan Theta. Ruang subbab sebelumnya ("Penerapan sintesis dan pertanyaan terbuka buku ini pada kasus nyata") dan subbab berikutnya ("Salah tafsir yang lazim mengenai sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan sintesis dan pertanyaan terbuka buku ini pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, sintesis dan pertanyaan terbuka buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai sintesis dan pertanyaan terbuka buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Algoritma dan Struktur Data ditopang oleh pakem greedy memilih optimum lokal di setiap tahap; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil sintesis dan pertanyaan terbuka buku ini sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>E. Salah tafsir yang lazim mengenai sintesis dan pertanyaan terbuka buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: kompleksitas: Big-O, Omega, dan Theta. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil sintesis dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai sintesis dalam sintesis dan pertanyaan terbuka: kompleksitas: Big-O, Omega, dan Theta</li>
    <li>Pokok pertanyaan terbuka buku ini pada subbab ini</li>
    <li>Kerangka: greedy memilih optimum lokal di setiap tahap; kerangka kerja terkait: pemrograman dinamis menyimpan hasil subproblem yang tak bebas</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: sintesis dan pertanyaan terbuka buku ini dipahami mengikuti pakem kelompok Desain dan Analisis Algoritma — kompleksitas waktu dan ruang dianalisis terpisah. Unsur istilah yang menyusunnya (sintesis; pertanyaan terbuka buku ini) diurai lebih dulu, sebab kekeliruan pada sintesis dan pertanyaan terbuka: kompleksitas: Big-O, Omega, dan Theta umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada sintesis dan pertanyaan terbuka buku ini bertumpu pada pakem kelompok ini: notasi Big-O adalah batas atas asimtotik pertumbuhan. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal sintesis dan pertanyaan terbuka buku ini dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi sintesis dan pertanyaan terbuka: kompleksitas: Big-O, Omega, dan Theta diambil kasus yang memuat sintesis, lalu sintesis dan pertanyaan terbuka buku ini dikerjakan mengikuti pakem divide and conquer memecah lalu menggabungkan solusi sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data sintesis dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga sintesis dan pertanyaan terbuka buku ini harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam sintesis dan pertanyaan terbuka: kompleksitas: Big-O, Omega, dan Theta. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model sintesis dan pertanyaan terbuka buku ini") dan subbab berikutnya ("Sejarah singkat pemahaman tentang sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model sintesis dan pertanyaan terbuka buku ini" sebagai bekal masuk; tanpa bekal itu, sintesis dan pertanyaan terbuka buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang sintesis dan pertanyaan terbuka buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Algoritma dan Struktur Data, subbab ini menempati simpul yang menghubungkan sintesis dan pertanyaan terbuka: kompleksitas: Big-O, Omega, dan Theta dengan pakem membuktikan kebenaran greedy adalah bagian tersulit; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada sintesis dan pertanyaan terbuka buku ini, kekeliruan khas pembaca adalah tertukar antara sintesis dan pertanyaan terbuka buku ini, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>F. Sejarah singkat pemahaman tentang sintesis dan pertanyaan terbuka buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: kompleksitas: Big-O, Omega, dan Theta. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok sintesis tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang sintesis dalam sintesis dan pertanyaan terbuka: kompleksitas: Big-O, Omega, dan Theta</li>
    <li>Pokok pertanyaan terbuka buku ini pada subbab ini</li>
    <li>Kerangka: membuktikan kebenaran greedy adalah bagian tersulit; kerangka kerja terkait: notasi Big-O adalah batas atas asimtotik pertumbuhan</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: sintesis dan pertanyaan terbuka buku ini dipahami mengikuti pakem kelompok Desain dan Analisis Algoritma — notasi Big-O adalah batas atas asimtotik pertumbuhan. Pembaca dikenalkan pada kosakata pokoknya — sintesis; pertanyaan terbuka buku ini — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di sintesis dan pertanyaan terbuka: kompleksitas: Big-O, Omega, dan Theta, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada sintesis dan pertanyaan terbuka buku ini bertumpu pada pakem kelompok ini: kompleksitas waktu dan ruang dianalisis terpisah. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal sintesis dan pertanyaan terbuka buku ini dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi sintesis dan pertanyaan terbuka: kompleksitas: Big-O, Omega, dan Theta diambil kasus yang memuat sintesis, lalu sintesis dan pertanyaan terbuka buku ini dikerjakan mengikuti pakem membuktikan kebenaran greedy adalah bagian tersulit sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data sintesis dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga sintesis dan pertanyaan terbuka buku ini harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam sintesis dan pertanyaan terbuka: kompleksitas: Big-O, Omega, dan Theta. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai sintesis dan pertanyaan terbuka buku ini" sebagai bekal masuk; tanpa bekal itu, sintesis dan pertanyaan terbuka buku ini kehilangan titik berangkatnya. Sebagai subbab penutup, pokok ini menjadi bekal akhir buku dan jembatan ke buku lain dalam kelompok Desain dan Analisis Algoritma. Dalam susunan cabang Algoritma dan Struktur Data, subbab ini menempati simpul yang menghubungkan sintesis dan pertanyaan terbuka: kompleksitas: Big-O, Omega, dan Theta dengan pakem divide and conquer memecah lalu menggabungkan solusi; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>
