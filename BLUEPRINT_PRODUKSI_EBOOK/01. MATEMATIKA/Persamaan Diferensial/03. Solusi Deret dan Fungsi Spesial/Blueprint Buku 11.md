<h1>Persamaan Legendre dan Polinomial Ortogonal</h1>

<h2>Daftar Bab Buku 11</h2>

<p><strong>Batas Cakupan:</strong> persamaan Legendre, polinomial Legendre, bentuk Rodrigues, serta penerapannya pada masalah bersimetri; fungsi Bessel beserta ordonya menjadi milik Buku 10, fungsi ortogonal lanjutannya menjadi milik Buku 12, teori ortogonalitas umumnya menjadi milik rumpun 07.</p>

<details>
<summary><h2>Bab 1: Gagasan persamaan Legendre</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Persamaan Legendre dan Polinomial Ortogonal" (Bidang Matematika, cabang Persamaan Diferensial, kelompok 03. Solusi Deret dan Fungsi Spesial). Isi bab bergerak melalui bentuk baku; Muncul pada masalah bersimetri bola; Contoh polinom Legendre; Memeriksa derajat polinom. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan gagasan persamaan Legendre sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Bentuk baku</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan bentuk baku secara tepat dalam rangkaian gagasan persamaan Legendre. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil bentuk baku dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bentuk baku dalam gagasan persamaan Legendre</li>
    <li>Kerangka: Bernoulli substitusi v = y^(1-n) dan Riccati solusi khusus; dimensi hitung terkait: Cauchy-Euler coba x^m dan koefisien tak tentu kali x^ pangkat s</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti bentuk baku sebagaimana dirumuskan pakem cabang Persamaan Diferensial: Bessel, Legendre (Rodrigues), Hermite, Laguerre, dan Chebyshev. Istilah penyusunnya — bentuk baku — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam gagasan persamaan Legendre. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur bentuk baku diringkas oleh pakem cabang berikut: persamaan eksak turunan parsial M terhadap y = N terhadap x. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi bentuk baku pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus bentuk baku dari awal sampai akhir: rumusan soal, penerapan pakem Wronskian dan identitas Abel, variasi parameter, reduksi orde pada bentuk baku, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data bentuk baku yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang bentuk baku dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam gagasan persamaan Legendre. Ruang subbab berikutnya ("Muncul pada masalah bersimetri bola") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, bentuk baku meletakkan bekal bagi seluruh rangkaian gagasan persamaan Legendre. Ke depan, hasilnya diteruskan ke "Muncul pada masalah bersimetri bola", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Persamaan Diferensial ditopang oleh pakem Bernoulli substitusi v = y^(1-n) dan Riccati solusi khusus; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil bentuk baku sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada bentuk baku rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam gagasan persamaan Legendre. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem persamaan eksak turunan parsial M terhadap y = N terhadap x, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>B. Muncul pada masalah bersimetri bola</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan muncul pada masalah bersimetri bola secara tepat dalam rangkaian gagasan persamaan Legendre. Pada akhir subbab, pembaca sanggup membedakan muncul pada masalah bersimetri bola dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam gagasan persamaan Legendre.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok muncul pada masalah bersimetri bola dalam gagasan persamaan Legendre</li>
    <li>Kerangka: Picard-Lindelöf: Lipschitz menjamin keunikan garis fase stabil; kerangka kerja terkait: Cauchy-Euler coba x^m dan koefisien tak tentu kali x^ pangkat s</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: muncul pada masalah bersimetri bola dipahami mengikuti pakem cabang Persamaan Diferensial — persamaan eksak turunan parsial M terhadap y = N terhadap x. Istilah penyusunnya — muncul pada masalah bersimetri bola — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam gagasan persamaan Legendre. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada muncul pada masalah bersimetri bola bertumpu pada pakem cabang ini: Bessel, Legendre (Rodrigues), Hermite, Laguerre, dan Chebyshev. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal muncul pada masalah bersimetri bola dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi gagasan persamaan Legendre diambil kasus yang memuat muncul pada masalah bersimetri bola, lalu muncul pada masalah bersimetri bola dikerjakan mengikuti pakem Cauchy-Euler coba x^m dan koefisien tak tentu kali x^ pangkat s sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data muncul pada masalah bersimetri bola dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga muncul pada masalah bersimetri bola harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam gagasan persamaan Legendre. Ruang subbab sebelumnya ("Bentuk baku") dan subbab berikutnya ("Contoh polinom Legendre") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bentuk baku" sebagai bekal masuk; tanpa bekal itu, muncul pada masalah bersimetri bola kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Contoh polinom Legendre", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Persamaan Diferensial, subbab ini menempati simpul yang menghubungkan gagasan persamaan Legendre dengan pakem Laplace pergeseran e pangkat as, fungsi tangga, dan delta Dirac; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>C. Contoh polinom Legendre</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan contoh polinom Legendre secara tepat dalam rangkaian gagasan persamaan Legendre. Pada akhir subbab, pembaca sanggup membedakan contoh polinom Legendre dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam gagasan persamaan Legendre.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok contoh polinom Legendre dalam gagasan persamaan Legendre</li>
    <li>Kerangka: Wronskian dan identitas Abel, variasi parameter, reduksi orde; dimensi hitung terkait: Frobenius: selisih bulat memunculkan suku logaritma</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: contoh polinom Legendre dipahami mengikuti pakem cabang Persamaan Diferensial — persamaan eksak turunan parsial M terhadap y = N terhadap x. Istilah penyusunnya — contoh polinom Legendre — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam gagasan persamaan Legendre. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada contoh polinom Legendre bertumpu pada pakem cabang ini: Bessel, Legendre (Rodrigues), Hermite, Laguerre, dan Chebyshev. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal contoh polinom Legendre dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi gagasan persamaan Legendre diambil kasus yang memuat contoh polinom Legendre, lalu contoh polinom Legendre dikerjakan mengikuti pakem Laplace pergeseran e pangkat as, fungsi tangga, dan delta Dirac sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data contoh polinom Legendre dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga contoh polinom Legendre harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam gagasan persamaan Legendre. Ruang subbab sebelumnya ("Muncul pada masalah bersimetri bola") dan subbab berikutnya ("Memeriksa derajat polinom") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Muncul pada masalah bersimetri bola" sebagai bekal masuk; tanpa bekal itu, contoh polinom Legendre kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Memeriksa derajat polinom", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Persamaan Diferensial, subbab ini menempati simpul yang menghubungkan gagasan persamaan Legendre dengan pakem Picard-Lindelöf: Lipschitz menjamin keunikan garis fase stabil; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>D. Memeriksa derajat polinom</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu memeriksa derajat polinom secara tepat dalam rangkaian gagasan persamaan Legendre. Pada akhir subbab, pembaca sanggup membedakan memeriksa derajat polinom dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam gagasan persamaan Legendre.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok memeriksa derajat polinom dalam gagasan persamaan Legendre</li>
    <li>Kerangka: Cauchy-Euler coba x^m dan koefisien tak tentu kali x^ pangkat s; kerangka kerja terkait: Frobenius: selisih bulat memunculkan suku logaritma</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti memeriksa derajat polinom sebagaimana dirumuskan pakem cabang Persamaan Diferensial: persamaan eksak turunan parsial M terhadap y = N terhadap x. Unsur istilah yang menyusunnya (memeriksa derajat polinom) diurai lebih dulu, sebab kekeliruan pada gagasan persamaan Legendre umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur memeriksa derajat polinom diringkas oleh pakem cabang berikut: Bessel, Legendre (Rodrigues), Hermite, Laguerre, dan Chebyshev. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi memeriksa derajat polinom pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus memeriksa derajat polinom dari awal sampai akhir: rumusan soal, penerapan pakem Poincare-Bendixson bidang dua dan bifurkasi Hopf saddle-node pada memeriksa derajat polinom, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data memeriksa derajat polinom yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang memeriksa derajat polinom dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini gagasan persamaan Legendre dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Contoh polinom Legendre") dan subbab berikutnya ("Latihan menyusun polinom") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Contoh polinom Legendre" sebagai bekal masuk; tanpa bekal itu, memeriksa derajat polinom kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Latihan menyusun polinom", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Persamaan Diferensial ditopang oleh pakem kriteria Hurwitz bagian real negatif dan Lyapunov V dot negatif; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil memeriksa derajat polinom sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>E. Latihan menyusun polinom</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan latihan menyusun polinom secara tepat dalam rangkaian gagasan persamaan Legendre. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok latihan menyusun polinom tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok latihan menyusun polinom dalam gagasan persamaan Legendre</li>
    <li>Kerangka: Frobenius: selisih bulat memunculkan suku logaritma; dimensi hitung terkait: Frobenius: selisih bulat memunculkan suku logaritma</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: latihan menyusun polinom dipahami mengikuti pakem cabang Persamaan Diferensial — Bessel, Legendre (Rodrigues), Hermite, Laguerre, dan Chebyshev. Unsur istilah yang menyusunnya (latihan menyusun polinom) diurai lebih dulu, sebab kekeliruan pada gagasan persamaan Legendre umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada latihan menyusun polinom bertumpu pada pakem cabang ini: persamaan eksak turunan parsial M terhadap y = N terhadap x. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal latihan menyusun polinom dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi gagasan persamaan Legendre diambil kasus yang memuat latihan menyusun polinom, lalu latihan menyusun polinom dikerjakan mengikuti pakem Poincare-Bendixson bidang dua dan bifurkasi Hopf saddle-node sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data latihan menyusun polinom dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga latihan menyusun polinom harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini gagasan persamaan Legendre dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Memeriksa derajat polinom") dan subbab berikutnya ("Memeriksa derajat") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Memeriksa derajat polinom" sebagai bekal masuk; tanpa bekal itu, latihan menyusun polinom kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Memeriksa derajat", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Persamaan Diferensial, subbab ini menempati simpul yang menghubungkan gagasan persamaan Legendre dengan pakem kriteria Hurwitz bagian real negatif dan Lyapunov V dot negatif; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada latihan menyusun polinom, kekeliruan khas pembaca adalah tertukar antara latihan menyusun polinom dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>F. Memeriksa derajat</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu memeriksa derajat secara tepat dalam rangkaian gagasan persamaan Legendre. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil memeriksa derajat dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok memeriksa derajat dalam gagasan persamaan Legendre</li>
    <li>Kerangka: Bessel, Legendre (Rodrigues), Hermite, Laguerre, dan Chebyshev; kerangka kerja terkait: Bessel, Legendre (Rodrigues), Hermite, Laguerre, dan Chebyshev</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti memeriksa derajat sebagaimana dirumuskan pakem cabang Persamaan Diferensial: Bessel, Legendre (Rodrigues), Hermite, Laguerre, dan Chebyshev. Unsur istilah yang menyusunnya (memeriksa derajat) diurai lebih dulu, sebab kekeliruan pada gagasan persamaan Legendre umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur memeriksa derajat diringkas oleh pakem cabang berikut: persamaan eksak turunan parsial M terhadap y = N terhadap x. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi memeriksa derajat pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus memeriksa derajat dari awal sampai akhir: rumusan soal, penerapan pakem kriteria Hurwitz bagian real negatif dan Lyapunov V dot negatif pada memeriksa derajat, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data memeriksa derajat yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang memeriksa derajat dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam gagasan persamaan Legendre. Ruang subbab sebelumnya ("Latihan menyusun polinom") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Latihan menyusun polinom" sebagai bekal masuk; tanpa bekal itu, memeriksa derajat kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal gagasan persamaan Legendre untuk dipakai pada bab berikutnya, "Solusi deret Legendre". Kedudukan subbab ini pada cabang Persamaan Diferensial ditopang oleh pakem Cauchy-Euler coba x^m dan koefisien tak tentu kali x^ pangkat s; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil memeriksa derajat sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada memeriksa derajat rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam gagasan persamaan Legendre. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem persamaan eksak turunan parsial M terhadap y = N terhadap x, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

</details>

<details>
<summary><h2>Bab 2: Solusi deret Legendre</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Persamaan Legendre dan Polinomial Ortogonal" (Bidang Matematika, cabang Persamaan Diferensial, kelompok 03. Solusi Deret dan Fungsi Spesial). Isi bab bergerak melalui contoh polinom Legendre; Memeriksa derajat polinom; Menyimpulkan sifat ortogonal; Mencatat koefisien perluasan. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan solusi deret Legendre sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Contoh polinom Legendre</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan contoh polinom Legendre secara tepat dalam rangkaian solusi deret Legendre. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai contoh polinom Legendre — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok contoh polinom Legendre dalam solusi deret Legendre</li>
    <li>Kerangka: Laplace pergeseran e pangkat as, fungsi tangga, dan delta Dirac; dimensi hitung terkait: Bessel, Legendre (Rodrigues), Hermite, Laguerre, dan Chebyshev</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: contoh polinom Legendre dipahami mengikuti pakem cabang Persamaan Diferensial — Bessel, Legendre (Rodrigues), Hermite, Laguerre, dan Chebyshev. Pembaca dikenalkan pada kosakata pokoknya — contoh polinom Legendre — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di solusi deret Legendre, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada contoh polinom Legendre bertumpu pada pakem cabang ini: Bernoulli substitusi v = y^(1-n) dan Riccati solusi khusus. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal contoh polinom Legendre dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi solusi deret Legendre diambil kasus yang memuat contoh polinom Legendre, lalu contoh polinom Legendre dikerjakan mengikuti pakem Picard-Lindelöf: Lipschitz menjamin keunikan garis fase stabil sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data contoh polinom Legendre dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga contoh polinom Legendre harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam solusi deret Legendre. Ruang subbab berikutnya ("Memeriksa derajat polinom") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, contoh polinom Legendre meletakkan bekal bagi seluruh rangkaian solusi deret Legendre. Ke depan, hasilnya diteruskan ke "Memeriksa derajat polinom", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Persamaan Diferensial, subbab ini menempati simpul yang menghubungkan solusi deret Legendre dengan pakem Poincare-Bendixson bidang dua dan bifurkasi Hopf saddle-node; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada contoh polinom Legendre, kekeliruan khas pembaca adalah tertukar antara contoh polinom Legendre dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>B. Memeriksa derajat polinom</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu memeriksa derajat polinom secara tepat dalam rangkaian solusi deret Legendre. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil memeriksa derajat polinom dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok memeriksa derajat polinom dalam solusi deret Legendre</li>
    <li>Kerangka: matriks fundamental exp(At) dan Jordan memberi t e lambda t; kerangka kerja terkait: Bessel, Legendre (Rodrigues), Hermite, Laguerre, dan Chebyshev</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah memeriksa derajat polinom, dibaca persis dalam pakem cabang Persamaan Diferensial: Bessel, Legendre (Rodrigues), Hermite, Laguerre, dan Chebyshev. Pembaca dikenalkan pada kosakata pokoknya — memeriksa derajat polinom — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di solusi deret Legendre, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: Bernoulli substitusi v = y^(1-n) dan Riccati solusi khusus. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks memeriksa derajat polinom.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada memeriksa derajat polinom, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang solusi deret Legendre yang memuat memeriksa derajat polinom: diketahui dan ditanyakan ditulis lebih dulu, pakem Frobenius: selisih bulat memunculkan suku logaritma diterapkan pada memeriksa derajat polinom baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada memeriksa derajat polinom diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada memeriksa derajat polinom, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini solusi deret Legendre dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Contoh polinom Legendre") dan subbab berikutnya ("Menyimpulkan sifat ortogonal") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Contoh polinom Legendre" sebagai bekal masuk; tanpa bekal itu, memeriksa derajat polinom kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Menyimpulkan sifat ortogonal", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Persamaan Diferensial, pokok ini bertumpu pada pakem Picard-Lindelöf: Lipschitz menjamin keunikan garis fase stabil dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada memeriksa derajat polinom ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (Bernoulli substitusi v = y^(1-n) dan Riccati solusi khusus); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>C. Menyimpulkan sifat ortogonal</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menyimpulkan sifat ortogonal secara tepat dalam rangkaian solusi deret Legendre. Pada akhir subbab, pembaca sanggup membedakan menyimpulkan sifat ortogonal dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam solusi deret Legendre.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok menyimpulkan sifat ortogonal dalam solusi deret Legendre</li>
    <li>Kerangka: kriteria Hurwitz bagian real negatif dan Lyapunov V dot negatif; dimensi hitung terkait: Laplace pergeseran e pangkat as, fungsi tangga, dan delta Dirac</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah menyimpulkan sifat ortogonal, dibaca persis dalam pakem cabang Persamaan Diferensial: Bernoulli substitusi v = y^(1-n) dan Riccati solusi khusus. Istilah penyusunnya — menyimpulkan sifat ortogonal — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam solusi deret Legendre. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: Bessel, Legendre (Rodrigues), Hermite, Laguerre, dan Chebyshev. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks menyimpulkan sifat ortogonal.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada menyimpulkan sifat ortogonal, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang solusi deret Legendre yang memuat menyimpulkan sifat ortogonal: diketahui dan ditanyakan ditulis lebih dulu, pakem matriks fundamental exp(At) dan Jordan memberi t e lambda t diterapkan pada menyimpulkan sifat ortogonal baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada menyimpulkan sifat ortogonal diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada menyimpulkan sifat ortogonal, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam solusi deret Legendre. Ruang subbab sebelumnya ("Memeriksa derajat polinom") dan subbab berikutnya ("Mencatat koefisien perluasan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Memeriksa derajat polinom" sebagai bekal masuk; tanpa bekal itu, menyimpulkan sifat ortogonal kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Mencatat koefisien perluasan", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Persamaan Diferensial, pokok ini bertumpu pada pakem Picard-Lindelöf: Lipschitz menjamin keunikan garis fase stabil dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>D. Mencatat koefisien perluasan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu mencatat koefisien perluasan secara tepat dalam rangkaian solusi deret Legendre. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok mencatat koefisien perluasan tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mencatat koefisien perluasan dalam solusi deret Legendre</li>
    <li>Kerangka: Poincare-Bendixson bidang dua dan bifurkasi Hopf saddle-node; kerangka kerja terkait: Laplace pergeseran e pangkat as, fungsi tangga, dan delta Dirac</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah mencatat koefisien perluasan, dibaca persis dalam pakem cabang Persamaan Diferensial: Bessel, Legendre (Rodrigues), Hermite, Laguerre, dan Chebyshev. Istilah penyusunnya — mencatat koefisien perluasan — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam solusi deret Legendre. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: Bernoulli substitusi v = y^(1-n) dan Riccati solusi khusus. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks mencatat koefisien perluasan.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada mencatat koefisien perluasan, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang solusi deret Legendre yang memuat mencatat koefisien perluasan: diketahui dan ditanyakan ditulis lebih dulu, pakem Cauchy-Euler coba x^m dan koefisien tak tentu kali x^ pangkat s diterapkan pada mencatat koefisien perluasan baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada mencatat koefisien perluasan diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada mencatat koefisien perluasan, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam solusi deret Legendre. Ruang subbab sebelumnya ("Menyimpulkan sifat ortogonal") dan subbab berikutnya ("Memeriksa derajat") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Menyimpulkan sifat ortogonal" sebagai bekal masuk; tanpa bekal itu, mencatat koefisien perluasan kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Memeriksa derajat", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Persamaan Diferensial, pokok ini bertumpu pada pakem Laplace pergeseran e pangkat as, fungsi tangga, dan delta Dirac dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada mencatat koefisien perluasan ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (Bernoulli substitusi v = y^(1-n) dan Riccati solusi khusus); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>E. Memeriksa derajat</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu memeriksa derajat secara tepat dalam rangkaian solusi deret Legendre. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok memeriksa derajat tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok memeriksa derajat dalam solusi deret Legendre</li>
    <li>Kerangka: PDP parabolik-eliptik-hiperbolik, d'Alembert, dan prinsip maksimum; dimensi hitung terkait: Laplace pergeseran e pangkat as, fungsi tangga, dan delta Dirac</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah memeriksa derajat, dibaca persis dalam pakem cabang Persamaan Diferensial: Bessel, Legendre (Rodrigues), Hermite, Laguerre, dan Chebyshev. Unsur istilah yang menyusunnya (memeriksa derajat) diurai lebih dulu, sebab kekeliruan pada solusi deret Legendre umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: Bernoulli substitusi v = y^(1-n) dan Riccati solusi khusus. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks memeriksa derajat.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada memeriksa derajat, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang solusi deret Legendre yang memuat memeriksa derajat: diketahui dan ditanyakan ditulis lebih dulu, pakem Laplace pergeseran e pangkat as, fungsi tangga, dan delta Dirac diterapkan pada memeriksa derajat baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada memeriksa derajat diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada memeriksa derajat, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam solusi deret Legendre. Ruang subbab sebelumnya ("Mencatat koefisien perluasan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mencatat koefisien perluasan" sebagai bekal masuk; tanpa bekal itu, memeriksa derajat kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal solusi deret Legendre untuk dipakai pada bab berikutnya, "Polinomial Legendre tingkat rendah". Pada peta cabang Persamaan Diferensial, pokok ini bertumpu pada pakem Poincare-Bendixson bidang dua dan bifurkasi Hopf saddle-node dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada memeriksa derajat ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (Bernoulli substitusi v = y^(1-n) dan Riccati solusi khusus); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

</details>

<details>
<summary><h2>Bab 3: Polinomial Legendre tingkat rendah</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Persamaan Legendre dan Polinomial Ortogonal" (Bidang Matematika, cabang Persamaan Diferensial, kelompok 03. Solusi Deret dan Fungsi Spesial). Isi bab bergerak melalui bentuk tingkat nol sampai tiga; Contoh polinom Legendre; Memeriksa derajat polinom; Menyimpulkan sifat ortogonal. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan polinomial Legendre tingkat rendah sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Bentuk tingkat nol sampai tiga</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan bentuk tingkat nol sampai tiga secara tepat dalam rangkaian polinomial Legendre tingkat rendah. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok bentuk tingkat nol sampai tiga tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bentuk tingkat nol sampai tiga dalam polinomial Legendre tingkat rendah</li>
    <li>Kerangka: persamaan eksak turunan parsial M terhadap y = N terhadap x; dimensi hitung terkait: matriks fundamental exp(At) dan Jordan memberi t e lambda t</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti bentuk tingkat nol sampai tiga sebagaimana dirumuskan pakem cabang Persamaan Diferensial: Bessel, Legendre (Rodrigues), Hermite, Laguerre, dan Chebyshev. Istilah penyusunnya — bentuk tingkat nol sampai tiga — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam polinomial Legendre tingkat rendah. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur bentuk tingkat nol sampai tiga diringkas oleh pakem cabang berikut: Bernoulli substitusi v = y^(1-n) dan Riccati solusi khusus. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi bentuk tingkat nol sampai tiga pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus bentuk tingkat nol sampai tiga dari awal sampai akhir: rumusan soal, penerapan pakem Frobenius: selisih bulat memunculkan suku logaritma pada bentuk tingkat nol sampai tiga, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data bentuk tingkat nol sampai tiga yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang bentuk tingkat nol sampai tiga dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini polinomial Legendre tingkat rendah dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Contoh polinom Legendre") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, bentuk tingkat nol sampai tiga meletakkan bekal bagi seluruh rangkaian polinomial Legendre tingkat rendah. Ke depan, hasilnya diteruskan ke "Contoh polinom Legendre", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Persamaan Diferensial ditopang oleh pakem matriks fundamental exp(At) dan Jordan memberi t e lambda t; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil bentuk tingkat nol sampai tiga sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada bentuk tingkat nol sampai tiga rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam polinomial Legendre tingkat rendah. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem Bernoulli substitusi v = y^(1-n) dan Riccati solusi khusus, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>B. Contoh polinom Legendre</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan contoh polinom Legendre secara tepat dalam rangkaian polinomial Legendre tingkat rendah. Pada akhir subbab, pembaca sanggup membedakan contoh polinom Legendre dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam polinomial Legendre tingkat rendah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok contoh polinom Legendre dalam polinomial Legendre tingkat rendah</li>
    <li>Kerangka: Bernoulli substitusi v = y^(1-n) dan Riccati solusi khusus; kerangka kerja terkait: matriks fundamental exp(At) dan Jordan memberi t e lambda t</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: contoh polinom Legendre dipahami mengikuti pakem cabang Persamaan Diferensial — Bessel, Legendre (Rodrigues), Hermite, Laguerre, dan Chebyshev. Istilah penyusunnya — contoh polinom Legendre — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam polinomial Legendre tingkat rendah. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada contoh polinom Legendre bertumpu pada pakem cabang ini: persamaan eksak turunan parsial M terhadap y = N terhadap x. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal contoh polinom Legendre dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi polinomial Legendre tingkat rendah diambil kasus yang memuat contoh polinom Legendre, lalu contoh polinom Legendre dikerjakan mengikuti pakem Bernoulli substitusi v = y^(1-n) dan Riccati solusi khusus sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data contoh polinom Legendre dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga contoh polinom Legendre harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam polinomial Legendre tingkat rendah. Ruang subbab sebelumnya ("Bentuk tingkat nol sampai tiga") dan subbab berikutnya ("Memeriksa derajat polinom") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bentuk tingkat nol sampai tiga" sebagai bekal masuk; tanpa bekal itu, contoh polinom Legendre kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Memeriksa derajat polinom", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Persamaan Diferensial, subbab ini menempati simpul yang menghubungkan polinomial Legendre tingkat rendah dengan pakem Wronskian dan identitas Abel, variasi parameter, reduksi orde; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada contoh polinom Legendre, kekeliruan khas pembaca adalah tertukar antara contoh polinom Legendre dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>C. Memeriksa derajat polinom</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu memeriksa derajat polinom secara tepat dalam rangkaian polinomial Legendre tingkat rendah. Pada akhir subbab, pembaca sanggup membedakan memeriksa derajat polinom dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam polinomial Legendre tingkat rendah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok memeriksa derajat polinom dalam polinomial Legendre tingkat rendah</li>
    <li>Kerangka: Picard-Lindelöf: Lipschitz menjamin keunikan garis fase stabil; dimensi hitung terkait: matriks fundamental exp(At) dan Jordan memberi t e lambda t</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti memeriksa derajat polinom sebagaimana dirumuskan pakem cabang Persamaan Diferensial: Bessel, Legendre (Rodrigues), Hermite, Laguerre, dan Chebyshev. Istilah penyusunnya — memeriksa derajat polinom — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam polinomial Legendre tingkat rendah. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur memeriksa derajat polinom diringkas oleh pakem cabang berikut: Wronskian dan identitas Abel, variasi parameter, reduksi orde. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi memeriksa derajat polinom pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus memeriksa derajat polinom dari awal sampai akhir: rumusan soal, penerapan pakem matriks fundamental exp(At) dan Jordan memberi t e lambda t pada memeriksa derajat polinom, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data memeriksa derajat polinom yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang memeriksa derajat polinom dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam polinomial Legendre tingkat rendah. Ruang subbab sebelumnya ("Contoh polinom Legendre") dan subbab berikutnya ("Menyimpulkan sifat ortogonal") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Contoh polinom Legendre" sebagai bekal masuk; tanpa bekal itu, memeriksa derajat polinom kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Menyimpulkan sifat ortogonal", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Persamaan Diferensial ditopang oleh pakem kriteria Hurwitz bagian real negatif dan Lyapunov V dot negatif; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil memeriksa derajat polinom sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>D. Menyimpulkan sifat ortogonal</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menyimpulkan sifat ortogonal secara tepat dalam rangkaian polinomial Legendre tingkat rendah. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai menyimpulkan sifat ortogonal — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok menyimpulkan sifat ortogonal dalam polinomial Legendre tingkat rendah</li>
    <li>Kerangka: Wronskian dan identitas Abel, variasi parameter, reduksi orde; kerangka kerja terkait: kriteria Hurwitz bagian real negatif dan Lyapunov V dot negatif</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah menyimpulkan sifat ortogonal, dibaca persis dalam pakem cabang Persamaan Diferensial: Bessel, Legendre (Rodrigues), Hermite, Laguerre, dan Chebyshev. Istilah penyusunnya — menyimpulkan sifat ortogonal — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam polinomial Legendre tingkat rendah. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: Wronskian dan identitas Abel, variasi parameter, reduksi orde. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks menyimpulkan sifat ortogonal.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada menyimpulkan sifat ortogonal, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang polinomial Legendre tingkat rendah yang memuat menyimpulkan sifat ortogonal: diketahui dan ditanyakan ditulis lebih dulu, pakem Cauchy-Euler coba x^m dan koefisien tak tentu kali x^ pangkat s diterapkan pada menyimpulkan sifat ortogonal baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada menyimpulkan sifat ortogonal diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada menyimpulkan sifat ortogonal, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini polinomial Legendre tingkat rendah dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Memeriksa derajat polinom") dan subbab berikutnya ("Mencatat koefisien perluasan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Memeriksa derajat polinom" sebagai bekal masuk; tanpa bekal itu, menyimpulkan sifat ortogonal kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Mencatat koefisien perluasan", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Persamaan Diferensial, pokok ini bertumpu pada pakem Bernoulli substitusi v = y^(1-n) dan Riccati solusi khusus dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>E. Mencatat koefisien perluasan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu mencatat koefisien perluasan secara tepat dalam rangkaian polinomial Legendre tingkat rendah. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok mencatat koefisien perluasan tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mencatat koefisien perluasan dalam polinomial Legendre tingkat rendah</li>
    <li>Kerangka: Cauchy-Euler coba x^m dan koefisien tak tentu kali x^ pangkat s; dimensi hitung terkait: kriteria Hurwitz bagian real negatif dan Lyapunov V dot negatif</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah mencatat koefisien perluasan, dibaca persis dalam pakem cabang Persamaan Diferensial: Bessel, Legendre (Rodrigues), Hermite, Laguerre, dan Chebyshev. Pembaca dikenalkan pada kosakata pokoknya — mencatat koefisien perluasan — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di polinomial Legendre tingkat rendah, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: Cauchy-Euler coba x^m dan koefisien tak tentu kali x^ pangkat s. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks mencatat koefisien perluasan.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada mencatat koefisien perluasan, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang polinomial Legendre tingkat rendah yang memuat mencatat koefisien perluasan: diketahui dan ditanyakan ditulis lebih dulu, pakem Bernoulli substitusi v = y^(1-n) dan Riccati solusi khusus diterapkan pada mencatat koefisien perluasan baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada mencatat koefisien perluasan diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada mencatat koefisien perluasan, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam polinomial Legendre tingkat rendah. Ruang subbab sebelumnya ("Menyimpulkan sifat ortogonal") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Menyimpulkan sifat ortogonal" sebagai bekal masuk; tanpa bekal itu, mencatat koefisien perluasan kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal polinomial Legendre tingkat rendah untuk dipakai pada bab berikutnya, "Rumus Rodrigues". Pada peta cabang Persamaan Diferensial, pokok ini bertumpu pada pakem PDP parabolik-eliptik-hiperbolik, d'Alembert, dan prinsip maksimum dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada mencatat koefisien perluasan ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (Cauchy-Euler coba x^m dan koefisien tak tentu kali x^ pangkat s); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

</details>

<details>
<summary><h2>Bab 4: Rumus Rodrigues</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Persamaan Legendre dan Polinomial Ortogonal" (Bidang Matematika, cabang Persamaan Diferensial, kelompok 03. Solusi Deret dan Fungsi Spesial). Isi bab bergerak melalui contoh polinom Legendre; Memeriksa derajat polinom; Menyimpulkan sifat ortogonal; Mencatat koefisien perluasan. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan rumus Rodrigues sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Contoh polinom Legendre</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan contoh polinom Legendre secara tepat dalam rangkaian rumus Rodrigues. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil contoh polinom Legendre dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok contoh polinom Legendre dalam rumus Rodrigues</li>
    <li>Kerangka: Frobenius: selisih bulat memunculkan suku logaritma; dimensi hitung terkait: kriteria Hurwitz bagian real negatif dan Lyapunov V dot negatif</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti contoh polinom Legendre sebagaimana dirumuskan pakem cabang Persamaan Diferensial: Bessel, Legendre (Rodrigues), Hermite, Laguerre, dan Chebyshev. Istilah penyusunnya — contoh polinom Legendre — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam rumus Rodrigues. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur contoh polinom Legendre diringkas oleh pakem cabang berikut: matriks fundamental exp(At) dan Jordan memberi t e lambda t. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi contoh polinom Legendre pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus contoh polinom Legendre dari awal sampai akhir: rumusan soal, penerapan pakem Cauchy-Euler coba x^m dan koefisien tak tentu kali x^ pangkat s pada contoh polinom Legendre, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data contoh polinom Legendre yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang contoh polinom Legendre dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam rumus Rodrigues. Ruang subbab berikutnya ("Memeriksa derajat polinom") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, contoh polinom Legendre meletakkan bekal bagi seluruh rangkaian rumus Rodrigues. Ke depan, hasilnya diteruskan ke "Memeriksa derajat polinom", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Persamaan Diferensial ditopang oleh pakem PDP parabolik-eliptik-hiperbolik, d'Alembert, dan prinsip maksimum; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil contoh polinom Legendre sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>B. Memeriksa derajat polinom</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu memeriksa derajat polinom secara tepat dalam rangkaian rumus Rodrigues. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai memeriksa derajat polinom — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok memeriksa derajat polinom dalam rumus Rodrigues</li>
    <li>Kerangka: Bessel, Legendre (Rodrigues), Hermite, Laguerre, dan Chebyshev; kerangka kerja terkait: Poincare-Bendixson bidang dua dan bifurkasi Hopf saddle-node</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti memeriksa derajat polinom sebagaimana dirumuskan pakem cabang Persamaan Diferensial: Bessel, Legendre (Rodrigues), Hermite, Laguerre, dan Chebyshev. Istilah penyusunnya — memeriksa derajat polinom — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam rumus Rodrigues. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur memeriksa derajat polinom diringkas oleh pakem cabang berikut: Poincare-Bendixson bidang dua dan bifurkasi Hopf saddle-node. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi memeriksa derajat polinom pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus memeriksa derajat polinom dari awal sampai akhir: rumusan soal, penerapan pakem Bernoulli substitusi v = y^(1-n) dan Riccati solusi khusus pada memeriksa derajat polinom, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data memeriksa derajat polinom yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang memeriksa derajat polinom dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam rumus Rodrigues. Ruang subbab sebelumnya ("Contoh polinom Legendre") dan subbab berikutnya ("Menyimpulkan sifat ortogonal") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Contoh polinom Legendre" sebagai bekal masuk; tanpa bekal itu, memeriksa derajat polinom kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Menyimpulkan sifat ortogonal", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Persamaan Diferensial ditopang oleh pakem persamaan eksak turunan parsial M terhadap y = N terhadap x; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil memeriksa derajat polinom sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>C. Menyimpulkan sifat ortogonal</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menyimpulkan sifat ortogonal secara tepat dalam rangkaian rumus Rodrigues. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok menyimpulkan sifat ortogonal tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok menyimpulkan sifat ortogonal dalam rumus Rodrigues</li>
    <li>Kerangka: Laplace pergeseran e pangkat as, fungsi tangga, dan delta Dirac; dimensi hitung terkait: Poincare-Bendixson bidang dua dan bifurkasi Hopf saddle-node</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti menyimpulkan sifat ortogonal sebagaimana dirumuskan pakem cabang Persamaan Diferensial: Bessel, Legendre (Rodrigues), Hermite, Laguerre, dan Chebyshev. Istilah penyusunnya — menyimpulkan sifat ortogonal — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam rumus Rodrigues. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur menyimpulkan sifat ortogonal diringkas oleh pakem cabang berikut: Frobenius: selisih bulat memunculkan suku logaritma. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi menyimpulkan sifat ortogonal pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus menyimpulkan sifat ortogonal dari awal sampai akhir: rumusan soal, penerapan pakem Poincare-Bendixson bidang dua dan bifurkasi Hopf saddle-node pada menyimpulkan sifat ortogonal, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data menyimpulkan sifat ortogonal yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang menyimpulkan sifat ortogonal dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam rumus Rodrigues. Ruang subbab sebelumnya ("Memeriksa derajat polinom") dan subbab berikutnya ("Mencatat koefisien perluasan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Memeriksa derajat polinom" sebagai bekal masuk; tanpa bekal itu, menyimpulkan sifat ortogonal kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Mencatat koefisien perluasan", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Persamaan Diferensial ditopang oleh pakem kriteria Hurwitz bagian real negatif dan Lyapunov V dot negatif; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil menyimpulkan sifat ortogonal sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>D. Mencatat koefisien perluasan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu mencatat koefisien perluasan secara tepat dalam rangkaian rumus Rodrigues. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai mencatat koefisien perluasan — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mencatat koefisien perluasan dalam rumus Rodrigues</li>
    <li>Kerangka: matriks fundamental exp(At) dan Jordan memberi t e lambda t; kerangka kerja terkait: Poincare-Bendixson bidang dua dan bifurkasi Hopf saddle-node</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: mencatat koefisien perluasan dipahami mengikuti pakem cabang Persamaan Diferensial — Cauchy-Euler coba x^m dan koefisien tak tentu kali x^ pangkat s. Pembaca dikenalkan pada kosakata pokoknya — mencatat koefisien perluasan — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di rumus Rodrigues, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada mencatat koefisien perluasan bertumpu pada pakem cabang ini: Bessel, Legendre (Rodrigues), Hermite, Laguerre, dan Chebyshev. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal mencatat koefisien perluasan dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi rumus Rodrigues diambil kasus yang memuat mencatat koefisien perluasan, lalu mencatat koefisien perluasan dikerjakan mengikuti pakem Poincare-Bendixson bidang dua dan bifurkasi Hopf saddle-node sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data mencatat koefisien perluasan dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga mencatat koefisien perluasan harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini rumus Rodrigues dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Menyimpulkan sifat ortogonal") dan subbab berikutnya ("Latihan menyusun polinom") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Menyimpulkan sifat ortogonal" sebagai bekal masuk; tanpa bekal itu, mencatat koefisien perluasan kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Latihan menyusun polinom", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Persamaan Diferensial, subbab ini menempati simpul yang menghubungkan rumus Rodrigues dengan pakem Wronskian dan identitas Abel, variasi parameter, reduksi orde; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>E. Latihan menyusun polinom</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan latihan menyusun polinom secara tepat dalam rangkaian rumus Rodrigues. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok latihan menyusun polinom tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok latihan menyusun polinom dalam rumus Rodrigues</li>
    <li>Kerangka: kriteria Hurwitz bagian real negatif dan Lyapunov V dot negatif; dimensi hitung terkait: PDP parabolik-eliptik-hiperbolik, d'Alembert, dan prinsip maksimum</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti latihan menyusun polinom sebagaimana dirumuskan pakem cabang Persamaan Diferensial: Bessel, Legendre (Rodrigues), Hermite, Laguerre, dan Chebyshev. Unsur istilah yang menyusunnya (latihan menyusun polinom) diurai lebih dulu, sebab kekeliruan pada rumus Rodrigues umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur latihan menyusun polinom diringkas oleh pakem cabang berikut: Cauchy-Euler coba x^m dan koefisien tak tentu kali x^ pangkat s. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi latihan menyusun polinom pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus latihan menyusun polinom dari awal sampai akhir: rumusan soal, penerapan pakem Frobenius: selisih bulat memunculkan suku logaritma pada latihan menyusun polinom, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data latihan menyusun polinom yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang latihan menyusun polinom dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam rumus Rodrigues. Ruang subbab sebelumnya ("Mencatat koefisien perluasan") dan subbab berikutnya ("Memeriksa derajat") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mencatat koefisien perluasan" sebagai bekal masuk; tanpa bekal itu, latihan menyusun polinom kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Memeriksa derajat", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Persamaan Diferensial ditopang oleh pakem kriteria Hurwitz bagian real negatif dan Lyapunov V dot negatif; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil latihan menyusun polinom sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada latihan menyusun polinom rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam rumus Rodrigues. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem Cauchy-Euler coba x^m dan koefisien tak tentu kali x^ pangkat s, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>F. Memeriksa derajat</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu memeriksa derajat secara tepat dalam rangkaian rumus Rodrigues. Pada akhir subbab, pembaca sanggup membedakan memeriksa derajat dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam rumus Rodrigues.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok memeriksa derajat dalam rumus Rodrigues</li>
    <li>Kerangka: Poincare-Bendixson bidang dua dan bifurkasi Hopf saddle-node; kerangka kerja terkait: PDP parabolik-eliptik-hiperbolik, d'Alembert, dan prinsip maksimum</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah memeriksa derajat, dibaca persis dalam pakem cabang Persamaan Diferensial: Bessel, Legendre (Rodrigues), Hermite, Laguerre, dan Chebyshev. Pembaca dikenalkan pada kosakata pokoknya — memeriksa derajat — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di rumus Rodrigues, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: Cauchy-Euler coba x^m dan koefisien tak tentu kali x^ pangkat s. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks memeriksa derajat.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada memeriksa derajat, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang rumus Rodrigues yang memuat memeriksa derajat: diketahui dan ditanyakan ditulis lebih dulu, pakem Frobenius: selisih bulat memunculkan suku logaritma diterapkan pada memeriksa derajat baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada memeriksa derajat diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada memeriksa derajat, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam rumus Rodrigues. Ruang subbab sebelumnya ("Latihan menyusun polinom") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Latihan menyusun polinom" sebagai bekal masuk; tanpa bekal itu, memeriksa derajat kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal rumus Rodrigues untuk dipakai pada bab berikutnya, "Hubungan rekursi polinomial Legendre". Pada peta cabang Persamaan Diferensial, pokok ini bertumpu pada pakem PDP parabolik-eliptik-hiperbolik, d'Alembert, dan prinsip maksimum dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada memeriksa derajat ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (Cauchy-Euler coba x^m dan koefisien tak tentu kali x^ pangkat s); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

</details>

<details>
<summary><h2>Bab 5: Hubungan rekursi polinomial Legendre</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Persamaan Legendre dan Polinomial Ortogonal" (Bidang Matematika, cabang Persamaan Diferensial, kelompok 03. Solusi Deret dan Fungsi Spesial). Isi bab bergerak melalui contoh polinom Legendre; Memeriksa derajat polinom; Menyimpulkan sifat ortogonal; Mencatat koefisien perluasan. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan hubungan rekursi polinomial Legendre sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Contoh polinom Legendre</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan contoh polinom Legendre secara tepat dalam rangkaian hubungan rekursi polinomial Legendre. Pada akhir subbab, pembaca sanggup membedakan contoh polinom Legendre dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam hubungan rekursi polinomial Legendre.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok contoh polinom Legendre dalam hubungan rekursi polinomial Legendre</li>
    <li>Kerangka: PDP parabolik-eliptik-hiperbolik, d'Alembert, dan prinsip maksimum; dimensi hitung terkait: PDP parabolik-eliptik-hiperbolik, d'Alembert, dan prinsip maksimum</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah contoh polinom Legendre, dibaca persis dalam pakem cabang Persamaan Diferensial: Bessel, Legendre (Rodrigues), Hermite, Laguerre, dan Chebyshev. Istilah penyusunnya — contoh polinom Legendre — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam hubungan rekursi polinomial Legendre. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: persamaan eksak turunan parsial M terhadap y = N terhadap x. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks contoh polinom Legendre.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada contoh polinom Legendre, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang hubungan rekursi polinomial Legendre yang memuat contoh polinom Legendre: diketahui dan ditanyakan ditulis lebih dulu, pakem Bernoulli substitusi v = y^(1-n) dan Riccati solusi khusus diterapkan pada contoh polinom Legendre baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada contoh polinom Legendre diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada contoh polinom Legendre, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam hubungan rekursi polinomial Legendre. Ruang subbab berikutnya ("Memeriksa derajat polinom") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, contoh polinom Legendre meletakkan bekal bagi seluruh rangkaian hubungan rekursi polinomial Legendre. Ke depan, hasilnya diteruskan ke "Memeriksa derajat polinom", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Persamaan Diferensial, pokok ini bertumpu pada pakem matriks fundamental exp(At) dan Jordan memberi t e lambda t dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada contoh polinom Legendre ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (persamaan eksak turunan parsial M terhadap y = N terhadap x); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>B. Memeriksa derajat polinom</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu memeriksa derajat polinom secara tepat dalam rangkaian hubungan rekursi polinomial Legendre. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai memeriksa derajat polinom — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok memeriksa derajat polinom dalam hubungan rekursi polinomial Legendre</li>
    <li>Kerangka: persamaan eksak turunan parsial M terhadap y = N terhadap x; kerangka kerja terkait: persamaan eksak turunan parsial M terhadap y = N terhadap x</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti memeriksa derajat polinom sebagaimana dirumuskan pakem cabang Persamaan Diferensial: Bessel, Legendre (Rodrigues), Hermite, Laguerre, dan Chebyshev. Istilah penyusunnya — memeriksa derajat polinom — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam hubungan rekursi polinomial Legendre. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur memeriksa derajat polinom diringkas oleh pakem cabang berikut: Cauchy-Euler coba x^m dan koefisien tak tentu kali x^ pangkat s. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi memeriksa derajat polinom pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus memeriksa derajat polinom dari awal sampai akhir: rumusan soal, penerapan pakem Poincare-Bendixson bidang dua dan bifurkasi Hopf saddle-node pada memeriksa derajat polinom, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data memeriksa derajat polinom yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang memeriksa derajat polinom dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam hubungan rekursi polinomial Legendre. Ruang subbab sebelumnya ("Contoh polinom Legendre") dan subbab berikutnya ("Menyimpulkan sifat ortogonal") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Contoh polinom Legendre" sebagai bekal masuk; tanpa bekal itu, memeriksa derajat polinom kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Menyimpulkan sifat ortogonal", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Persamaan Diferensial ditopang oleh pakem Frobenius: selisih bulat memunculkan suku logaritma; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil memeriksa derajat polinom sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada memeriksa derajat polinom rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam hubungan rekursi polinomial Legendre. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem Cauchy-Euler coba x^m dan koefisien tak tentu kali x^ pangkat s, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>C. Menyimpulkan sifat ortogonal</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menyimpulkan sifat ortogonal secara tepat dalam rangkaian hubungan rekursi polinomial Legendre. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai menyimpulkan sifat ortogonal — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok menyimpulkan sifat ortogonal dalam hubungan rekursi polinomial Legendre</li>
    <li>Kerangka: Bernoulli substitusi v = y^(1-n) dan Riccati solusi khusus; dimensi hitung terkait: persamaan eksak turunan parsial M terhadap y = N terhadap x</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah menyimpulkan sifat ortogonal, dibaca persis dalam pakem cabang Persamaan Diferensial: Bessel, Legendre (Rodrigues), Hermite, Laguerre, dan Chebyshev. Istilah penyusunnya — menyimpulkan sifat ortogonal — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam hubungan rekursi polinomial Legendre. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: persamaan eksak turunan parsial M terhadap y = N terhadap x. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks menyimpulkan sifat ortogonal.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada menyimpulkan sifat ortogonal, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang hubungan rekursi polinomial Legendre yang memuat menyimpulkan sifat ortogonal: diketahui dan ditanyakan ditulis lebih dulu, pakem matriks fundamental exp(At) dan Jordan memberi t e lambda t diterapkan pada menyimpulkan sifat ortogonal baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada menyimpulkan sifat ortogonal diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada menyimpulkan sifat ortogonal, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam hubungan rekursi polinomial Legendre. Ruang subbab sebelumnya ("Memeriksa derajat polinom") dan subbab berikutnya ("Mencatat koefisien perluasan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Memeriksa derajat polinom" sebagai bekal masuk; tanpa bekal itu, menyimpulkan sifat ortogonal kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Mencatat koefisien perluasan", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Persamaan Diferensial, pokok ini bertumpu pada pakem Laplace pergeseran e pangkat as, fungsi tangga, dan delta Dirac dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada menyimpulkan sifat ortogonal ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (persamaan eksak turunan parsial M terhadap y = N terhadap x); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>D. Mencatat koefisien perluasan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu mencatat koefisien perluasan secara tepat dalam rangkaian hubungan rekursi polinomial Legendre. Pada akhir subbab, pembaca sanggup membedakan mencatat koefisien perluasan dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam hubungan rekursi polinomial Legendre.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mencatat koefisien perluasan dalam hubungan rekursi polinomial Legendre</li>
    <li>Kerangka: Picard-Lindelöf: Lipschitz menjamin keunikan garis fase stabil; kerangka kerja terkait: persamaan eksak turunan parsial M terhadap y = N terhadap x</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti mencatat koefisien perluasan sebagaimana dirumuskan pakem cabang Persamaan Diferensial: Cauchy-Euler coba x^m dan koefisien tak tentu kali x^ pangkat s. Pembaca dikenalkan pada kosakata pokoknya — mencatat koefisien perluasan — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di hubungan rekursi polinomial Legendre, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur mencatat koefisien perluasan diringkas oleh pakem cabang berikut: Bessel, Legendre (Rodrigues), Hermite, Laguerre, dan Chebyshev. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi mencatat koefisien perluasan pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus mencatat koefisien perluasan dari awal sampai akhir: rumusan soal, penerapan pakem matriks fundamental exp(At) dan Jordan memberi t e lambda t pada mencatat koefisien perluasan, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data mencatat koefisien perluasan yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang mencatat koefisien perluasan dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam hubungan rekursi polinomial Legendre. Ruang subbab sebelumnya ("Menyimpulkan sifat ortogonal") dan subbab berikutnya ("Memeriksa derajat") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Menyimpulkan sifat ortogonal" sebagai bekal masuk; tanpa bekal itu, mencatat koefisien perluasan kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Memeriksa derajat", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Persamaan Diferensial ditopang oleh pakem PDP parabolik-eliptik-hiperbolik, d'Alembert, dan prinsip maksimum; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil mencatat koefisien perluasan sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>E. Memeriksa derajat</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu memeriksa derajat secara tepat dalam rangkaian hubungan rekursi polinomial Legendre. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai memeriksa derajat — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok memeriksa derajat dalam hubungan rekursi polinomial Legendre</li>
    <li>Kerangka: Wronskian dan identitas Abel, variasi parameter, reduksi orde; dimensi hitung terkait: Bernoulli substitusi v = y^(1-n) dan Riccati solusi khusus</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah memeriksa derajat, dibaca persis dalam pakem cabang Persamaan Diferensial: Bessel, Legendre (Rodrigues), Hermite, Laguerre, dan Chebyshev. Istilah penyusunnya — memeriksa derajat — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam hubungan rekursi polinomial Legendre. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: matriks fundamental exp(At) dan Jordan memberi t e lambda t. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks memeriksa derajat.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada memeriksa derajat, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang hubungan rekursi polinomial Legendre yang memuat memeriksa derajat: diketahui dan ditanyakan ditulis lebih dulu, pakem Cauchy-Euler coba x^m dan koefisien tak tentu kali x^ pangkat s diterapkan pada memeriksa derajat baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada memeriksa derajat diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada memeriksa derajat, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini hubungan rekursi polinomial Legendre dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Mencatat koefisien perluasan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mencatat koefisien perluasan" sebagai bekal masuk; tanpa bekal itu, memeriksa derajat kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal hubungan rekursi polinomial Legendre untuk dipakai pada bab berikutnya, "Ortogonalitas polinomial Legendre". Pada peta cabang Persamaan Diferensial, pokok ini bertumpu pada pakem persamaan eksak turunan parsial M terhadap y = N terhadap x dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 6: Ortogonalitas polinomial Legendre</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Persamaan Legendre dan Polinomial Ortogonal" (Bidang Matematika, cabang Persamaan Diferensial, kelompok 03. Solusi Deret dan Fungsi Spesial). Isi bab bergerak melalui contoh polinom Legendre; Memeriksa derajat polinom; Menyimpulkan sifat ortogonal; Mencatat koefisien perluasan. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan ortogonalitas polinomial Legendre sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Contoh polinom Legendre</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan contoh polinom Legendre secara tepat dalam rangkaian ortogonalitas polinomial Legendre. Pada akhir subbab, pembaca sanggup membedakan contoh polinom Legendre dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam ortogonalitas polinomial Legendre.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok contoh polinom Legendre dalam ortogonalitas polinomial Legendre</li>
    <li>Kerangka: Cauchy-Euler coba x^m dan koefisien tak tentu kali x^ pangkat s; dimensi hitung terkait: Bernoulli substitusi v = y^(1-n) dan Riccati solusi khusus</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah contoh polinom Legendre, dibaca persis dalam pakem cabang Persamaan Diferensial: Bessel, Legendre (Rodrigues), Hermite, Laguerre, dan Chebyshev. Istilah penyusunnya — contoh polinom Legendre — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam ortogonalitas polinomial Legendre. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: Cauchy-Euler coba x^m dan koefisien tak tentu kali x^ pangkat s. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks contoh polinom Legendre.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada contoh polinom Legendre, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang ortogonalitas polinomial Legendre yang memuat contoh polinom Legendre: diketahui dan ditanyakan ditulis lebih dulu, pakem Frobenius: selisih bulat memunculkan suku logaritma diterapkan pada contoh polinom Legendre baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada contoh polinom Legendre diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada contoh polinom Legendre, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam ortogonalitas polinomial Legendre. Ruang subbab berikutnya ("Memeriksa derajat polinom") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, contoh polinom Legendre meletakkan bekal bagi seluruh rangkaian ortogonalitas polinomial Legendre. Ke depan, hasilnya diteruskan ke "Memeriksa derajat polinom", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Persamaan Diferensial, pokok ini bertumpu pada pakem PDP parabolik-eliptik-hiperbolik, d'Alembert, dan prinsip maksimum dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada contoh polinom Legendre ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (Cauchy-Euler coba x^m dan koefisien tak tentu kali x^ pangkat s); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>B. Memeriksa derajat polinom</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu memeriksa derajat polinom secara tepat dalam rangkaian ortogonalitas polinomial Legendre. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok memeriksa derajat polinom tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok memeriksa derajat polinom dalam ortogonalitas polinomial Legendre</li>
    <li>Kerangka: Frobenius: selisih bulat memunculkan suku logaritma; kerangka kerja terkait: Bernoulli substitusi v = y^(1-n) dan Riccati solusi khusus</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti memeriksa derajat polinom sebagaimana dirumuskan pakem cabang Persamaan Diferensial: Bessel, Legendre (Rodrigues), Hermite, Laguerre, dan Chebyshev. Unsur istilah yang menyusunnya (memeriksa derajat polinom) diurai lebih dulu, sebab kekeliruan pada ortogonalitas polinomial Legendre umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur memeriksa derajat polinom diringkas oleh pakem cabang berikut: kriteria Hurwitz bagian real negatif dan Lyapunov V dot negatif. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi memeriksa derajat polinom pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus memeriksa derajat polinom dari awal sampai akhir: rumusan soal, penerapan pakem matriks fundamental exp(At) dan Jordan memberi t e lambda t pada memeriksa derajat polinom, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data memeriksa derajat polinom yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang memeriksa derajat polinom dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini ortogonalitas polinomial Legendre dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Contoh polinom Legendre") dan subbab berikutnya ("Menyimpulkan sifat ortogonal") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Contoh polinom Legendre" sebagai bekal masuk; tanpa bekal itu, memeriksa derajat polinom kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Menyimpulkan sifat ortogonal", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Persamaan Diferensial ditopang oleh pakem Cauchy-Euler coba x^m dan koefisien tak tentu kali x^ pangkat s; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil memeriksa derajat polinom sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>C. Menyimpulkan sifat ortogonal</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menyimpulkan sifat ortogonal secara tepat dalam rangkaian ortogonalitas polinomial Legendre. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok menyimpulkan sifat ortogonal tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok menyimpulkan sifat ortogonal dalam ortogonalitas polinomial Legendre</li>
    <li>Kerangka: Bessel, Legendre (Rodrigues), Hermite, Laguerre, dan Chebyshev; dimensi hitung terkait: Picard-Lindelöf: Lipschitz menjamin keunikan garis fase stabil</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah menyimpulkan sifat ortogonal, dibaca persis dalam pakem cabang Persamaan Diferensial: Bessel, Legendre (Rodrigues), Hermite, Laguerre, dan Chebyshev. Unsur istilah yang menyusunnya (menyimpulkan sifat ortogonal) diurai lebih dulu, sebab kekeliruan pada ortogonalitas polinomial Legendre umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: PDP parabolik-eliptik-hiperbolik, d'Alembert, dan prinsip maksimum. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks menyimpulkan sifat ortogonal.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada menyimpulkan sifat ortogonal, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang ortogonalitas polinomial Legendre yang memuat menyimpulkan sifat ortogonal: diketahui dan ditanyakan ditulis lebih dulu, pakem matriks fundamental exp(At) dan Jordan memberi t e lambda t diterapkan pada menyimpulkan sifat ortogonal baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada menyimpulkan sifat ortogonal diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada menyimpulkan sifat ortogonal, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam ortogonalitas polinomial Legendre. Ruang subbab sebelumnya ("Memeriksa derajat polinom") dan subbab berikutnya ("Mencatat koefisien perluasan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Memeriksa derajat polinom" sebagai bekal masuk; tanpa bekal itu, menyimpulkan sifat ortogonal kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Mencatat koefisien perluasan", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Persamaan Diferensial, pokok ini bertumpu pada pakem Poincare-Bendixson bidang dua dan bifurkasi Hopf saddle-node dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>D. Mencatat koefisien perluasan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu mencatat koefisien perluasan secara tepat dalam rangkaian ortogonalitas polinomial Legendre. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok mencatat koefisien perluasan tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mencatat koefisien perluasan dalam ortogonalitas polinomial Legendre</li>
    <li>Kerangka: Laplace pergeseran e pangkat as, fungsi tangga, dan delta Dirac; kerangka kerja terkait: Picard-Lindelöf: Lipschitz menjamin keunikan garis fase stabil</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah mencatat koefisien perluasan, dibaca persis dalam pakem cabang Persamaan Diferensial: Cauchy-Euler coba x^m dan koefisien tak tentu kali x^ pangkat s. Unsur istilah yang menyusunnya (mencatat koefisien perluasan) diurai lebih dulu, sebab kekeliruan pada ortogonalitas polinomial Legendre umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: Bessel, Legendre (Rodrigues), Hermite, Laguerre, dan Chebyshev. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks mencatat koefisien perluasan.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada mencatat koefisien perluasan, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang ortogonalitas polinomial Legendre yang memuat mencatat koefisien perluasan: diketahui dan ditanyakan ditulis lebih dulu, pakem Wronskian dan identitas Abel, variasi parameter, reduksi orde diterapkan pada mencatat koefisien perluasan baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada mencatat koefisien perluasan diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada mencatat koefisien perluasan, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini ortogonalitas polinomial Legendre dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Menyimpulkan sifat ortogonal") dan subbab berikutnya ("Latihan menyusun polinom") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Menyimpulkan sifat ortogonal" sebagai bekal masuk; tanpa bekal itu, mencatat koefisien perluasan kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Latihan menyusun polinom", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Persamaan Diferensial, pokok ini bertumpu pada pakem kriteria Hurwitz bagian real negatif dan Lyapunov V dot negatif dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>E. Latihan menyusun polinom</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan latihan menyusun polinom secara tepat dalam rangkaian ortogonalitas polinomial Legendre. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok latihan menyusun polinom tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok latihan menyusun polinom dalam ortogonalitas polinomial Legendre</li>
    <li>Kerangka: matriks fundamental exp(At) dan Jordan memberi t e lambda t; dimensi hitung terkait: Picard-Lindelöf: Lipschitz menjamin keunikan garis fase stabil</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah latihan menyusun polinom, dibaca persis dalam pakem cabang Persamaan Diferensial: Bessel, Legendre (Rodrigues), Hermite, Laguerre, dan Chebyshev. Pembaca dikenalkan pada kosakata pokoknya — latihan menyusun polinom — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di ortogonalitas polinomial Legendre, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: Wronskian dan identitas Abel, variasi parameter, reduksi orde. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks latihan menyusun polinom.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada latihan menyusun polinom, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang ortogonalitas polinomial Legendre yang memuat latihan menyusun polinom: diketahui dan ditanyakan ditulis lebih dulu, pakem Poincare-Bendixson bidang dua dan bifurkasi Hopf saddle-node diterapkan pada latihan menyusun polinom baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada latihan menyusun polinom diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada latihan menyusun polinom, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam ortogonalitas polinomial Legendre. Ruang subbab sebelumnya ("Mencatat koefisien perluasan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mencatat koefisien perluasan" sebagai bekal masuk; tanpa bekal itu, latihan menyusun polinom kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal ortogonalitas polinomial Legendre untuk dipakai pada bab berikutnya, "Norma polinomial Legendre". Pada peta cabang Persamaan Diferensial, pokok ini bertumpu pada pakem Frobenius: selisih bulat memunculkan suku logaritma dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada latihan menyusun polinom ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (Wronskian dan identitas Abel, variasi parameter, reduksi orde); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

</details>

<details>
<summary><h2>Bab 7: Norma polinomial Legendre</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Persamaan Legendre dan Polinomial Ortogonal" (Bidang Matematika, cabang Persamaan Diferensial, kelompok 03. Solusi Deret dan Fungsi Spesial). Isi bab bergerak melalui contoh polinom Legendre; Memeriksa derajat polinom; Menyimpulkan sifat ortogonal; Mencatat koefisien perluasan. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan norma polinomial Legendre sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Contoh polinom Legendre</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan contoh polinom Legendre secara tepat dalam rangkaian norma polinomial Legendre. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok contoh polinom Legendre tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok contoh polinom Legendre dalam norma polinomial Legendre</li>
    <li>Kerangka: kriteria Hurwitz bagian real negatif dan Lyapunov V dot negatif; dimensi hitung terkait: Wronskian dan identitas Abel, variasi parameter, reduksi orde</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: contoh polinom Legendre dipahami mengikuti pakem cabang Persamaan Diferensial — Bessel, Legendre (Rodrigues), Hermite, Laguerre, dan Chebyshev. Istilah penyusunnya — contoh polinom Legendre — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam norma polinomial Legendre. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada contoh polinom Legendre bertumpu pada pakem cabang ini: Poincare-Bendixson bidang dua dan bifurkasi Hopf saddle-node. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal contoh polinom Legendre dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi norma polinomial Legendre diambil kasus yang memuat contoh polinom Legendre, lalu contoh polinom Legendre dikerjakan mengikuti pakem Wronskian dan identitas Abel, variasi parameter, reduksi orde sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data contoh polinom Legendre dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga contoh polinom Legendre harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini norma polinomial Legendre dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Memeriksa derajat polinom") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, contoh polinom Legendre meletakkan bekal bagi seluruh rangkaian norma polinomial Legendre. Ke depan, hasilnya diteruskan ke "Memeriksa derajat polinom", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Persamaan Diferensial, subbab ini menempati simpul yang menghubungkan norma polinomial Legendre dengan pakem persamaan eksak turunan parsial M terhadap y = N terhadap x; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>B. Memeriksa derajat polinom</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu memeriksa derajat polinom secara tepat dalam rangkaian norma polinomial Legendre. Pada akhir subbab, pembaca sanggup membedakan memeriksa derajat polinom dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam norma polinomial Legendre.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok memeriksa derajat polinom dalam norma polinomial Legendre</li>
    <li>Kerangka: Poincare-Bendixson bidang dua dan bifurkasi Hopf saddle-node; kerangka kerja terkait: Wronskian dan identitas Abel, variasi parameter, reduksi orde</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: memeriksa derajat polinom dipahami mengikuti pakem cabang Persamaan Diferensial — Bessel, Legendre (Rodrigues), Hermite, Laguerre, dan Chebyshev. Pembaca dikenalkan pada kosakata pokoknya — memeriksa derajat polinom — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di norma polinomial Legendre, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada memeriksa derajat polinom bertumpu pada pakem cabang ini: Frobenius: selisih bulat memunculkan suku logaritma. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal memeriksa derajat polinom dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi norma polinomial Legendre diambil kasus yang memuat memeriksa derajat polinom, lalu memeriksa derajat polinom dikerjakan mengikuti pakem PDP parabolik-eliptik-hiperbolik, d'Alembert, dan prinsip maksimum sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data memeriksa derajat polinom dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga memeriksa derajat polinom harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini norma polinomial Legendre dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Contoh polinom Legendre") dan subbab berikutnya ("Menyimpulkan sifat ortogonal") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Contoh polinom Legendre" sebagai bekal masuk; tanpa bekal itu, memeriksa derajat polinom kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Menyimpulkan sifat ortogonal", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Persamaan Diferensial, subbab ini menempati simpul yang menghubungkan norma polinomial Legendre dengan pakem matriks fundamental exp(At) dan Jordan memberi t e lambda t; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>C. Menyimpulkan sifat ortogonal</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menyimpulkan sifat ortogonal secara tepat dalam rangkaian norma polinomial Legendre. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil menyimpulkan sifat ortogonal dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok menyimpulkan sifat ortogonal dalam norma polinomial Legendre</li>
    <li>Kerangka: PDP parabolik-eliptik-hiperbolik, d'Alembert, dan prinsip maksimum; dimensi hitung terkait: Wronskian dan identitas Abel, variasi parameter, reduksi orde</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah menyimpulkan sifat ortogonal, dibaca persis dalam pakem cabang Persamaan Diferensial: Bessel, Legendre (Rodrigues), Hermite, Laguerre, dan Chebyshev. Unsur istilah yang menyusunnya (menyimpulkan sifat ortogonal) diurai lebih dulu, sebab kekeliruan pada norma polinomial Legendre umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: PDP parabolik-eliptik-hiperbolik, d'Alembert, dan prinsip maksimum. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks menyimpulkan sifat ortogonal.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada menyimpulkan sifat ortogonal, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang norma polinomial Legendre yang memuat menyimpulkan sifat ortogonal: diketahui dan ditanyakan ditulis lebih dulu, pakem matriks fundamental exp(At) dan Jordan memberi t e lambda t diterapkan pada menyimpulkan sifat ortogonal baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada menyimpulkan sifat ortogonal diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada menyimpulkan sifat ortogonal, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini norma polinomial Legendre dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Memeriksa derajat polinom") dan subbab berikutnya ("Mencatat koefisien perluasan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Memeriksa derajat polinom" sebagai bekal masuk; tanpa bekal itu, menyimpulkan sifat ortogonal kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Mencatat koefisien perluasan", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Persamaan Diferensial, pokok ini bertumpu pada pakem Poincare-Bendixson bidang dua dan bifurkasi Hopf saddle-node dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>D. Mencatat koefisien perluasan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu mencatat koefisien perluasan secara tepat dalam rangkaian norma polinomial Legendre. Pada akhir subbab, pembaca sanggup membedakan mencatat koefisien perluasan dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam norma polinomial Legendre.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mencatat koefisien perluasan dalam norma polinomial Legendre</li>
    <li>Kerangka: persamaan eksak turunan parsial M terhadap y = N terhadap x; kerangka kerja terkait: Cauchy-Euler coba x^m dan koefisien tak tentu kali x^ pangkat s</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti mencatat koefisien perluasan sebagaimana dirumuskan pakem cabang Persamaan Diferensial: Cauchy-Euler coba x^m dan koefisien tak tentu kali x^ pangkat s. Pembaca dikenalkan pada kosakata pokoknya — mencatat koefisien perluasan — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di norma polinomial Legendre, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur mencatat koefisien perluasan diringkas oleh pakem cabang berikut: Bessel, Legendre (Rodrigues), Hermite, Laguerre, dan Chebyshev. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi mencatat koefisien perluasan pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus mencatat koefisien perluasan dari awal sampai akhir: rumusan soal, penerapan pakem Frobenius: selisih bulat memunculkan suku logaritma pada mencatat koefisien perluasan, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data mencatat koefisien perluasan yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang mencatat koefisien perluasan dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini norma polinomial Legendre dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Menyimpulkan sifat ortogonal") dan subbab berikutnya ("Latihan menyusun polinom") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Menyimpulkan sifat ortogonal" sebagai bekal masuk; tanpa bekal itu, mencatat koefisien perluasan kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Latihan menyusun polinom", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Persamaan Diferensial ditopang oleh pakem matriks fundamental exp(At) dan Jordan memberi t e lambda t; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil mencatat koefisien perluasan sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>E. Latihan menyusun polinom</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan latihan menyusun polinom secara tepat dalam rangkaian norma polinomial Legendre. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai latihan menyusun polinom — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok latihan menyusun polinom dalam norma polinomial Legendre</li>
    <li>Kerangka: Bernoulli substitusi v = y^(1-n) dan Riccati solusi khusus; dimensi hitung terkait: Cauchy-Euler coba x^m dan koefisien tak tentu kali x^ pangkat s</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti latihan menyusun polinom sebagaimana dirumuskan pakem cabang Persamaan Diferensial: Bessel, Legendre (Rodrigues), Hermite, Laguerre, dan Chebyshev. Pembaca dikenalkan pada kosakata pokoknya — latihan menyusun polinom — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di norma polinomial Legendre, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur latihan menyusun polinom diringkas oleh pakem cabang berikut: Laplace pergeseran e pangkat as, fungsi tangga, dan delta Dirac. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi latihan menyusun polinom pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus latihan menyusun polinom dari awal sampai akhir: rumusan soal, penerapan pakem persamaan eksak turunan parsial M terhadap y = N terhadap x pada latihan menyusun polinom, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data latihan menyusun polinom yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang latihan menyusun polinom dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam norma polinomial Legendre. Ruang subbab sebelumnya ("Mencatat koefisien perluasan") dan subbab berikutnya ("Memeriksa derajat") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mencatat koefisien perluasan" sebagai bekal masuk; tanpa bekal itu, latihan menyusun polinom kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Memeriksa derajat", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Persamaan Diferensial ditopang oleh pakem Wronskian dan identitas Abel, variasi parameter, reduksi orde; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil latihan menyusun polinom sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada latihan menyusun polinom rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam norma polinomial Legendre. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem Laplace pergeseran e pangkat as, fungsi tangga, dan delta Dirac, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>F. Memeriksa derajat</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu memeriksa derajat secara tepat dalam rangkaian norma polinomial Legendre. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai memeriksa derajat — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok memeriksa derajat dalam norma polinomial Legendre</li>
    <li>Kerangka: Picard-Lindelöf: Lipschitz menjamin keunikan garis fase stabil; kerangka kerja terkait: Cauchy-Euler coba x^m dan koefisien tak tentu kali x^ pangkat s</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah memeriksa derajat, dibaca persis dalam pakem cabang Persamaan Diferensial: Bessel, Legendre (Rodrigues), Hermite, Laguerre, dan Chebyshev. Unsur istilah yang menyusunnya (memeriksa derajat) diurai lebih dulu, sebab kekeliruan pada norma polinomial Legendre umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: Frobenius: selisih bulat memunculkan suku logaritma. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks memeriksa derajat.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada memeriksa derajat, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang norma polinomial Legendre yang memuat memeriksa derajat: diketahui dan ditanyakan ditulis lebih dulu, pakem matriks fundamental exp(At) dan Jordan memberi t e lambda t diterapkan pada memeriksa derajat baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada memeriksa derajat diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada memeriksa derajat, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini norma polinomial Legendre dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Latihan menyusun polinom") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Latihan menyusun polinom" sebagai bekal masuk; tanpa bekal itu, memeriksa derajat kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal norma polinomial Legendre untuk dipakai pada bab berikutnya, "Perluasan fungsi dengan polinomial Legendre". Pada peta cabang Persamaan Diferensial, pokok ini bertumpu pada pakem Laplace pergeseran e pangkat as, fungsi tangga, dan delta Dirac dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 8: Perluasan fungsi dengan polinomial Legendre</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Persamaan Legendre dan Polinomial Ortogonal" (Bidang Matematika, cabang Persamaan Diferensial, kelompok 03. Solusi Deret dan Fungsi Spesial). Isi bab bergerak melalui contoh polinom Legendre; Memeriksa derajat polinom; Menyimpulkan sifat ortogonal; Mencatat koefisien perluasan. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan perluasan fungsi dengan polinomial Legendre sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Contoh polinom Legendre</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan contoh polinom Legendre secara tepat dalam rangkaian perluasan fungsi dengan polinomial Legendre. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok contoh polinom Legendre tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok contoh polinom Legendre dalam perluasan fungsi dengan polinomial Legendre</li>
    <li>Kerangka: Wronskian dan identitas Abel, variasi parameter, reduksi orde; dimensi hitung terkait: Frobenius: selisih bulat memunculkan suku logaritma</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: contoh polinom Legendre dipahami mengikuti pakem cabang Persamaan Diferensial — Laplace pergeseran e pangkat as, fungsi tangga, dan delta Dirac. Pembaca dikenalkan pada kosakata pokoknya — contoh polinom Legendre — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di perluasan fungsi dengan polinomial Legendre, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada contoh polinom Legendre bertumpu pada pakem cabang ini: Bessel, Legendre (Rodrigues), Hermite, Laguerre, dan Chebyshev. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal contoh polinom Legendre dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi perluasan fungsi dengan polinomial Legendre diambil kasus yang memuat contoh polinom Legendre, lalu contoh polinom Legendre dikerjakan mengikuti pakem Cauchy-Euler coba x^m dan koefisien tak tentu kali x^ pangkat s sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data contoh polinom Legendre dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga contoh polinom Legendre harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam perluasan fungsi dengan polinomial Legendre. Ruang subbab berikutnya ("Memeriksa derajat polinom") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, contoh polinom Legendre meletakkan bekal bagi seluruh rangkaian perluasan fungsi dengan polinomial Legendre. Ke depan, hasilnya diteruskan ke "Memeriksa derajat polinom", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Persamaan Diferensial, subbab ini menempati simpul yang menghubungkan perluasan fungsi dengan polinomial Legendre dengan pakem kriteria Hurwitz bagian real negatif dan Lyapunov V dot negatif; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>B. Memeriksa derajat polinom</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu memeriksa derajat polinom secara tepat dalam rangkaian perluasan fungsi dengan polinomial Legendre. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok memeriksa derajat polinom tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok memeriksa derajat polinom dalam perluasan fungsi dengan polinomial Legendre</li>
    <li>Kerangka: Cauchy-Euler coba x^m dan koefisien tak tentu kali x^ pangkat s; kerangka kerja terkait: Frobenius: selisih bulat memunculkan suku logaritma</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti memeriksa derajat polinom sebagaimana dirumuskan pakem cabang Persamaan Diferensial: Laplace pergeseran e pangkat as, fungsi tangga, dan delta Dirac. Pembaca dikenalkan pada kosakata pokoknya — memeriksa derajat polinom — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di perluasan fungsi dengan polinomial Legendre, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur memeriksa derajat polinom diringkas oleh pakem cabang berikut: Bessel, Legendre (Rodrigues), Hermite, Laguerre, dan Chebyshev. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi memeriksa derajat polinom pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus memeriksa derajat polinom dari awal sampai akhir: rumusan soal, penerapan pakem persamaan eksak turunan parsial M terhadap y = N terhadap x pada memeriksa derajat polinom, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data memeriksa derajat polinom yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang memeriksa derajat polinom dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam perluasan fungsi dengan polinomial Legendre. Ruang subbab sebelumnya ("Contoh polinom Legendre") dan subbab berikutnya ("Menyimpulkan sifat ortogonal") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Contoh polinom Legendre" sebagai bekal masuk; tanpa bekal itu, memeriksa derajat polinom kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Menyimpulkan sifat ortogonal", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Persamaan Diferensial ditopang oleh pakem Frobenius: selisih bulat memunculkan suku logaritma; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil memeriksa derajat polinom sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>C. Menyimpulkan sifat ortogonal</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menyimpulkan sifat ortogonal secara tepat dalam rangkaian perluasan fungsi dengan polinomial Legendre. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok menyimpulkan sifat ortogonal tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok menyimpulkan sifat ortogonal dalam perluasan fungsi dengan polinomial Legendre</li>
    <li>Kerangka: Frobenius: selisih bulat memunculkan suku logaritma; dimensi hitung terkait: Frobenius: selisih bulat memunculkan suku logaritma</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: menyimpulkan sifat ortogonal dipahami mengikuti pakem cabang Persamaan Diferensial — Bessel, Legendre (Rodrigues), Hermite, Laguerre, dan Chebyshev. Pembaca dikenalkan pada kosakata pokoknya — menyimpulkan sifat ortogonal — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di perluasan fungsi dengan polinomial Legendre, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada menyimpulkan sifat ortogonal bertumpu pada pakem cabang ini: Laplace pergeseran e pangkat as, fungsi tangga, dan delta Dirac. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal menyimpulkan sifat ortogonal dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi perluasan fungsi dengan polinomial Legendre diambil kasus yang memuat menyimpulkan sifat ortogonal, lalu menyimpulkan sifat ortogonal dikerjakan mengikuti pakem PDP parabolik-eliptik-hiperbolik, d'Alembert, dan prinsip maksimum sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data menyimpulkan sifat ortogonal dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga menyimpulkan sifat ortogonal harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam perluasan fungsi dengan polinomial Legendre. Ruang subbab sebelumnya ("Memeriksa derajat polinom") dan subbab berikutnya ("Mencatat koefisien perluasan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Memeriksa derajat polinom" sebagai bekal masuk; tanpa bekal itu, menyimpulkan sifat ortogonal kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Mencatat koefisien perluasan", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Persamaan Diferensial, subbab ini menempati simpul yang menghubungkan perluasan fungsi dengan polinomial Legendre dengan pakem matriks fundamental exp(At) dan Jordan memberi t e lambda t; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>D. Mencatat koefisien perluasan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu mencatat koefisien perluasan secara tepat dalam rangkaian perluasan fungsi dengan polinomial Legendre. Pada akhir subbab, pembaca sanggup membedakan mencatat koefisien perluasan dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam perluasan fungsi dengan polinomial Legendre.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mencatat koefisien perluasan dalam perluasan fungsi dengan polinomial Legendre</li>
    <li>Kerangka: Bessel, Legendre (Rodrigues), Hermite, Laguerre, dan Chebyshev; kerangka kerja terkait: Bessel, Legendre (Rodrigues), Hermite, Laguerre, dan Chebyshev</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah mencatat koefisien perluasan, dibaca persis dalam pakem cabang Persamaan Diferensial: Cauchy-Euler coba x^m dan koefisien tak tentu kali x^ pangkat s. Unsur istilah yang menyusunnya (mencatat koefisien perluasan) diurai lebih dulu, sebab kekeliruan pada perluasan fungsi dengan polinomial Legendre umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: Laplace pergeseran e pangkat as, fungsi tangga, dan delta Dirac. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks mencatat koefisien perluasan.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada mencatat koefisien perluasan, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang perluasan fungsi dengan polinomial Legendre yang memuat mencatat koefisien perluasan: diketahui dan ditanyakan ditulis lebih dulu, pakem Bessel, Legendre (Rodrigues), Hermite, Laguerre, dan Chebyshev diterapkan pada mencatat koefisien perluasan baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada mencatat koefisien perluasan diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada mencatat koefisien perluasan, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam perluasan fungsi dengan polinomial Legendre. Ruang subbab sebelumnya ("Menyimpulkan sifat ortogonal") dan subbab berikutnya ("Memeriksa derajat") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Menyimpulkan sifat ortogonal" sebagai bekal masuk; tanpa bekal itu, mencatat koefisien perluasan kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Memeriksa derajat", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Persamaan Diferensial, pokok ini bertumpu pada pakem Poincare-Bendixson bidang dua dan bifurkasi Hopf saddle-node dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>E. Memeriksa derajat</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu memeriksa derajat secara tepat dalam rangkaian perluasan fungsi dengan polinomial Legendre. Pada akhir subbab, pembaca sanggup membedakan memeriksa derajat dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam perluasan fungsi dengan polinomial Legendre.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok memeriksa derajat dalam perluasan fungsi dengan polinomial Legendre</li>
    <li>Kerangka: Laplace pergeseran e pangkat as, fungsi tangga, dan delta Dirac; dimensi hitung terkait: Bessel, Legendre (Rodrigues), Hermite, Laguerre, dan Chebyshev</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti memeriksa derajat sebagaimana dirumuskan pakem cabang Persamaan Diferensial: Bessel, Legendre (Rodrigues), Hermite, Laguerre, dan Chebyshev. Pembaca dikenalkan pada kosakata pokoknya — memeriksa derajat — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di perluasan fungsi dengan polinomial Legendre, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur memeriksa derajat diringkas oleh pakem cabang berikut: Laplace pergeseran e pangkat as, fungsi tangga, dan delta Dirac. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi memeriksa derajat pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus memeriksa derajat dari awal sampai akhir: rumusan soal, penerapan pakem Poincare-Bendixson bidang dua dan bifurkasi Hopf saddle-node pada memeriksa derajat, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data memeriksa derajat yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang memeriksa derajat dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam perluasan fungsi dengan polinomial Legendre. Ruang subbab sebelumnya ("Mencatat koefisien perluasan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mencatat koefisien perluasan" sebagai bekal masuk; tanpa bekal itu, memeriksa derajat kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal perluasan fungsi dengan polinomial Legendre untuk dipakai pada bab berikutnya, "Fungsi Legendre jenis kedua". Kedudukan subbab ini pada cabang Persamaan Diferensial ditopang oleh pakem Wronskian dan identitas Abel, variasi parameter, reduksi orde; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil memeriksa derajat sebagai bahan mentahnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 9: Fungsi Legendre jenis kedua</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Persamaan Legendre dan Polinomial Ortogonal" (Bidang Matematika, cabang Persamaan Diferensial, kelompok 03. Solusi Deret dan Fungsi Spesial). Isi bab bergerak melalui contoh polinom Legendre; Memeriksa derajat polinom; Menyimpulkan sifat ortogonal; Mencatat koefisien perluasan. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan fungsi Legendre jenis kedua sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Contoh polinom Legendre</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan contoh polinom Legendre secara tepat dalam rangkaian fungsi Legendre jenis kedua. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai contoh polinom Legendre — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok contoh polinom Legendre dalam fungsi Legendre jenis kedua</li>
    <li>Kerangka: matriks fundamental exp(At) dan Jordan memberi t e lambda t; dimensi hitung terkait: Bessel, Legendre (Rodrigues), Hermite, Laguerre, dan Chebyshev</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti contoh polinom Legendre sebagaimana dirumuskan pakem cabang Persamaan Diferensial: Laplace pergeseran e pangkat as, fungsi tangga, dan delta Dirac. Unsur istilah yang menyusunnya (contoh polinom Legendre) diurai lebih dulu, sebab kekeliruan pada fungsi Legendre jenis kedua umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur contoh polinom Legendre diringkas oleh pakem cabang berikut: Bessel, Legendre (Rodrigues), Hermite, Laguerre, dan Chebyshev. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi contoh polinom Legendre pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus contoh polinom Legendre dari awal sampai akhir: rumusan soal, penerapan pakem Wronskian dan identitas Abel, variasi parameter, reduksi orde pada contoh polinom Legendre, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data contoh polinom Legendre yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang contoh polinom Legendre dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam fungsi Legendre jenis kedua. Ruang subbab berikutnya ("Memeriksa derajat polinom") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, contoh polinom Legendre meletakkan bekal bagi seluruh rangkaian fungsi Legendre jenis kedua. Ke depan, hasilnya diteruskan ke "Memeriksa derajat polinom", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Persamaan Diferensial ditopang oleh pakem Cauchy-Euler coba x^m dan koefisien tak tentu kali x^ pangkat s; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil contoh polinom Legendre sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>B. Memeriksa derajat polinom</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu memeriksa derajat polinom secara tepat dalam rangkaian fungsi Legendre jenis kedua. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok memeriksa derajat polinom tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok memeriksa derajat polinom dalam fungsi Legendre jenis kedua</li>
    <li>Kerangka: kriteria Hurwitz bagian real negatif dan Lyapunov V dot negatif; kerangka kerja terkait: Laplace pergeseran e pangkat as, fungsi tangga, dan delta Dirac</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah memeriksa derajat polinom, dibaca persis dalam pakem cabang Persamaan Diferensial: Laplace pergeseran e pangkat as, fungsi tangga, dan delta Dirac. Istilah penyusunnya — memeriksa derajat polinom — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam fungsi Legendre jenis kedua. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: Bessel, Legendre (Rodrigues), Hermite, Laguerre, dan Chebyshev. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks memeriksa derajat polinom.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada memeriksa derajat polinom, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang fungsi Legendre jenis kedua yang memuat memeriksa derajat polinom: diketahui dan ditanyakan ditulis lebih dulu, pakem Picard-Lindelöf: Lipschitz menjamin keunikan garis fase stabil diterapkan pada memeriksa derajat polinom baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada memeriksa derajat polinom diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada memeriksa derajat polinom, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam fungsi Legendre jenis kedua. Ruang subbab sebelumnya ("Contoh polinom Legendre") dan subbab berikutnya ("Menyimpulkan sifat ortogonal") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Contoh polinom Legendre" sebagai bekal masuk; tanpa bekal itu, memeriksa derajat polinom kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Menyimpulkan sifat ortogonal", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Persamaan Diferensial, pokok ini bertumpu pada pakem Bernoulli substitusi v = y^(1-n) dan Riccati solusi khusus dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>C. Menyimpulkan sifat ortogonal</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menyimpulkan sifat ortogonal secara tepat dalam rangkaian fungsi Legendre jenis kedua. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok menyimpulkan sifat ortogonal tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok menyimpulkan sifat ortogonal dalam fungsi Legendre jenis kedua</li>
    <li>Kerangka: Poincare-Bendixson bidang dua dan bifurkasi Hopf saddle-node; dimensi hitung terkait: Laplace pergeseran e pangkat as, fungsi tangga, dan delta Dirac</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: menyimpulkan sifat ortogonal dipahami mengikuti pakem cabang Persamaan Diferensial — Bessel, Legendre (Rodrigues), Hermite, Laguerre, dan Chebyshev. Unsur istilah yang menyusunnya (menyimpulkan sifat ortogonal) diurai lebih dulu, sebab kekeliruan pada fungsi Legendre jenis kedua umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada menyimpulkan sifat ortogonal bertumpu pada pakem cabang ini: Laplace pergeseran e pangkat as, fungsi tangga, dan delta Dirac. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal menyimpulkan sifat ortogonal dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi fungsi Legendre jenis kedua diambil kasus yang memuat menyimpulkan sifat ortogonal, lalu menyimpulkan sifat ortogonal dikerjakan mengikuti pakem persamaan eksak turunan parsial M terhadap y = N terhadap x sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data menyimpulkan sifat ortogonal dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga menyimpulkan sifat ortogonal harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam fungsi Legendre jenis kedua. Ruang subbab sebelumnya ("Memeriksa derajat polinom") dan subbab berikutnya ("Mencatat koefisien perluasan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Memeriksa derajat polinom" sebagai bekal masuk; tanpa bekal itu, menyimpulkan sifat ortogonal kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Mencatat koefisien perluasan", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Persamaan Diferensial, subbab ini menempati simpul yang menghubungkan fungsi Legendre jenis kedua dengan pakem Bernoulli substitusi v = y^(1-n) dan Riccati solusi khusus; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>D. Mencatat koefisien perluasan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu mencatat koefisien perluasan secara tepat dalam rangkaian fungsi Legendre jenis kedua. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai mencatat koefisien perluasan — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mencatat koefisien perluasan dalam fungsi Legendre jenis kedua</li>
    <li>Kerangka: PDP parabolik-eliptik-hiperbolik, d'Alembert, dan prinsip maksimum; kerangka kerja terkait: Laplace pergeseran e pangkat as, fungsi tangga, dan delta Dirac</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: mencatat koefisien perluasan dipahami mengikuti pakem cabang Persamaan Diferensial — Bessel, Legendre (Rodrigues), Hermite, Laguerre, dan Chebyshev. Istilah penyusunnya — mencatat koefisien perluasan — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam fungsi Legendre jenis kedua. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada mencatat koefisien perluasan bertumpu pada pakem cabang ini: Cauchy-Euler coba x^m dan koefisien tak tentu kali x^ pangkat s. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal mencatat koefisien perluasan dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi fungsi Legendre jenis kedua diambil kasus yang memuat mencatat koefisien perluasan, lalu mencatat koefisien perluasan dikerjakan mengikuti pakem Laplace pergeseran e pangkat as, fungsi tangga, dan delta Dirac sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data mencatat koefisien perluasan dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga mencatat koefisien perluasan harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam fungsi Legendre jenis kedua. Ruang subbab sebelumnya ("Menyimpulkan sifat ortogonal") dan subbab berikutnya ("Latihan menyusun polinom") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Menyimpulkan sifat ortogonal" sebagai bekal masuk; tanpa bekal itu, mencatat koefisien perluasan kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Latihan menyusun polinom", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Persamaan Diferensial, subbab ini menempati simpul yang menghubungkan fungsi Legendre jenis kedua dengan pakem Bernoulli substitusi v = y^(1-n) dan Riccati solusi khusus; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada mencatat koefisien perluasan, kekeliruan khas pembaca adalah tertukar antara mencatat koefisien perluasan dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>E. Latihan menyusun polinom</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan latihan menyusun polinom secara tepat dalam rangkaian fungsi Legendre jenis kedua. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil latihan menyusun polinom dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok latihan menyusun polinom dalam fungsi Legendre jenis kedua</li>
    <li>Kerangka: persamaan eksak turunan parsial M terhadap y = N terhadap x; dimensi hitung terkait: matriks fundamental exp(At) dan Jordan memberi t e lambda t</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah latihan menyusun polinom, dibaca persis dalam pakem cabang Persamaan Diferensial: Laplace pergeseran e pangkat as, fungsi tangga, dan delta Dirac. Pembaca dikenalkan pada kosakata pokoknya — latihan menyusun polinom — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di fungsi Legendre jenis kedua, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: Bessel, Legendre (Rodrigues), Hermite, Laguerre, dan Chebyshev. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks latihan menyusun polinom.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada latihan menyusun polinom, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang fungsi Legendre jenis kedua yang memuat latihan menyusun polinom: diketahui dan ditanyakan ditulis lebih dulu, pakem Wronskian dan identitas Abel, variasi parameter, reduksi orde diterapkan pada latihan menyusun polinom baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada latihan menyusun polinom diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada latihan menyusun polinom, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam fungsi Legendre jenis kedua. Ruang subbab sebelumnya ("Mencatat koefisien perluasan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mencatat koefisien perluasan" sebagai bekal masuk; tanpa bekal itu, latihan menyusun polinom kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal fungsi Legendre jenis kedua untuk dipakai pada bab berikutnya, "Legendre terasosiasi". Pada peta cabang Persamaan Diferensial, pokok ini bertumpu pada pakem PDP parabolik-eliptik-hiperbolik, d'Alembert, dan prinsip maksimum dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada latihan menyusun polinom ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (Bessel, Legendre (Rodrigues), Hermite, Laguerre, dan Chebyshev); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

</details>

<details>
<summary><h2>Bab 10: Legendre terasosiasi</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Persamaan Legendre dan Polinomial Ortogonal" (Bidang Matematika, cabang Persamaan Diferensial, kelompok 03. Solusi Deret dan Fungsi Spesial). Isi bab bergerak melalui contoh polinom Legendre; Memeriksa derajat polinom; Menyimpulkan sifat ortogonal; Memeriksa sifat ortogonal. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan legendre terasosiasi sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Contoh polinom Legendre</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan contoh polinom Legendre secara tepat dalam rangkaian legendre terasosiasi. Pada akhir subbab, pembaca sanggup membedakan contoh polinom Legendre dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam legendre terasosiasi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok contoh polinom Legendre dalam legendre terasosiasi</li>
    <li>Kerangka: Bernoulli substitusi v = y^(1-n) dan Riccati solusi khusus; dimensi hitung terkait: matriks fundamental exp(At) dan Jordan memberi t e lambda t</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti contoh polinom Legendre sebagaimana dirumuskan pakem cabang Persamaan Diferensial: Bessel, Legendre (Rodrigues), Hermite, Laguerre, dan Chebyshev. Istilah penyusunnya — contoh polinom Legendre — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam legendre terasosiasi. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur contoh polinom Legendre diringkas oleh pakem cabang berikut: Frobenius: selisih bulat memunculkan suku logaritma. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi contoh polinom Legendre pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus contoh polinom Legendre dari awal sampai akhir: rumusan soal, penerapan pakem Bernoulli substitusi v = y^(1-n) dan Riccati solusi khusus pada contoh polinom Legendre, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data contoh polinom Legendre yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang contoh polinom Legendre dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini legendre terasosiasi dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Memeriksa derajat polinom") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, contoh polinom Legendre meletakkan bekal bagi seluruh rangkaian legendre terasosiasi. Ke depan, hasilnya diteruskan ke "Memeriksa derajat polinom", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Persamaan Diferensial ditopang oleh pakem matriks fundamental exp(At) dan Jordan memberi t e lambda t; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil contoh polinom Legendre sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>B. Memeriksa derajat polinom</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu memeriksa derajat polinom secara tepat dalam rangkaian legendre terasosiasi. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai memeriksa derajat polinom — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok memeriksa derajat polinom dalam legendre terasosiasi</li>
    <li>Kerangka: Picard-Lindelöf: Lipschitz menjamin keunikan garis fase stabil; kerangka kerja terkait: matriks fundamental exp(At) dan Jordan memberi t e lambda t</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti memeriksa derajat polinom sebagaimana dirumuskan pakem cabang Persamaan Diferensial: Bessel, Legendre (Rodrigues), Hermite, Laguerre, dan Chebyshev. Unsur istilah yang menyusunnya (memeriksa derajat polinom) diurai lebih dulu, sebab kekeliruan pada legendre terasosiasi umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur memeriksa derajat polinom diringkas oleh pakem cabang berikut: matriks fundamental exp(At) dan Jordan memberi t e lambda t. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi memeriksa derajat polinom pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus memeriksa derajat polinom dari awal sampai akhir: rumusan soal, penerapan pakem Wronskian dan identitas Abel, variasi parameter, reduksi orde pada memeriksa derajat polinom, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data memeriksa derajat polinom yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang memeriksa derajat polinom dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini legendre terasosiasi dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Contoh polinom Legendre") dan subbab berikutnya ("Menyimpulkan sifat ortogonal") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Contoh polinom Legendre" sebagai bekal masuk; tanpa bekal itu, memeriksa derajat polinom kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Menyimpulkan sifat ortogonal", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Persamaan Diferensial ditopang oleh pakem PDP parabolik-eliptik-hiperbolik, d'Alembert, dan prinsip maksimum; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil memeriksa derajat polinom sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>C. Menyimpulkan sifat ortogonal</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menyimpulkan sifat ortogonal secara tepat dalam rangkaian legendre terasosiasi. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil menyimpulkan sifat ortogonal dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok menyimpulkan sifat ortogonal dalam legendre terasosiasi</li>
    <li>Kerangka: Wronskian dan identitas Abel, variasi parameter, reduksi orde; dimensi hitung terkait: kriteria Hurwitz bagian real negatif dan Lyapunov V dot negatif</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti menyimpulkan sifat ortogonal sebagaimana dirumuskan pakem cabang Persamaan Diferensial: Bessel, Legendre (Rodrigues), Hermite, Laguerre, dan Chebyshev. Unsur istilah yang menyusunnya (menyimpulkan sifat ortogonal) diurai lebih dulu, sebab kekeliruan pada legendre terasosiasi umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur menyimpulkan sifat ortogonal diringkas oleh pakem cabang berikut: persamaan eksak turunan parsial M terhadap y = N terhadap x. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi menyimpulkan sifat ortogonal pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus menyimpulkan sifat ortogonal dari awal sampai akhir: rumusan soal, penerapan pakem matriks fundamental exp(At) dan Jordan memberi t e lambda t pada menyimpulkan sifat ortogonal, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data menyimpulkan sifat ortogonal yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang menyimpulkan sifat ortogonal dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam legendre terasosiasi. Ruang subbab sebelumnya ("Memeriksa derajat polinom") dan subbab berikutnya ("Memeriksa sifat ortogonal") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Memeriksa derajat polinom" sebagai bekal masuk; tanpa bekal itu, menyimpulkan sifat ortogonal kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Memeriksa sifat ortogonal", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Persamaan Diferensial ditopang oleh pakem PDP parabolik-eliptik-hiperbolik, d'Alembert, dan prinsip maksimum; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil menyimpulkan sifat ortogonal sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada menyimpulkan sifat ortogonal rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam legendre terasosiasi. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem persamaan eksak turunan parsial M terhadap y = N terhadap x, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>D. Memeriksa sifat ortogonal</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu memeriksa sifat ortogonal secara tepat dalam rangkaian legendre terasosiasi. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai memeriksa sifat ortogonal — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok memeriksa sifat ortogonal dalam legendre terasosiasi</li>
    <li>Kerangka: Cauchy-Euler coba x^m dan koefisien tak tentu kali x^ pangkat s; kerangka kerja terkait: kriteria Hurwitz bagian real negatif dan Lyapunov V dot negatif</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah memeriksa sifat ortogonal, dibaca persis dalam pakem cabang Persamaan Diferensial: Bessel, Legendre (Rodrigues), Hermite, Laguerre, dan Chebyshev. Istilah penyusunnya — memeriksa sifat ortogonal — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam legendre terasosiasi. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: Laplace pergeseran e pangkat as, fungsi tangga, dan delta Dirac. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks memeriksa sifat ortogonal.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada memeriksa sifat ortogonal, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang legendre terasosiasi yang memuat memeriksa sifat ortogonal: diketahui dan ditanyakan ditulis lebih dulu, pakem kriteria Hurwitz bagian real negatif dan Lyapunov V dot negatif diterapkan pada memeriksa sifat ortogonal baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada memeriksa sifat ortogonal diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada memeriksa sifat ortogonal, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam legendre terasosiasi. Ruang subbab sebelumnya ("Menyimpulkan sifat ortogonal") dan subbab berikutnya ("Latihan menyusun polinom") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Menyimpulkan sifat ortogonal" sebagai bekal masuk; tanpa bekal itu, memeriksa sifat ortogonal kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Latihan menyusun polinom", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Persamaan Diferensial, pokok ini bertumpu pada pakem Picard-Lindelöf: Lipschitz menjamin keunikan garis fase stabil dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>E. Latihan menyusun polinom</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan latihan menyusun polinom secara tepat dalam rangkaian legendre terasosiasi. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai latihan menyusun polinom — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok latihan menyusun polinom dalam legendre terasosiasi</li>
    <li>Kerangka: Frobenius: selisih bulat memunculkan suku logaritma; dimensi hitung terkait: kriteria Hurwitz bagian real negatif dan Lyapunov V dot negatif</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: latihan menyusun polinom dipahami mengikuti pakem cabang Persamaan Diferensial — Bessel, Legendre (Rodrigues), Hermite, Laguerre, dan Chebyshev. Pembaca dikenalkan pada kosakata pokoknya — latihan menyusun polinom — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di legendre terasosiasi, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada latihan menyusun polinom bertumpu pada pakem cabang ini: Frobenius: selisih bulat memunculkan suku logaritma. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal latihan menyusun polinom dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi legendre terasosiasi diambil kasus yang memuat latihan menyusun polinom, lalu latihan menyusun polinom dikerjakan mengikuti pakem Bernoulli substitusi v = y^(1-n) dan Riccati solusi khusus sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data latihan menyusun polinom dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga latihan menyusun polinom harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam legendre terasosiasi. Ruang subbab sebelumnya ("Memeriksa sifat ortogonal") dan subbab berikutnya ("Memeriksa derajat") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Memeriksa sifat ortogonal" sebagai bekal masuk; tanpa bekal itu, latihan menyusun polinom kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Memeriksa derajat", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Persamaan Diferensial, subbab ini menempati simpul yang menghubungkan legendre terasosiasi dengan pakem Poincare-Bendixson bidang dua dan bifurkasi Hopf saddle-node; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada latihan menyusun polinom, kekeliruan khas pembaca adalah tertukar antara latihan menyusun polinom dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>F. Memeriksa derajat</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu memeriksa derajat secara tepat dalam rangkaian legendre terasosiasi. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai memeriksa derajat — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok memeriksa derajat dalam legendre terasosiasi</li>
    <li>Kerangka: Bessel, Legendre (Rodrigues), Hermite, Laguerre, dan Chebyshev; kerangka kerja terkait: Poincare-Bendixson bidang dua dan bifurkasi Hopf saddle-node</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah memeriksa derajat, dibaca persis dalam pakem cabang Persamaan Diferensial: Bessel, Legendre (Rodrigues), Hermite, Laguerre, dan Chebyshev. Pembaca dikenalkan pada kosakata pokoknya — memeriksa derajat — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di legendre terasosiasi, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: Bernoulli substitusi v = y^(1-n) dan Riccati solusi khusus. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks memeriksa derajat.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada memeriksa derajat, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang legendre terasosiasi yang memuat memeriksa derajat: diketahui dan ditanyakan ditulis lebih dulu, pakem persamaan eksak turunan parsial M terhadap y = N terhadap x diterapkan pada memeriksa derajat baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada memeriksa derajat diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada memeriksa derajat, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam legendre terasosiasi. Ruang subbab sebelumnya ("Latihan menyusun polinom") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Latihan menyusun polinom" sebagai bekal masuk; tanpa bekal itu, memeriksa derajat kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal legendre terasosiasi untuk dipakai pada bab berikutnya, "Tabel polinomial Legendre". Pada peta cabang Persamaan Diferensial, pokok ini bertumpu pada pakem Frobenius: selisih bulat memunculkan suku logaritma dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada memeriksa derajat ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (Bernoulli substitusi v = y^(1-n) dan Riccati solusi khusus); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

</details>

<details>
<summary><h2>Bab 11: Tabel polinomial Legendre</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Persamaan Legendre dan Polinomial Ortogonal" (Bidang Matematika, cabang Persamaan Diferensial, kelompok 03. Solusi Deret dan Fungsi Spesial). Isi bab bergerak melalui kolom tingkat; Kolom bentuk; Contoh pengisian; Memeriksa derajat polinom. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan tabel polinomial Legendre sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Kolom tingkat</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan kolom tingkat secara tepat dalam rangkaian tabel polinomial Legendre. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai kolom tingkat — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok kolom tingkat dalam tabel polinomial Legendre</li>
    <li>Kerangka: Laplace pergeseran e pangkat as, fungsi tangga, dan delta Dirac; dimensi hitung terkait: Poincare-Bendixson bidang dua dan bifurkasi Hopf saddle-node</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: kolom tingkat dipahami mengikuti pakem cabang Persamaan Diferensial — Bessel, Legendre (Rodrigues), Hermite, Laguerre, dan Chebyshev. Pembaca dikenalkan pada kosakata pokoknya — kolom tingkat — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di tabel polinomial Legendre, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada kolom tingkat bertumpu pada pakem cabang ini: Wronskian dan identitas Abel, variasi parameter, reduksi orde. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal kolom tingkat dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi tabel polinomial Legendre diambil kasus yang memuat kolom tingkat, lalu kolom tingkat dikerjakan mengikuti pakem Bernoulli substitusi v = y^(1-n) dan Riccati solusi khusus sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data kolom tingkat dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga kolom tingkat harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam tabel polinomial Legendre. Ruang subbab berikutnya ("Kolom bentuk") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, kolom tingkat meletakkan bekal bagi seluruh rangkaian tabel polinomial Legendre. Ke depan, hasilnya diteruskan ke "Kolom bentuk", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Persamaan Diferensial, subbab ini menempati simpul yang menghubungkan tabel polinomial Legendre dengan pakem Cauchy-Euler coba x^m dan koefisien tak tentu kali x^ pangkat s; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>B. Kolom bentuk</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan kolom bentuk secara tepat dalam rangkaian tabel polinomial Legendre. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok kolom bentuk tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok kolom bentuk dalam tabel polinomial Legendre</li>
    <li>Kerangka: matriks fundamental exp(At) dan Jordan memberi t e lambda t; kerangka kerja terkait: Poincare-Bendixson bidang dua dan bifurkasi Hopf saddle-node</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah kolom bentuk, dibaca persis dalam pakem cabang Persamaan Diferensial: Bessel, Legendre (Rodrigues), Hermite, Laguerre, dan Chebyshev. Unsur istilah yang menyusunnya (kolom bentuk) diurai lebih dulu, sebab kekeliruan pada tabel polinomial Legendre umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: Frobenius: selisih bulat memunculkan suku logaritma. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks kolom bentuk.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada kolom bentuk, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang tabel polinomial Legendre yang memuat kolom bentuk: diketahui dan ditanyakan ditulis lebih dulu, pakem matriks fundamental exp(At) dan Jordan memberi t e lambda t diterapkan pada kolom bentuk baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada kolom bentuk diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada kolom bentuk, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini tabel polinomial Legendre dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Kolom tingkat") dan subbab berikutnya ("Contoh pengisian") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Kolom tingkat" sebagai bekal masuk; tanpa bekal itu, kolom bentuk kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Contoh pengisian", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Persamaan Diferensial, pokok ini bertumpu pada pakem persamaan eksak turunan parsial M terhadap y = N terhadap x dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>C. Contoh pengisian</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan contoh pengisian secara tepat dalam rangkaian tabel polinomial Legendre. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil contoh pengisian dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok contoh pengisian dalam tabel polinomial Legendre</li>
    <li>Kerangka: kriteria Hurwitz bagian real negatif dan Lyapunov V dot negatif; dimensi hitung terkait: PDP parabolik-eliptik-hiperbolik, d'Alembert, dan prinsip maksimum</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti contoh pengisian sebagaimana dirumuskan pakem cabang Persamaan Diferensial: Bessel, Legendre (Rodrigues), Hermite, Laguerre, dan Chebyshev. Unsur istilah yang menyusunnya (contoh pengisian) diurai lebih dulu, sebab kekeliruan pada tabel polinomial Legendre umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur contoh pengisian diringkas oleh pakem cabang berikut: Frobenius: selisih bulat memunculkan suku logaritma. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi contoh pengisian pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus contoh pengisian dari awal sampai akhir: rumusan soal, penerapan pakem Laplace pergeseran e pangkat as, fungsi tangga, dan delta Dirac pada contoh pengisian, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data contoh pengisian yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang contoh pengisian dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini tabel polinomial Legendre dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Kolom bentuk") dan subbab berikutnya ("Memeriksa derajat polinom") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Kolom bentuk" sebagai bekal masuk; tanpa bekal itu, contoh pengisian kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Memeriksa derajat polinom", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Persamaan Diferensial ditopang oleh pakem Poincare-Bendixson bidang dua dan bifurkasi Hopf saddle-node; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil contoh pengisian sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>D. Memeriksa derajat polinom</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu memeriksa derajat polinom secara tepat dalam rangkaian tabel polinomial Legendre. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai memeriksa derajat polinom — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok memeriksa derajat polinom dalam tabel polinomial Legendre</li>
    <li>Kerangka: Poincare-Bendixson bidang dua dan bifurkasi Hopf saddle-node; kerangka kerja terkait: PDP parabolik-eliptik-hiperbolik, d'Alembert, dan prinsip maksimum</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti memeriksa derajat polinom sebagaimana dirumuskan pakem cabang Persamaan Diferensial: Bessel, Legendre (Rodrigues), Hermite, Laguerre, dan Chebyshev. Pembaca dikenalkan pada kosakata pokoknya — memeriksa derajat polinom — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di tabel polinomial Legendre, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur memeriksa derajat polinom diringkas oleh pakem cabang berikut: Poincare-Bendixson bidang dua dan bifurkasi Hopf saddle-node. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi memeriksa derajat polinom pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus memeriksa derajat polinom dari awal sampai akhir: rumusan soal, penerapan pakem kriteria Hurwitz bagian real negatif dan Lyapunov V dot negatif pada memeriksa derajat polinom, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data memeriksa derajat polinom yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang memeriksa derajat polinom dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam tabel polinomial Legendre. Ruang subbab sebelumnya ("Contoh pengisian") dan subbab berikutnya ("Memeriksa derajat") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Contoh pengisian" sebagai bekal masuk; tanpa bekal itu, memeriksa derajat polinom kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Memeriksa derajat", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Persamaan Diferensial ditopang oleh pakem Wronskian dan identitas Abel, variasi parameter, reduksi orde; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil memeriksa derajat polinom sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>E. Memeriksa derajat</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu memeriksa derajat secara tepat dalam rangkaian tabel polinomial Legendre. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok memeriksa derajat tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok memeriksa derajat dalam tabel polinomial Legendre</li>
    <li>Kerangka: PDP parabolik-eliptik-hiperbolik, d'Alembert, dan prinsip maksimum; dimensi hitung terkait: PDP parabolik-eliptik-hiperbolik, d'Alembert, dan prinsip maksimum</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: memeriksa derajat dipahami mengikuti pakem cabang Persamaan Diferensial — Bessel, Legendre (Rodrigues), Hermite, Laguerre, dan Chebyshev. Istilah penyusunnya — memeriksa derajat — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam tabel polinomial Legendre. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada memeriksa derajat bertumpu pada pakem cabang ini: Cauchy-Euler coba x^m dan koefisien tak tentu kali x^ pangkat s. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal memeriksa derajat dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi tabel polinomial Legendre diambil kasus yang memuat memeriksa derajat, lalu memeriksa derajat dikerjakan mengikuti pakem Wronskian dan identitas Abel, variasi parameter, reduksi orde sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data memeriksa derajat dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga memeriksa derajat harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam tabel polinomial Legendre. Ruang subbab sebelumnya ("Memeriksa derajat polinom") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Memeriksa derajat polinom" sebagai bekal masuk; tanpa bekal itu, memeriksa derajat kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal tabel polinomial Legendre untuk dipakai pada bab berikutnya, "Kesalahan umum Legendre". Dalam susunan cabang Persamaan Diferensial, subbab ini menempati simpul yang menghubungkan tabel polinomial Legendre dengan pakem persamaan eksak turunan parsial M terhadap y = N terhadap x; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada memeriksa derajat, kekeliruan khas pembaca adalah tertukar antara memeriksa derajat dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 12: Kesalahan umum Legendre</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Persamaan Legendre dan Polinomial Ortogonal" (Bidang Matematika, cabang Persamaan Diferensial, kelompok 03. Solusi Deret dan Fungsi Spesial). Isi bab bergerak melalui tertukar jenis pertama dan kedua; Salah menormalkan; Lupa derajat polinom; Cara memperbaiki. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan kesalahan umum Legendre sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Tertukar jenis pertama dan kedua</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan tertukar jenis pertama dan kedua secara tepat dalam rangkaian kesalahan umum Legendre. Pada akhir subbab, pembaca sanggup membedakan tertukar jenis pertama dari kedua dan memilih pendekatan yang tepat untuk masing-masing di dalam kesalahan umum Legendre.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok tertukar jenis pertama dalam kesalahan umum Legendre</li>
    <li>Pokok kedua pada subbab ini</li>
    <li>Kerangka: persamaan eksak turunan parsial M terhadap y = N terhadap x; dimensi hitung terkait: persamaan eksak turunan parsial M terhadap y = N terhadap x</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti tertukar jenis pertama dan kedua sebagaimana dirumuskan pakem cabang Persamaan Diferensial: Bessel, Legendre (Rodrigues), Hermite, Laguerre, dan Chebyshev. Unsur istilah yang menyusunnya (tertukar jenis pertama; kedua) diurai lebih dulu, sebab kekeliruan pada kesalahan umum Legendre umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur tertukar jenis pertama dan kedua diringkas oleh pakem cabang berikut: Frobenius: selisih bulat memunculkan suku logaritma. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi tertukar jenis pertama dan kedua pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus tertukar jenis pertama dari awal sampai akhir: rumusan soal, penerapan pakem Picard-Lindelöf: Lipschitz menjamin keunikan garis fase stabil pada tertukar jenis pertama dan kedua, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data tertukar jenis pertama yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang tertukar jenis pertama dan kedua dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini kesalahan umum Legendre dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Salah menormalkan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, tertukar jenis pertama dan kedua meletakkan bekal bagi seluruh rangkaian kesalahan umum Legendre. Ke depan, hasilnya diteruskan ke "Salah menormalkan", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Persamaan Diferensial ditopang oleh pakem matriks fundamental exp(At) dan Jordan memberi t e lambda t; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil tertukar jenis pertama dan kedua sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>B. Salah menormalkan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan salah menormalkan secara tepat dalam rangkaian kesalahan umum Legendre. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil salah menormalkan dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah menormalkan dalam kesalahan umum Legendre</li>
    <li>Kerangka: Bernoulli substitusi v = y^(1-n) dan Riccati solusi khusus; kerangka kerja terkait: persamaan eksak turunan parsial M terhadap y = N terhadap x</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah salah menormalkan, dibaca persis dalam pakem cabang Persamaan Diferensial: Bessel, Legendre (Rodrigues), Hermite, Laguerre, dan Chebyshev. Pembaca dikenalkan pada kosakata pokoknya — salah menormalkan — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di kesalahan umum Legendre, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: matriks fundamental exp(At) dan Jordan memberi t e lambda t. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks salah menormalkan.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada salah menormalkan, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang kesalahan umum Legendre yang memuat salah menormalkan: diketahui dan ditanyakan ditulis lebih dulu, pakem Bernoulli substitusi v = y^(1-n) dan Riccati solusi khusus diterapkan pada salah menormalkan baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada salah menormalkan diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada salah menormalkan, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam kesalahan umum Legendre. Ruang subbab sebelumnya ("Tertukar jenis pertama dan kedua") dan subbab berikutnya ("Lupa derajat polinom") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Tertukar jenis pertama dan kedua" sebagai bekal masuk; tanpa bekal itu, salah menormalkan kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Lupa derajat polinom", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Persamaan Diferensial, pokok ini bertumpu pada pakem Poincare-Bendixson bidang dua dan bifurkasi Hopf saddle-node dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>C. Lupa derajat polinom</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan lupa derajat polinom secara tepat dalam rangkaian kesalahan umum Legendre. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok lupa derajat polinom tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok lupa derajat polinom dalam kesalahan umum Legendre</li>
    <li>Kerangka: Picard-Lindelöf: Lipschitz menjamin keunikan garis fase stabil; dimensi hitung terkait: persamaan eksak turunan parsial M terhadap y = N terhadap x</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah lupa derajat polinom, dibaca persis dalam pakem cabang Persamaan Diferensial: Bessel, Legendre (Rodrigues), Hermite, Laguerre, dan Chebyshev. Istilah penyusunnya — lupa derajat polinom — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam kesalahan umum Legendre. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: Laplace pergeseran e pangkat as, fungsi tangga, dan delta Dirac. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks lupa derajat polinom.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada lupa derajat polinom, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang kesalahan umum Legendre yang memuat lupa derajat polinom: diketahui dan ditanyakan ditulis lebih dulu, pakem Frobenius: selisih bulat memunculkan suku logaritma diterapkan pada lupa derajat polinom baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada lupa derajat polinom diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada lupa derajat polinom, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini kesalahan umum Legendre dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Salah menormalkan") dan subbab berikutnya ("Cara memperbaiki") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah menormalkan" sebagai bekal masuk; tanpa bekal itu, lupa derajat polinom kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Cara memperbaiki", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Persamaan Diferensial, pokok ini bertumpu pada pakem Poincare-Bendixson bidang dua dan bifurkasi Hopf saddle-node dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>D. Cara memperbaiki</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan cara memperbaiki secara tepat dalam rangkaian kesalahan umum Legendre. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil cara memperbaiki dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok cara memperbaiki dalam kesalahan umum Legendre</li>
    <li>Kerangka: Wronskian dan identitas Abel, variasi parameter, reduksi orde; kerangka kerja terkait: Bernoulli substitusi v = y^(1-n) dan Riccati solusi khusus</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah cara memperbaiki, dibaca persis dalam pakem cabang Persamaan Diferensial: Bessel, Legendre (Rodrigues), Hermite, Laguerre, dan Chebyshev. Unsur istilah yang menyusunnya (cara memperbaiki) diurai lebih dulu, sebab kekeliruan pada kesalahan umum Legendre umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: matriks fundamental exp(At) dan Jordan memberi t e lambda t. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks cara memperbaiki.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada cara memperbaiki, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang kesalahan umum Legendre yang memuat cara memperbaiki: diketahui dan ditanyakan ditulis lebih dulu, pakem kriteria Hurwitz bagian real negatif dan Lyapunov V dot negatif diterapkan pada cara memperbaiki baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada cara memperbaiki diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada cara memperbaiki, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam kesalahan umum Legendre. Ruang subbab sebelumnya ("Lupa derajat polinom") dan subbab berikutnya ("Mencatat koefisien perluasan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Lupa derajat polinom" sebagai bekal masuk; tanpa bekal itu, cara memperbaiki kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Mencatat koefisien perluasan", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Persamaan Diferensial, pokok ini bertumpu pada pakem PDP parabolik-eliptik-hiperbolik, d'Alembert, dan prinsip maksimum dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>E. Mencatat koefisien perluasan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu mencatat koefisien perluasan secara tepat dalam rangkaian kesalahan umum Legendre. Pada akhir subbab, pembaca sanggup membedakan mencatat koefisien perluasan dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam kesalahan umum Legendre.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mencatat koefisien perluasan dalam kesalahan umum Legendre</li>
    <li>Kerangka: Cauchy-Euler coba x^m dan koefisien tak tentu kali x^ pangkat s; dimensi hitung terkait: Bernoulli substitusi v = y^(1-n) dan Riccati solusi khusus</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti mencatat koefisien perluasan sebagaimana dirumuskan pakem cabang Persamaan Diferensial: Bessel, Legendre (Rodrigues), Hermite, Laguerre, dan Chebyshev. Pembaca dikenalkan pada kosakata pokoknya — mencatat koefisien perluasan — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di kesalahan umum Legendre, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur mencatat koefisien perluasan diringkas oleh pakem cabang berikut: Cauchy-Euler coba x^m dan koefisien tak tentu kali x^ pangkat s. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi mencatat koefisien perluasan pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus mencatat koefisien perluasan dari awal sampai akhir: rumusan soal, penerapan pakem kriteria Hurwitz bagian real negatif dan Lyapunov V dot negatif pada mencatat koefisien perluasan, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data mencatat koefisien perluasan yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang mencatat koefisien perluasan dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam kesalahan umum Legendre. Ruang subbab sebelumnya ("Cara memperbaiki") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Cara memperbaiki" sebagai bekal masuk; tanpa bekal itu, mencatat koefisien perluasan kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal kesalahan umum Legendre untuk dipakai pada bab berikutnya, "Latihan polinomial tingkat rendah". Kedudukan subbab ini pada cabang Persamaan Diferensial ditopang oleh pakem matriks fundamental exp(At) dan Jordan memberi t e lambda t; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil mencatat koefisien perluasan sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada mencatat koefisien perluasan rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam kesalahan umum Legendre. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem Cauchy-Euler coba x^m dan koefisien tak tentu kali x^ pangkat s, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

</details>

<details>
<summary><h2>Bab 13: Latihan polinomial tingkat rendah</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Persamaan Legendre dan Polinomial Ortogonal" (Bidang Matematika, cabang Persamaan Diferensial, kelompok 03. Solusi Deret dan Fungsi Spesial). Isi bab bergerak melalui soal tingkat dua; Soal tingkat tiga; Soal campuran; Pembahasan. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan latihan polinomial tingkat rendah sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Soal tingkat dua</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan soal tingkat dua secara tepat dalam rangkaian latihan polinomial tingkat rendah. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok soal tingkat dua tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok soal tingkat dua dalam latihan polinomial tingkat rendah</li>
    <li>Kerangka: Frobenius: selisih bulat memunculkan suku logaritma; dimensi hitung terkait: Bernoulli substitusi v = y^(1-n) dan Riccati solusi khusus</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah soal tingkat dua, dibaca persis dalam pakem cabang Persamaan Diferensial: Picard-Lindelöf: Lipschitz menjamin keunikan garis fase stabil. Pembaca dikenalkan pada kosakata pokoknya — soal tingkat dua — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di latihan polinomial tingkat rendah, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: Poincare-Bendixson bidang dua dan bifurkasi Hopf saddle-node. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks soal tingkat dua.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada soal tingkat dua, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang latihan polinomial tingkat rendah yang memuat soal tingkat dua: diketahui dan ditanyakan ditulis lebih dulu, pakem matriks fundamental exp(At) dan Jordan memberi t e lambda t diterapkan pada soal tingkat dua baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada soal tingkat dua diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada soal tingkat dua, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini latihan polinomial tingkat rendah dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Soal tingkat tiga") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, soal tingkat dua meletakkan bekal bagi seluruh rangkaian latihan polinomial tingkat rendah. Ke depan, hasilnya diteruskan ke "Soal tingkat tiga", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Persamaan Diferensial, pokok ini bertumpu pada pakem Bessel, Legendre (Rodrigues), Hermite, Laguerre, dan Chebyshev dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>B. Soal tingkat tiga</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan soal tingkat tiga secara tepat dalam rangkaian latihan polinomial tingkat rendah. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai soal tingkat tiga — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok soal tingkat tiga dalam latihan polinomial tingkat rendah</li>
    <li>Kerangka: Bessel, Legendre (Rodrigues), Hermite, Laguerre, dan Chebyshev; kerangka kerja terkait: Picard-Lindelöf: Lipschitz menjamin keunikan garis fase stabil</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti soal tingkat tiga sebagaimana dirumuskan pakem cabang Persamaan Diferensial: Bessel, Legendre (Rodrigues), Hermite, Laguerre, dan Chebyshev. Istilah penyusunnya — soal tingkat tiga — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam latihan polinomial tingkat rendah. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur soal tingkat tiga diringkas oleh pakem cabang berikut: PDP parabolik-eliptik-hiperbolik, d'Alembert, dan prinsip maksimum. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi soal tingkat tiga pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus soal tingkat tiga dari awal sampai akhir: rumusan soal, penerapan pakem Frobenius: selisih bulat memunculkan suku logaritma pada soal tingkat tiga, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data soal tingkat tiga yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang soal tingkat tiga dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini latihan polinomial tingkat rendah dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Soal tingkat dua") dan subbab berikutnya ("Soal campuran") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Soal tingkat dua" sebagai bekal masuk; tanpa bekal itu, soal tingkat tiga kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Soal campuran", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Persamaan Diferensial ditopang oleh pakem kriteria Hurwitz bagian real negatif dan Lyapunov V dot negatif; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil soal tingkat tiga sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>C. Soal campuran</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan soal campuran secara tepat dalam rangkaian latihan polinomial tingkat rendah. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok soal campuran tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok soal campuran dalam latihan polinomial tingkat rendah</li>
    <li>Kerangka: Laplace pergeseran e pangkat as, fungsi tangga, dan delta Dirac; dimensi hitung terkait: Picard-Lindelöf: Lipschitz menjamin keunikan garis fase stabil</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah soal campuran, dibaca persis dalam pakem cabang Persamaan Diferensial: kriteria Hurwitz bagian real negatif dan Lyapunov V dot negatif. Unsur istilah yang menyusunnya (soal campuran) diurai lebih dulu, sebab kekeliruan pada latihan polinomial tingkat rendah umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: Frobenius: selisih bulat memunculkan suku logaritma. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks soal campuran.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada soal campuran, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang latihan polinomial tingkat rendah yang memuat soal campuran: diketahui dan ditanyakan ditulis lebih dulu, pakem Cauchy-Euler coba x^m dan koefisien tak tentu kali x^ pangkat s diterapkan pada soal campuran baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada soal campuran diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada soal campuran, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam latihan polinomial tingkat rendah. Ruang subbab sebelumnya ("Soal tingkat tiga") dan subbab berikutnya ("Pembahasan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Soal tingkat tiga" sebagai bekal masuk; tanpa bekal itu, soal campuran kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pembahasan", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Persamaan Diferensial, pokok ini bertumpu pada pakem Bernoulli substitusi v = y^(1-n) dan Riccati solusi khusus dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>D. Pembahasan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan pembahasan secara tepat dalam rangkaian latihan polinomial tingkat rendah. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil pembahasan dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pembahasan dalam latihan polinomial tingkat rendah</li>
    <li>Kerangka: matriks fundamental exp(At) dan Jordan memberi t e lambda t; kerangka kerja terkait: Picard-Lindelöf: Lipschitz menjamin keunikan garis fase stabil</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah pembahasan, dibaca persis dalam pakem cabang Persamaan Diferensial: Frobenius: selisih bulat memunculkan suku logaritma. Unsur istilah yang menyusunnya (pembahasan) diurai lebih dulu, sebab kekeliruan pada latihan polinomial tingkat rendah umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: persamaan eksak turunan parsial M terhadap y = N terhadap x. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks pembahasan.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada pembahasan, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang latihan polinomial tingkat rendah yang memuat pembahasan: diketahui dan ditanyakan ditulis lebih dulu, pakem Bernoulli substitusi v = y^(1-n) dan Riccati solusi khusus diterapkan pada pembahasan baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada pembahasan diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada pembahasan, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam latihan polinomial tingkat rendah. Ruang subbab sebelumnya ("Soal campuran") dan subbab berikutnya ("Latihan menyusun polinom") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Soal campuran" sebagai bekal masuk; tanpa bekal itu, pembahasan kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Latihan menyusun polinom", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Persamaan Diferensial, pokok ini bertumpu pada pakem matriks fundamental exp(At) dan Jordan memberi t e lambda t dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada pembahasan ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (persamaan eksak turunan parsial M terhadap y = N terhadap x); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>E. Latihan menyusun polinom</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan latihan menyusun polinom secara tepat dalam rangkaian latihan polinomial tingkat rendah. Pada akhir subbab, pembaca sanggup membedakan latihan menyusun polinom dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam latihan polinomial tingkat rendah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok latihan menyusun polinom dalam latihan polinomial tingkat rendah</li>
    <li>Kerangka: kriteria Hurwitz bagian real negatif dan Lyapunov V dot negatif; dimensi hitung terkait: Wronskian dan identitas Abel, variasi parameter, reduksi orde</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah latihan menyusun polinom, dibaca persis dalam pakem cabang Persamaan Diferensial: Frobenius: selisih bulat memunculkan suku logaritma. Istilah penyusunnya — latihan menyusun polinom — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam latihan polinomial tingkat rendah. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: Wronskian dan identitas Abel, variasi parameter, reduksi orde. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks latihan menyusun polinom.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada latihan menyusun polinom, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang latihan polinomial tingkat rendah yang memuat latihan menyusun polinom: diketahui dan ditanyakan ditulis lebih dulu, pakem PDP parabolik-eliptik-hiperbolik, d'Alembert, dan prinsip maksimum diterapkan pada latihan menyusun polinom baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada latihan menyusun polinom diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada latihan menyusun polinom, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini latihan polinomial tingkat rendah dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pembahasan") dan subbab berikutnya ("Memeriksa derajat") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pembahasan" sebagai bekal masuk; tanpa bekal itu, latihan menyusun polinom kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Memeriksa derajat", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Persamaan Diferensial, pokok ini bertumpu pada pakem Bessel, Legendre (Rodrigues), Hermite, Laguerre, dan Chebyshev dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada latihan menyusun polinom ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (Wronskian dan identitas Abel, variasi parameter, reduksi orde); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>F. Memeriksa derajat</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu memeriksa derajat secara tepat dalam rangkaian latihan polinomial tingkat rendah. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok memeriksa derajat tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok memeriksa derajat dalam latihan polinomial tingkat rendah</li>
    <li>Kerangka: Poincare-Bendixson bidang dua dan bifurkasi Hopf saddle-node; kerangka kerja terkait: Wronskian dan identitas Abel, variasi parameter, reduksi orde</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti memeriksa derajat sebagaimana dirumuskan pakem cabang Persamaan Diferensial: Picard-Lindelöf: Lipschitz menjamin keunikan garis fase stabil. Pembaca dikenalkan pada kosakata pokoknya — memeriksa derajat — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di latihan polinomial tingkat rendah, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur memeriksa derajat diringkas oleh pakem cabang berikut: Bernoulli substitusi v = y^(1-n) dan Riccati solusi khusus. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi memeriksa derajat pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus memeriksa derajat dari awal sampai akhir: rumusan soal, penerapan pakem matriks fundamental exp(At) dan Jordan memberi t e lambda t pada memeriksa derajat, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data memeriksa derajat yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang memeriksa derajat dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam latihan polinomial tingkat rendah. Ruang subbab sebelumnya ("Latihan menyusun polinom") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Latihan menyusun polinom" sebagai bekal masuk; tanpa bekal itu, memeriksa derajat kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal latihan polinomial tingkat rendah untuk dipakai pada bab berikutnya, "Latihan perluasan ortogonal". Kedudukan subbab ini pada cabang Persamaan Diferensial ditopang oleh pakem Frobenius: selisih bulat memunculkan suku logaritma; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil memeriksa derajat sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada memeriksa derajat rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam latihan polinomial tingkat rendah. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem Bernoulli substitusi v = y^(1-n) dan Riccati solusi khusus, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

</details>

<details>
<summary><h2>Bab 14: Latihan perluasan ortogonal</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Persamaan Legendre dan Polinomial Ortogonal" (Bidang Matematika, cabang Persamaan Diferensial, kelompok 03. Solusi Deret dan Fungsi Spesial). Isi bab bergerak melalui soal fungsi sederhana; Soal fungsi bersuku dua; Soal campuran; Pembahasan. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan latihan perluasan ortogonal sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Soal fungsi sederhana</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan soal fungsi sederhana secara tepat dalam rangkaian latihan perluasan ortogonal. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai soal fungsi sederhana — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok soal fungsi sederhana dalam latihan perluasan ortogonal</li>
    <li>Kerangka: PDP parabolik-eliptik-hiperbolik, d'Alembert, dan prinsip maksimum; dimensi hitung terkait: Wronskian dan identitas Abel, variasi parameter, reduksi orde</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti soal fungsi sederhana sebagaimana dirumuskan pakem cabang Persamaan Diferensial: Laplace pergeseran e pangkat as, fungsi tangga, dan delta Dirac. Pembaca dikenalkan pada kosakata pokoknya — soal fungsi sederhana — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di latihan perluasan ortogonal, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur soal fungsi sederhana diringkas oleh pakem cabang berikut: Picard-Lindelöf: Lipschitz menjamin keunikan garis fase stabil. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi soal fungsi sederhana pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus soal fungsi sederhana dari awal sampai akhir: rumusan soal, penerapan pakem Bernoulli substitusi v = y^(1-n) dan Riccati solusi khusus pada soal fungsi sederhana, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data soal fungsi sederhana yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang soal fungsi sederhana dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini latihan perluasan ortogonal dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Soal fungsi bersuku dua") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, soal fungsi sederhana meletakkan bekal bagi seluruh rangkaian latihan perluasan ortogonal. Ke depan, hasilnya diteruskan ke "Soal fungsi bersuku dua", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Persamaan Diferensial ditopang oleh pakem Cauchy-Euler coba x^m dan koefisien tak tentu kali x^ pangkat s; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil soal fungsi sederhana sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>B. Soal fungsi bersuku dua</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan soal fungsi bersuku dua secara tepat dalam rangkaian latihan perluasan ortogonal. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil soal fungsi bersuku dua dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok soal fungsi bersuku dua dalam latihan perluasan ortogonal</li>
    <li>Kerangka: persamaan eksak turunan parsial M terhadap y = N terhadap x; kerangka kerja terkait: Cauchy-Euler coba x^m dan koefisien tak tentu kali x^ pangkat s</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti soal fungsi bersuku dua sebagaimana dirumuskan pakem cabang Persamaan Diferensial: Laplace pergeseran e pangkat as, fungsi tangga, dan delta Dirac. Unsur istilah yang menyusunnya (soal fungsi bersuku dua) diurai lebih dulu, sebab kekeliruan pada latihan perluasan ortogonal umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur soal fungsi bersuku dua diringkas oleh pakem cabang berikut: Frobenius: selisih bulat memunculkan suku logaritma. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi soal fungsi bersuku dua pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus soal fungsi bersuku dua dari awal sampai akhir: rumusan soal, penerapan pakem Poincare-Bendixson bidang dua dan bifurkasi Hopf saddle-node pada soal fungsi bersuku dua, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data soal fungsi bersuku dua yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang soal fungsi bersuku dua dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam latihan perluasan ortogonal. Ruang subbab sebelumnya ("Soal fungsi sederhana") dan subbab berikutnya ("Soal campuran") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Soal fungsi sederhana" sebagai bekal masuk; tanpa bekal itu, soal fungsi bersuku dua kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Soal campuran", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Persamaan Diferensial ditopang oleh pakem Bessel, Legendre (Rodrigues), Hermite, Laguerre, dan Chebyshev; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil soal fungsi bersuku dua sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>C. Soal campuran</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan soal campuran secara tepat dalam rangkaian latihan perluasan ortogonal. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil soal campuran dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok soal campuran dalam latihan perluasan ortogonal</li>
    <li>Kerangka: Bernoulli substitusi v = y^(1-n) dan Riccati solusi khusus; dimensi hitung terkait: Cauchy-Euler coba x^m dan koefisien tak tentu kali x^ pangkat s</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah soal campuran, dibaca persis dalam pakem cabang Persamaan Diferensial: Poincare-Bendixson bidang dua dan bifurkasi Hopf saddle-node. Unsur istilah yang menyusunnya (soal campuran) diurai lebih dulu, sebab kekeliruan pada latihan perluasan ortogonal umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: Bernoulli substitusi v = y^(1-n) dan Riccati solusi khusus. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks soal campuran.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada soal campuran, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang latihan perluasan ortogonal yang memuat soal campuran: diketahui dan ditanyakan ditulis lebih dulu, pakem Wronskian dan identitas Abel, variasi parameter, reduksi orde diterapkan pada soal campuran baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada soal campuran diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada soal campuran, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam latihan perluasan ortogonal. Ruang subbab sebelumnya ("Soal fungsi bersuku dua") dan subbab berikutnya ("Pembahasan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Soal fungsi bersuku dua" sebagai bekal masuk; tanpa bekal itu, soal campuran kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pembahasan", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Persamaan Diferensial, pokok ini bertumpu pada pakem Picard-Lindelöf: Lipschitz menjamin keunikan garis fase stabil dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada soal campuran ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (Bernoulli substitusi v = y^(1-n) dan Riccati solusi khusus); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>D. Pembahasan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan pembahasan secara tepat dalam rangkaian latihan perluasan ortogonal. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai pembahasan — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pembahasan dalam latihan perluasan ortogonal</li>
    <li>Kerangka: Picard-Lindelöf: Lipschitz menjamin keunikan garis fase stabil; kerangka kerja terkait: Cauchy-Euler coba x^m dan koefisien tak tentu kali x^ pangkat s</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti pembahasan sebagaimana dirumuskan pakem cabang Persamaan Diferensial: Frobenius: selisih bulat memunculkan suku logaritma. Unsur istilah yang menyusunnya (pembahasan) diurai lebih dulu, sebab kekeliruan pada latihan perluasan ortogonal umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur pembahasan diringkas oleh pakem cabang berikut: Bessel, Legendre (Rodrigues), Hermite, Laguerre, dan Chebyshev. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi pembahasan pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus pembahasan dari awal sampai akhir: rumusan soal, penerapan pakem Picard-Lindelöf: Lipschitz menjamin keunikan garis fase stabil pada pembahasan, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data pembahasan yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang pembahasan dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam latihan perluasan ortogonal. Ruang subbab sebelumnya ("Soal campuran") dan subbab berikutnya ("Memeriksa derajat") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Soal campuran" sebagai bekal masuk; tanpa bekal itu, pembahasan kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Memeriksa derajat", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Persamaan Diferensial ditopang oleh pakem Cauchy-Euler coba x^m dan koefisien tak tentu kali x^ pangkat s; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil pembahasan sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>E. Memeriksa derajat</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu memeriksa derajat secara tepat dalam rangkaian latihan perluasan ortogonal. Pada akhir subbab, pembaca sanggup membedakan memeriksa derajat dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam latihan perluasan ortogonal.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok memeriksa derajat dalam latihan perluasan ortogonal</li>
    <li>Kerangka: Wronskian dan identitas Abel, variasi parameter, reduksi orde; dimensi hitung terkait: Frobenius: selisih bulat memunculkan suku logaritma</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah memeriksa derajat, dibaca persis dalam pakem cabang Persamaan Diferensial: Cauchy-Euler coba x^m dan koefisien tak tentu kali x^ pangkat s. Unsur istilah yang menyusunnya (memeriksa derajat) diurai lebih dulu, sebab kekeliruan pada latihan perluasan ortogonal umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: matriks fundamental exp(At) dan Jordan memberi t e lambda t. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks memeriksa derajat.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada memeriksa derajat, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang latihan perluasan ortogonal yang memuat memeriksa derajat: diketahui dan ditanyakan ditulis lebih dulu, pakem Frobenius: selisih bulat memunculkan suku logaritma diterapkan pada memeriksa derajat baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada memeriksa derajat diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada memeriksa derajat, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam latihan perluasan ortogonal. Ruang subbab sebelumnya ("Pembahasan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pembahasan" sebagai bekal masuk; tanpa bekal itu, memeriksa derajat kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal latihan perluasan ortogonal untuk dipakai pada bab berikutnya, "Soal cerita potensial pada bola". Pada peta cabang Persamaan Diferensial, pokok ini bertumpu pada pakem persamaan eksak turunan parsial M terhadap y = N terhadap x dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 15: Soal cerita potensial pada bola</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Persamaan Legendre dan Polinomial Ortogonal" (Bidang Matematika, cabang Persamaan Diferensial, kelompok 03. Solusi Deret dan Fungsi Spesial). Isi bab bergerak melalui membaca model; Menyusun perluasan; Menghitung; Memeriksa. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan soal cerita potensial pada bola sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Membaca model</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu membaca model secara tepat dalam rangkaian soal cerita potensial pada bola. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil membaca model dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok membaca model dalam soal cerita potensial pada bola</li>
    <li>Kerangka: Cauchy-Euler coba x^m dan koefisien tak tentu kali x^ pangkat s; dimensi hitung terkait: Frobenius: selisih bulat memunculkan suku logaritma</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti membaca model sebagaimana dirumuskan pakem cabang Persamaan Diferensial: PDP parabolik-eliptik-hiperbolik, d'Alembert, dan prinsip maksimum. Pembaca dikenalkan pada kosakata pokoknya — membaca model — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di soal cerita potensial pada bola, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur membaca model diringkas oleh pakem cabang berikut: Frobenius: selisih bulat memunculkan suku logaritma. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi membaca model pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus membaca model dari awal sampai akhir: rumusan soal, penerapan pakem Picard-Lindelöf: Lipschitz menjamin keunikan garis fase stabil pada membaca model, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data membaca model yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang membaca model dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam soal cerita potensial pada bola. Ruang subbab berikutnya ("Menyusun perluasan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, membaca model meletakkan bekal bagi seluruh rangkaian soal cerita potensial pada bola. Ke depan, hasilnya diteruskan ke "Menyusun perluasan", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Persamaan Diferensial ditopang oleh pakem Bernoulli substitusi v = y^(1-n) dan Riccati solusi khusus; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil membaca model sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>B. Menyusun perluasan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menyusun perluasan secara tepat dalam rangkaian soal cerita potensial pada bola. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok menyusun perluasan tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok menyusun perluasan dalam soal cerita potensial pada bola</li>
    <li>Kerangka: Frobenius: selisih bulat memunculkan suku logaritma; kerangka kerja terkait: Frobenius: selisih bulat memunculkan suku logaritma</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: menyusun perluasan dipahami mengikuti pakem cabang Persamaan Diferensial — Picard-Lindelöf: Lipschitz menjamin keunikan garis fase stabil. Unsur istilah yang menyusunnya (menyusun perluasan) diurai lebih dulu, sebab kekeliruan pada soal cerita potensial pada bola umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada menyusun perluasan bertumpu pada pakem cabang ini: Wronskian dan identitas Abel, variasi parameter, reduksi orde. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal menyusun perluasan dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi soal cerita potensial pada bola diambil kasus yang memuat menyusun perluasan, lalu menyusun perluasan dikerjakan mengikuti pakem kriteria Hurwitz bagian real negatif dan Lyapunov V dot negatif sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data menyusun perluasan dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga menyusun perluasan harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam soal cerita potensial pada bola. Ruang subbab sebelumnya ("Membaca model") dan subbab berikutnya ("Menghitung") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Membaca model" sebagai bekal masuk; tanpa bekal itu, menyusun perluasan kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Menghitung", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Persamaan Diferensial, subbab ini menempati simpul yang menghubungkan soal cerita potensial pada bola dengan pakem Frobenius: selisih bulat memunculkan suku logaritma; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada menyusun perluasan, kekeliruan khas pembaca adalah tertukar antara menyusun perluasan dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>C. Menghitung</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menghitung secara tepat dalam rangkaian soal cerita potensial pada bola. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil menghitung dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok menghitung dalam soal cerita potensial pada bola</li>
    <li>Kerangka: Bessel, Legendre (Rodrigues), Hermite, Laguerre, dan Chebyshev; dimensi hitung terkait: Bessel, Legendre (Rodrigues), Hermite, Laguerre, dan Chebyshev</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti menghitung sebagaimana dirumuskan pakem cabang Persamaan Diferensial: PDP parabolik-eliptik-hiperbolik, d'Alembert, dan prinsip maksimum. Pembaca dikenalkan pada kosakata pokoknya — menghitung — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di soal cerita potensial pada bola, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur menghitung diringkas oleh pakem cabang berikut: Frobenius: selisih bulat memunculkan suku logaritma. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi menghitung pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus menghitung dari awal sampai akhir: rumusan soal, penerapan pakem Bessel, Legendre (Rodrigues), Hermite, Laguerre, dan Chebyshev pada menghitung, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data menghitung yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang menghitung dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam soal cerita potensial pada bola. Ruang subbab sebelumnya ("Menyusun perluasan") dan subbab berikutnya ("Memeriksa") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Menyusun perluasan" sebagai bekal masuk; tanpa bekal itu, menghitung kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Memeriksa", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Persamaan Diferensial ditopang oleh pakem persamaan eksak turunan parsial M terhadap y = N terhadap x; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil menghitung sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada menghitung rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam soal cerita potensial pada bola. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem Frobenius: selisih bulat memunculkan suku logaritma, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>D. Memeriksa</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu memeriksa secara tepat dalam rangkaian soal cerita potensial pada bola. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai memeriksa — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok memeriksa dalam soal cerita potensial pada bola</li>
    <li>Kerangka: Laplace pergeseran e pangkat as, fungsi tangga, dan delta Dirac; kerangka kerja terkait: Bessel, Legendre (Rodrigues), Hermite, Laguerre, dan Chebyshev</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: memeriksa dipahami mengikuti pakem cabang Persamaan Diferensial — PDP parabolik-eliptik-hiperbolik, d'Alembert, dan prinsip maksimum. Pembaca dikenalkan pada kosakata pokoknya — memeriksa — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di soal cerita potensial pada bola, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada memeriksa bertumpu pada pakem cabang ini: kriteria Hurwitz bagian real negatif dan Lyapunov V dot negatif. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal memeriksa dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi soal cerita potensial pada bola diambil kasus yang memuat memeriksa, lalu memeriksa dikerjakan mengikuti pakem Laplace pergeseran e pangkat as, fungsi tangga, dan delta Dirac sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data memeriksa dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga memeriksa harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam soal cerita potensial pada bola. Ruang subbab sebelumnya ("Menghitung") dan subbab berikutnya ("Mencatat koefisien perluasan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Menghitung" sebagai bekal masuk; tanpa bekal itu, memeriksa kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Mencatat koefisien perluasan", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Persamaan Diferensial, subbab ini menempati simpul yang menghubungkan soal cerita potensial pada bola dengan pakem Poincare-Bendixson bidang dua dan bifurkasi Hopf saddle-node; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>E. Mencatat koefisien perluasan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu mencatat koefisien perluasan secara tepat dalam rangkaian soal cerita potensial pada bola. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok mencatat koefisien perluasan tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mencatat koefisien perluasan dalam soal cerita potensial pada bola</li>
    <li>Kerangka: matriks fundamental exp(At) dan Jordan memberi t e lambda t; dimensi hitung terkait: Bessel, Legendre (Rodrigues), Hermite, Laguerre, dan Chebyshev</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti mencatat koefisien perluasan sebagaimana dirumuskan pakem cabang Persamaan Diferensial: Cauchy-Euler coba x^m dan koefisien tak tentu kali x^ pangkat s. Pembaca dikenalkan pada kosakata pokoknya — mencatat koefisien perluasan — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di soal cerita potensial pada bola, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur mencatat koefisien perluasan diringkas oleh pakem cabang berikut: Bessel, Legendre (Rodrigues), Hermite, Laguerre, dan Chebyshev. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi mencatat koefisien perluasan pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus mencatat koefisien perluasan dari awal sampai akhir: rumusan soal, penerapan pakem kriteria Hurwitz bagian real negatif dan Lyapunov V dot negatif pada mencatat koefisien perluasan, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data mencatat koefisien perluasan yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang mencatat koefisien perluasan dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam soal cerita potensial pada bola. Ruang subbab sebelumnya ("Memeriksa") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Memeriksa" sebagai bekal masuk; tanpa bekal itu, mencatat koefisien perluasan kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal soal cerita potensial pada bola untuk dipakai pada bab berikutnya, "Menaksir koefisien perluasan". Kedudukan subbab ini pada cabang Persamaan Diferensial ditopang oleh pakem Wronskian dan identitas Abel, variasi parameter, reduksi orde; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil mencatat koefisien perluasan sebagai bahan mentahnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 16: Menaksir koefisien perluasan</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Persamaan Legendre dan Polinomial Ortogonal" (Bidang Matematika, cabang Persamaan Diferensial, kelompok 03. Solusi Deret dan Fungsi Spesial). Isi bab bergerak melalui contoh dua tingkat; Memeriksa kewajaran; Menyimpulkan sifat ortogonal; Mencatat koefisien perluasan. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan menaksir koefisien perluasan sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Contoh dua tingkat</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan contoh dua tingkat secara tepat dalam rangkaian menaksir koefisien perluasan. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok contoh dua tingkat tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok contoh dua tingkat dalam menaksir koefisien perluasan</li>
    <li>Kerangka: kriteria Hurwitz bagian real negatif dan Lyapunov V dot negatif; dimensi hitung terkait: Laplace pergeseran e pangkat as, fungsi tangga, dan delta Dirac</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: contoh dua tingkat dipahami mengikuti pakem cabang Persamaan Diferensial — Cauchy-Euler coba x^m dan koefisien tak tentu kali x^ pangkat s. Pembaca dikenalkan pada kosakata pokoknya — contoh dua tingkat — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di menaksir koefisien perluasan, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada contoh dua tingkat bertumpu pada pakem cabang ini: Picard-Lindelöf: Lipschitz menjamin keunikan garis fase stabil. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal contoh dua tingkat dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi menaksir koefisien perluasan diambil kasus yang memuat contoh dua tingkat, lalu contoh dua tingkat dikerjakan mengikuti pakem Frobenius: selisih bulat memunculkan suku logaritma sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data contoh dua tingkat dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga contoh dua tingkat harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini menaksir koefisien perluasan dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Memeriksa kewajaran") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, contoh dua tingkat meletakkan bekal bagi seluruh rangkaian menaksir koefisien perluasan. Ke depan, hasilnya diteruskan ke "Memeriksa kewajaran", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Persamaan Diferensial, subbab ini menempati simpul yang menghubungkan menaksir koefisien perluasan dengan pakem Bernoulli substitusi v = y^(1-n) dan Riccati solusi khusus; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>B. Memeriksa kewajaran</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu memeriksa kewajaran secara tepat dalam rangkaian menaksir koefisien perluasan. Pada akhir subbab, pembaca sanggup membedakan memeriksa kewajaran dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam menaksir koefisien perluasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok memeriksa kewajaran dalam menaksir koefisien perluasan</li>
    <li>Kerangka: Poincare-Bendixson bidang dua dan bifurkasi Hopf saddle-node; kerangka kerja terkait: Laplace pergeseran e pangkat as, fungsi tangga, dan delta Dirac</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah memeriksa kewajaran, dibaca persis dalam pakem cabang Persamaan Diferensial: Cauchy-Euler coba x^m dan koefisien tak tentu kali x^ pangkat s. Istilah penyusunnya — memeriksa kewajaran — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam menaksir koefisien perluasan. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: PDP parabolik-eliptik-hiperbolik, d'Alembert, dan prinsip maksimum. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks memeriksa kewajaran.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada memeriksa kewajaran, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang menaksir koefisien perluasan yang memuat memeriksa kewajaran: diketahui dan ditanyakan ditulis lebih dulu, pakem Frobenius: selisih bulat memunculkan suku logaritma diterapkan pada memeriksa kewajaran baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada memeriksa kewajaran diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada memeriksa kewajaran, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam menaksir koefisien perluasan. Ruang subbab sebelumnya ("Contoh dua tingkat") dan subbab berikutnya ("Menyimpulkan sifat ortogonal") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Contoh dua tingkat" sebagai bekal masuk; tanpa bekal itu, memeriksa kewajaran kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Menyimpulkan sifat ortogonal", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Persamaan Diferensial, pokok ini bertumpu pada pakem Bernoulli substitusi v = y^(1-n) dan Riccati solusi khusus dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>C. Menyimpulkan sifat ortogonal</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menyimpulkan sifat ortogonal secara tepat dalam rangkaian menaksir koefisien perluasan. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil menyimpulkan sifat ortogonal dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok menyimpulkan sifat ortogonal dalam menaksir koefisien perluasan</li>
    <li>Kerangka: PDP parabolik-eliptik-hiperbolik, d'Alembert, dan prinsip maksimum; dimensi hitung terkait: Laplace pergeseran e pangkat as, fungsi tangga, dan delta Dirac</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: menyimpulkan sifat ortogonal dipahami mengikuti pakem cabang Persamaan Diferensial — Cauchy-Euler coba x^m dan koefisien tak tentu kali x^ pangkat s. Istilah penyusunnya — menyimpulkan sifat ortogonal — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam menaksir koefisien perluasan. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada menyimpulkan sifat ortogonal bertumpu pada pakem cabang ini: Wronskian dan identitas Abel, variasi parameter, reduksi orde. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal menyimpulkan sifat ortogonal dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi menaksir koefisien perluasan diambil kasus yang memuat menyimpulkan sifat ortogonal, lalu menyimpulkan sifat ortogonal dikerjakan mengikuti pakem Bessel, Legendre (Rodrigues), Hermite, Laguerre, dan Chebyshev sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data menyimpulkan sifat ortogonal dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga menyimpulkan sifat ortogonal harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam menaksir koefisien perluasan. Ruang subbab sebelumnya ("Memeriksa kewajaran") dan subbab berikutnya ("Mencatat koefisien perluasan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Memeriksa kewajaran" sebagai bekal masuk; tanpa bekal itu, menyimpulkan sifat ortogonal kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Mencatat koefisien perluasan", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Persamaan Diferensial, subbab ini menempati simpul yang menghubungkan menaksir koefisien perluasan dengan pakem Frobenius: selisih bulat memunculkan suku logaritma; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>D. Mencatat koefisien perluasan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu mencatat koefisien perluasan secara tepat dalam rangkaian menaksir koefisien perluasan. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil mencatat koefisien perluasan dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mencatat koefisien perluasan dalam menaksir koefisien perluasan</li>
    <li>Kerangka: persamaan eksak turunan parsial M terhadap y = N terhadap x; kerangka kerja terkait: matriks fundamental exp(At) dan Jordan memberi t e lambda t</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: mencatat koefisien perluasan dipahami mengikuti pakem cabang Persamaan Diferensial — Cauchy-Euler coba x^m dan koefisien tak tentu kali x^ pangkat s. Pembaca dikenalkan pada kosakata pokoknya — mencatat koefisien perluasan — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di menaksir koefisien perluasan, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada mencatat koefisien perluasan bertumpu pada pakem cabang ini: persamaan eksak turunan parsial M terhadap y = N terhadap x. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal mencatat koefisien perluasan dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi menaksir koefisien perluasan diambil kasus yang memuat mencatat koefisien perluasan, lalu mencatat koefisien perluasan dikerjakan mengikuti pakem Poincare-Bendixson bidang dua dan bifurkasi Hopf saddle-node sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data mencatat koefisien perluasan dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga mencatat koefisien perluasan harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam menaksir koefisien perluasan. Ruang subbab sebelumnya ("Menyimpulkan sifat ortogonal") dan subbab berikutnya ("Latihan menyusun polinom") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Menyimpulkan sifat ortogonal" sebagai bekal masuk; tanpa bekal itu, mencatat koefisien perluasan kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Latihan menyusun polinom", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Persamaan Diferensial, subbab ini menempati simpul yang menghubungkan menaksir koefisien perluasan dengan pakem Wronskian dan identitas Abel, variasi parameter, reduksi orde; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada mencatat koefisien perluasan, kekeliruan khas pembaca adalah tertukar antara mencatat koefisien perluasan dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>E. Latihan menyusun polinom</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan latihan menyusun polinom secara tepat dalam rangkaian menaksir koefisien perluasan. Pada akhir subbab, pembaca sanggup membedakan latihan menyusun polinom dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam menaksir koefisien perluasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok latihan menyusun polinom dalam menaksir koefisien perluasan</li>
    <li>Kerangka: Bernoulli substitusi v = y^(1-n) dan Riccati solusi khusus; dimensi hitung terkait: matriks fundamental exp(At) dan Jordan memberi t e lambda t</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti latihan menyusun polinom sebagaimana dirumuskan pakem cabang Persamaan Diferensial: Cauchy-Euler coba x^m dan koefisien tak tentu kali x^ pangkat s. Unsur istilah yang menyusunnya (latihan menyusun polinom) diurai lebih dulu, sebab kekeliruan pada menaksir koefisien perluasan umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur latihan menyusun polinom diringkas oleh pakem cabang berikut: Picard-Lindelöf: Lipschitz menjamin keunikan garis fase stabil. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi latihan menyusun polinom pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus latihan menyusun polinom dari awal sampai akhir: rumusan soal, penerapan pakem Frobenius: selisih bulat memunculkan suku logaritma pada latihan menyusun polinom, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data latihan menyusun polinom yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang latihan menyusun polinom dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam menaksir koefisien perluasan. Ruang subbab sebelumnya ("Mencatat koefisien perluasan") dan subbab berikutnya ("Memeriksa derajat") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mencatat koefisien perluasan" sebagai bekal masuk; tanpa bekal itu, latihan menyusun polinom kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Memeriksa derajat", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Persamaan Diferensial ditopang oleh pakem Laplace pergeseran e pangkat as, fungsi tangga, dan delta Dirac; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil latihan menyusun polinom sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada latihan menyusun polinom rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam menaksir koefisien perluasan. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem Picard-Lindelöf: Lipschitz menjamin keunikan garis fase stabil, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>F. Memeriksa derajat</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu memeriksa derajat secara tepat dalam rangkaian menaksir koefisien perluasan. Pada akhir subbab, pembaca sanggup membedakan memeriksa derajat dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam menaksir koefisien perluasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok memeriksa derajat dalam menaksir koefisien perluasan</li>
    <li>Kerangka: Picard-Lindelöf: Lipschitz menjamin keunikan garis fase stabil; kerangka kerja terkait: matriks fundamental exp(At) dan Jordan memberi t e lambda t</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: memeriksa derajat dipahami mengikuti pakem cabang Persamaan Diferensial — Cauchy-Euler coba x^m dan koefisien tak tentu kali x^ pangkat s. Istilah penyusunnya — memeriksa derajat — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam menaksir koefisien perluasan. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada memeriksa derajat bertumpu pada pakem cabang ini: persamaan eksak turunan parsial M terhadap y = N terhadap x. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal memeriksa derajat dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi menaksir koefisien perluasan diambil kasus yang memuat memeriksa derajat, lalu memeriksa derajat dikerjakan mengikuti pakem kriteria Hurwitz bagian real negatif dan Lyapunov V dot negatif sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data memeriksa derajat dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga memeriksa derajat harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam menaksir koefisien perluasan. Ruang subbab sebelumnya ("Latihan menyusun polinom") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Latihan menyusun polinom" sebagai bekal masuk; tanpa bekal itu, memeriksa derajat kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal menaksir koefisien perluasan untuk dipakai pada bab berikutnya, "Legendre dan syarat batas bola". Dalam susunan cabang Persamaan Diferensial, subbab ini menempati simpul yang menghubungkan menaksir koefisien perluasan dengan pakem Bernoulli substitusi v = y^(1-n) dan Riccati solusi khusus; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada memeriksa derajat, kekeliruan khas pembaca adalah tertukar antara memeriksa derajat dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 17: Legendre dan syarat batas bola</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Persamaan Legendre dan Polinomial Ortogonal" (Bidang Matematika, cabang Persamaan Diferensial, kelompok 03. Solusi Deret dan Fungsi Spesial). Isi bab bergerak melalui contoh polinom Legendre; Memeriksa derajat polinom; Menyimpulkan sifat ortogonal; Mencatat koefisien perluasan. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan legendre dan syarat batas bola sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Contoh polinom Legendre</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan contoh polinom Legendre secara tepat dalam rangkaian legendre dan syarat batas bola. Pada akhir subbab, pembaca sanggup membedakan contoh polinom Legendre dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam legendre dan syarat batas bola.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok contoh polinom Legendre dalam legendre dan syarat batas bola</li>
    <li>Kerangka: Wronskian dan identitas Abel, variasi parameter, reduksi orde; dimensi hitung terkait: kriteria Hurwitz bagian real negatif dan Lyapunov V dot negatif</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: contoh polinom Legendre dipahami mengikuti pakem cabang Persamaan Diferensial — Bessel, Legendre (Rodrigues), Hermite, Laguerre, dan Chebyshev. Pembaca dikenalkan pada kosakata pokoknya — contoh polinom Legendre — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di legendre dan syarat batas bola, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada contoh polinom Legendre bertumpu pada pakem cabang ini: persamaan eksak turunan parsial M terhadap y = N terhadap x. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal contoh polinom Legendre dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi legendre dan syarat batas bola diambil kasus yang memuat contoh polinom Legendre, lalu contoh polinom Legendre dikerjakan mengikuti pakem kriteria Hurwitz bagian real negatif dan Lyapunov V dot negatif sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data contoh polinom Legendre dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga contoh polinom Legendre harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini legendre dan syarat batas bola dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Memeriksa derajat polinom") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, contoh polinom Legendre meletakkan bekal bagi seluruh rangkaian legendre dan syarat batas bola. Ke depan, hasilnya diteruskan ke "Memeriksa derajat polinom", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Persamaan Diferensial, subbab ini menempati simpul yang menghubungkan legendre dan syarat batas bola dengan pakem Wronskian dan identitas Abel, variasi parameter, reduksi orde; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada contoh polinom Legendre, kekeliruan khas pembaca adalah tertukar antara contoh polinom Legendre dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>B. Memeriksa derajat polinom</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu memeriksa derajat polinom secara tepat dalam rangkaian legendre dan syarat batas bola. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai memeriksa derajat polinom — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok memeriksa derajat polinom dalam legendre dan syarat batas bola</li>
    <li>Kerangka: Cauchy-Euler coba x^m dan koefisien tak tentu kali x^ pangkat s; kerangka kerja terkait: kriteria Hurwitz bagian real negatif dan Lyapunov V dot negatif</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti memeriksa derajat polinom sebagaimana dirumuskan pakem cabang Persamaan Diferensial: Bessel, Legendre (Rodrigues), Hermite, Laguerre, dan Chebyshev. Pembaca dikenalkan pada kosakata pokoknya — memeriksa derajat polinom — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di legendre dan syarat batas bola, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur memeriksa derajat polinom diringkas oleh pakem cabang berikut: Cauchy-Euler coba x^m dan koefisien tak tentu kali x^ pangkat s. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi memeriksa derajat polinom pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus memeriksa derajat polinom dari awal sampai akhir: rumusan soal, penerapan pakem Bernoulli substitusi v = y^(1-n) dan Riccati solusi khusus pada memeriksa derajat polinom, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data memeriksa derajat polinom yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang memeriksa derajat polinom dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam legendre dan syarat batas bola. Ruang subbab sebelumnya ("Contoh polinom Legendre") dan subbab berikutnya ("Menyimpulkan sifat ortogonal") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Contoh polinom Legendre" sebagai bekal masuk; tanpa bekal itu, memeriksa derajat polinom kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Menyimpulkan sifat ortogonal", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Persamaan Diferensial ditopang oleh pakem PDP parabolik-eliptik-hiperbolik, d'Alembert, dan prinsip maksimum; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil memeriksa derajat polinom sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada memeriksa derajat polinom rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam legendre dan syarat batas bola. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem Cauchy-Euler coba x^m dan koefisien tak tentu kali x^ pangkat s, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>C. Menyimpulkan sifat ortogonal</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menyimpulkan sifat ortogonal secara tepat dalam rangkaian legendre dan syarat batas bola. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai menyimpulkan sifat ortogonal — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok menyimpulkan sifat ortogonal dalam legendre dan syarat batas bola</li>
    <li>Kerangka: Frobenius: selisih bulat memunculkan suku logaritma; dimensi hitung terkait: kriteria Hurwitz bagian real negatif dan Lyapunov V dot negatif</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah menyimpulkan sifat ortogonal, dibaca persis dalam pakem cabang Persamaan Diferensial: Bessel, Legendre (Rodrigues), Hermite, Laguerre, dan Chebyshev. Pembaca dikenalkan pada kosakata pokoknya — menyimpulkan sifat ortogonal — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di legendre dan syarat batas bola, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: Bernoulli substitusi v = y^(1-n) dan Riccati solusi khusus. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks menyimpulkan sifat ortogonal.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada menyimpulkan sifat ortogonal, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang legendre dan syarat batas bola yang memuat menyimpulkan sifat ortogonal: diketahui dan ditanyakan ditulis lebih dulu, pakem Cauchy-Euler coba x^m dan koefisien tak tentu kali x^ pangkat s diterapkan pada menyimpulkan sifat ortogonal baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada menyimpulkan sifat ortogonal diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada menyimpulkan sifat ortogonal, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam legendre dan syarat batas bola. Ruang subbab sebelumnya ("Memeriksa derajat polinom") dan subbab berikutnya ("Mencatat koefisien perluasan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Memeriksa derajat polinom" sebagai bekal masuk; tanpa bekal itu, menyimpulkan sifat ortogonal kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Mencatat koefisien perluasan", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Persamaan Diferensial, pokok ini bertumpu pada pakem Poincare-Bendixson bidang dua dan bifurkasi Hopf saddle-node dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada menyimpulkan sifat ortogonal ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (Bernoulli substitusi v = y^(1-n) dan Riccati solusi khusus); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>D. Mencatat koefisien perluasan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu mencatat koefisien perluasan secara tepat dalam rangkaian legendre dan syarat batas bola. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai mencatat koefisien perluasan — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mencatat koefisien perluasan dalam legendre dan syarat batas bola</li>
    <li>Kerangka: Bessel, Legendre (Rodrigues), Hermite, Laguerre, dan Chebyshev; kerangka kerja terkait: Poincare-Bendixson bidang dua dan bifurkasi Hopf saddle-node</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti mencatat koefisien perluasan sebagaimana dirumuskan pakem cabang Persamaan Diferensial: Cauchy-Euler coba x^m dan koefisien tak tentu kali x^ pangkat s. Istilah penyusunnya — mencatat koefisien perluasan — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam legendre dan syarat batas bola. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur mencatat koefisien perluasan diringkas oleh pakem cabang berikut: Bessel, Legendre (Rodrigues), Hermite, Laguerre, dan Chebyshev. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi mencatat koefisien perluasan pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus mencatat koefisien perluasan dari awal sampai akhir: rumusan soal, penerapan pakem Picard-Lindelöf: Lipschitz menjamin keunikan garis fase stabil pada mencatat koefisien perluasan, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data mencatat koefisien perluasan yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang mencatat koefisien perluasan dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini legendre dan syarat batas bola dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Menyimpulkan sifat ortogonal") dan subbab berikutnya ("Memeriksa derajat") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Menyimpulkan sifat ortogonal" sebagai bekal masuk; tanpa bekal itu, mencatat koefisien perluasan kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Memeriksa derajat", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Persamaan Diferensial ditopang oleh pakem Bernoulli substitusi v = y^(1-n) dan Riccati solusi khusus; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil mencatat koefisien perluasan sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>E. Memeriksa derajat</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu memeriksa derajat secara tepat dalam rangkaian legendre dan syarat batas bola. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil memeriksa derajat dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok memeriksa derajat dalam legendre dan syarat batas bola</li>
    <li>Kerangka: Laplace pergeseran e pangkat as, fungsi tangga, dan delta Dirac; dimensi hitung terkait: Poincare-Bendixson bidang dua dan bifurkasi Hopf saddle-node</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti memeriksa derajat sebagaimana dirumuskan pakem cabang Persamaan Diferensial: Bessel, Legendre (Rodrigues), Hermite, Laguerre, dan Chebyshev. Unsur istilah yang menyusunnya (memeriksa derajat) diurai lebih dulu, sebab kekeliruan pada legendre dan syarat batas bola umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur memeriksa derajat diringkas oleh pakem cabang berikut: PDP parabolik-eliptik-hiperbolik, d'Alembert, dan prinsip maksimum. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi memeriksa derajat pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus memeriksa derajat dari awal sampai akhir: rumusan soal, penerapan pakem persamaan eksak turunan parsial M terhadap y = N terhadap x pada memeriksa derajat, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data memeriksa derajat yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang memeriksa derajat dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam legendre dan syarat batas bola. Ruang subbab sebelumnya ("Mencatat koefisien perluasan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mencatat koefisien perluasan" sebagai bekal masuk; tanpa bekal itu, memeriksa derajat kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal legendre dan syarat batas bola untuk dipakai pada bab berikutnya, "Kajian kasus medan potensial berbatas". Kedudukan subbab ini pada cabang Persamaan Diferensial ditopang oleh pakem Bernoulli substitusi v = y^(1-n) dan Riccati solusi khusus; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil memeriksa derajat sebagai bahan mentahnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 18: Kajian kasus medan potensial berbatas</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Persamaan Legendre dan Polinomial Ortogonal" (Bidang Matematika, cabang Persamaan Diferensial, kelompok 03. Solusi Deret dan Fungsi Spesial). Isi bab bergerak melalui membaca data; Menyelesaikan; Menyimpulkan sifat ortogonal; Menyusun laporan. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan kajian kasus medan potensial berbatas sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Membaca data</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu membaca data secara tepat dalam rangkaian kajian kasus medan potensial berbatas. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok membaca data tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok membaca data dalam kajian kasus medan potensial berbatas</li>
    <li>Kerangka: matriks fundamental exp(At) dan Jordan memberi t e lambda t; dimensi hitung terkait: Poincare-Bendixson bidang dua dan bifurkasi Hopf saddle-node</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti membaca data sebagaimana dirumuskan pakem cabang Persamaan Diferensial: persamaan eksak turunan parsial M terhadap y = N terhadap x. Unsur istilah yang menyusunnya (membaca data) diurai lebih dulu, sebab kekeliruan pada kajian kasus medan potensial berbatas umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur membaca data diringkas oleh pakem cabang berikut: kriteria Hurwitz bagian real negatif dan Lyapunov V dot negatif. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi membaca data pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus membaca data dari awal sampai akhir: rumusan soal, penerapan pakem Bernoulli substitusi v = y^(1-n) dan Riccati solusi khusus pada membaca data, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data membaca data yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang membaca data dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam kajian kasus medan potensial berbatas. Ruang subbab berikutnya ("Menyelesaikan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, membaca data meletakkan bekal bagi seluruh rangkaian kajian kasus medan potensial berbatas. Ke depan, hasilnya diteruskan ke "Menyelesaikan", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Persamaan Diferensial ditopang oleh pakem Poincare-Bendixson bidang dua dan bifurkasi Hopf saddle-node; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil membaca data sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>B. Menyelesaikan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menyelesaikan secara tepat dalam rangkaian kajian kasus medan potensial berbatas. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil menyelesaikan dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok menyelesaikan dalam kajian kasus medan potensial berbatas</li>
    <li>Kerangka: kriteria Hurwitz bagian real negatif dan Lyapunov V dot negatif; kerangka kerja terkait: PDP parabolik-eliptik-hiperbolik, d'Alembert, dan prinsip maksimum</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti menyelesaikan sebagaimana dirumuskan pakem cabang Persamaan Diferensial: Bessel, Legendre (Rodrigues), Hermite, Laguerre, dan Chebyshev. Istilah penyusunnya — menyelesaikan — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam kajian kasus medan potensial berbatas. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur menyelesaikan diringkas oleh pakem cabang berikut: kriteria Hurwitz bagian real negatif dan Lyapunov V dot negatif. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi menyelesaikan pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus menyelesaikan dari awal sampai akhir: rumusan soal, penerapan pakem Cauchy-Euler coba x^m dan koefisien tak tentu kali x^ pangkat s pada menyelesaikan, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data menyelesaikan yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang menyelesaikan dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam kajian kasus medan potensial berbatas. Ruang subbab sebelumnya ("Membaca data") dan subbab berikutnya ("Menyimpulkan sifat ortogonal") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Membaca data" sebagai bekal masuk; tanpa bekal itu, menyelesaikan kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Menyimpulkan sifat ortogonal", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Persamaan Diferensial ditopang oleh pakem Laplace pergeseran e pangkat as, fungsi tangga, dan delta Dirac; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil menyelesaikan sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada menyelesaikan rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam kajian kasus medan potensial berbatas. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem kriteria Hurwitz bagian real negatif dan Lyapunov V dot negatif, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>C. Menyimpulkan sifat ortogonal</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menyimpulkan sifat ortogonal secara tepat dalam rangkaian kajian kasus medan potensial berbatas. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil menyimpulkan sifat ortogonal dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok menyimpulkan sifat ortogonal dalam kajian kasus medan potensial berbatas</li>
    <li>Kerangka: Poincare-Bendixson bidang dua dan bifurkasi Hopf saddle-node; dimensi hitung terkait: PDP parabolik-eliptik-hiperbolik, d'Alembert, dan prinsip maksimum</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: menyimpulkan sifat ortogonal dipahami mengikuti pakem cabang Persamaan Diferensial — Frobenius: selisih bulat memunculkan suku logaritma. Pembaca dikenalkan pada kosakata pokoknya — menyimpulkan sifat ortogonal — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di kajian kasus medan potensial berbatas, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada menyimpulkan sifat ortogonal bertumpu pada pakem cabang ini: persamaan eksak turunan parsial M terhadap y = N terhadap x. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal menyimpulkan sifat ortogonal dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi kajian kasus medan potensial berbatas diambil kasus yang memuat menyimpulkan sifat ortogonal, lalu menyimpulkan sifat ortogonal dikerjakan mengikuti pakem PDP parabolik-eliptik-hiperbolik, d'Alembert, dan prinsip maksimum sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data menyimpulkan sifat ortogonal dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga menyimpulkan sifat ortogonal harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam kajian kasus medan potensial berbatas. Ruang subbab sebelumnya ("Menyelesaikan") dan subbab berikutnya ("Menyusun laporan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Menyelesaikan" sebagai bekal masuk; tanpa bekal itu, menyimpulkan sifat ortogonal kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Menyusun laporan", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Persamaan Diferensial, subbab ini menempati simpul yang menghubungkan kajian kasus medan potensial berbatas dengan pakem Laplace pergeseran e pangkat as, fungsi tangga, dan delta Dirac; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada menyimpulkan sifat ortogonal, kekeliruan khas pembaca adalah tertukar antara menyimpulkan sifat ortogonal dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>D. Menyusun laporan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menyusun laporan secara tepat dalam rangkaian kajian kasus medan potensial berbatas. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok menyusun laporan tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok menyusun laporan dalam kajian kasus medan potensial berbatas</li>
    <li>Kerangka: PDP parabolik-eliptik-hiperbolik, d'Alembert, dan prinsip maksimum; kerangka kerja terkait: PDP parabolik-eliptik-hiperbolik, d'Alembert, dan prinsip maksimum</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti menyusun laporan sebagaimana dirumuskan pakem cabang Persamaan Diferensial: Wronskian dan identitas Abel, variasi parameter, reduksi orde. Istilah penyusunnya — menyusun laporan — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam kajian kasus medan potensial berbatas. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur menyusun laporan diringkas oleh pakem cabang berikut: Laplace pergeseran e pangkat as, fungsi tangga, dan delta Dirac. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi menyusun laporan pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus menyusun laporan dari awal sampai akhir: rumusan soal, penerapan pakem persamaan eksak turunan parsial M terhadap y = N terhadap x pada menyusun laporan, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data menyusun laporan yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang menyusun laporan dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam kajian kasus medan potensial berbatas. Ruang subbab sebelumnya ("Menyimpulkan sifat ortogonal") dan subbab berikutnya ("Mencatat koefisien perluasan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Menyimpulkan sifat ortogonal" sebagai bekal masuk; tanpa bekal itu, menyusun laporan kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Mencatat koefisien perluasan", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Persamaan Diferensial ditopang oleh pakem Poincare-Bendixson bidang dua dan bifurkasi Hopf saddle-node; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil menyusun laporan sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada menyusun laporan rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam kajian kasus medan potensial berbatas. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem Laplace pergeseran e pangkat as, fungsi tangga, dan delta Dirac, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>E. Mencatat koefisien perluasan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu mencatat koefisien perluasan secara tepat dalam rangkaian kajian kasus medan potensial berbatas. Pada akhir subbab, pembaca sanggup membedakan mencatat koefisien perluasan dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam kajian kasus medan potensial berbatas.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mencatat koefisien perluasan dalam kajian kasus medan potensial berbatas</li>
    <li>Kerangka: persamaan eksak turunan parsial M terhadap y = N terhadap x; dimensi hitung terkait: persamaan eksak turunan parsial M terhadap y = N terhadap x</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah mencatat koefisien perluasan, dibaca persis dalam pakem cabang Persamaan Diferensial: Cauchy-Euler coba x^m dan koefisien tak tentu kali x^ pangkat s. Istilah penyusunnya — mencatat koefisien perluasan — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam kajian kasus medan potensial berbatas. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: Laplace pergeseran e pangkat as, fungsi tangga, dan delta Dirac. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks mencatat koefisien perluasan.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada mencatat koefisien perluasan, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang kajian kasus medan potensial berbatas yang memuat mencatat koefisien perluasan: diketahui dan ditanyakan ditulis lebih dulu, pakem PDP parabolik-eliptik-hiperbolik, d'Alembert, dan prinsip maksimum diterapkan pada mencatat koefisien perluasan baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada mencatat koefisien perluasan diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada mencatat koefisien perluasan, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam kajian kasus medan potensial berbatas. Ruang subbab sebelumnya ("Menyusun laporan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Menyusun laporan" sebagai bekal masuk; tanpa bekal itu, mencatat koefisien perluasan kehilangan titik berangkatnya. Sebagai subbab penutup, pokok ini menjadi bekal akhir buku dan jembatan ke buku lain dalam kelompok 03. Solusi Deret dan Fungsi Spesial. Pada peta cabang Persamaan Diferensial, pokok ini bertumpu pada pakem Poincare-Bendixson bidang dua dan bifurkasi Hopf saddle-node dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>
