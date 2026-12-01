<h1>Fungsi Ortogonal Lanjutan: Laguerre, Hermite, dan Chebyshev</h1>

<h2>Daftar Bab Buku 12</h2>

<p><strong>Batas Cakupan:</strong> fungsi ortogonal Laguerre, Hermite, serta Chebyshev beserta persamaan dan sifatnya; fungsi Bessel serta Legendre menjadi milik Buku 10–11, deret serta perluasan Fourier menjadi milik cabang Calculus Buku 34, teori Sturm-Liouville menjadi milik rumpun 07.</p>

<details>
<summary><h2>Bab 1: Gagasan keluarga polinomial ortogonal</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Fungsi Ortogonal Lanjutan: Laguerre, Hermite, dan Chebyshev" (Bidang Matematika, cabang Persamaan Diferensial, kelompok 03. Solusi Deret dan Fungsi Spesial). Isi bab bergerak melalui bobot dan selang; Contoh kasus; Memeriksa hasil; Menyimpulkan. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan gagasan keluarga polinomial ortogonal sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Bobot dan selang</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan bobot dan selang secara tepat dalam rangkaian gagasan keluarga polinomial ortogonal. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok bobot tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bobot dalam gagasan keluarga polinomial ortogonal</li>
    <li>Pokok selang pada subbab ini</li>
    <li>Kerangka: Bernoulli substitusi v = y^(1-n) dan Riccati solusi khusus; dimensi hitung terkait: Cauchy-Euler coba x^m dan koefisien tak tentu kali x^ pangkat s</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti bobot dan selang sebagaimana dirumuskan pakem cabang Persamaan Diferensial: Cauchy-Euler coba x^m dan koefisien tak tentu kali x^ pangkat s. Unsur istilah yang menyusunnya (bobot; selang) diurai lebih dulu, sebab kekeliruan pada gagasan keluarga polinomial ortogonal umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur bobot dan selang diringkas oleh pakem cabang berikut: Frobenius: selisih bulat memunculkan suku logaritma. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi bobot dan selang pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus bobot dari awal sampai akhir: rumusan soal, penerapan pakem matriks fundamental exp(At) dan Jordan memberi t e lambda t pada bobot dan selang, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data bobot yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang bobot dan selang dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini gagasan keluarga polinomial ortogonal dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Contoh kasus") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, bobot dan selang meletakkan bekal bagi seluruh rangkaian gagasan keluarga polinomial ortogonal. Ke depan, hasilnya diteruskan ke "Contoh kasus", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Persamaan Diferensial ditopang oleh pakem kriteria Hurwitz bagian real negatif dan Lyapunov V dot negatif; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil bobot dan selang sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>B. Contoh kasus</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan contoh kasus secara tepat dalam rangkaian gagasan keluarga polinomial ortogonal. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil contoh kasus dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok contoh kasus dalam gagasan keluarga polinomial ortogonal</li>
    <li>Kerangka: Picard-Lindelöf: Lipschitz menjamin keunikan garis fase stabil; kerangka kerja terkait: Cauchy-Euler coba x^m dan koefisien tak tentu kali x^ pangkat s</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti contoh kasus sebagaimana dirumuskan pakem cabang Persamaan Diferensial: Laplace pergeseran e pangkat as, fungsi tangga, dan delta Dirac. Istilah penyusunnya — contoh kasus — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam gagasan keluarga polinomial ortogonal. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur contoh kasus diringkas oleh pakem cabang berikut: Bessel, Legendre (Rodrigues), Hermite, Laguerre, dan Chebyshev. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi contoh kasus pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus contoh kasus dari awal sampai akhir: rumusan soal, penerapan pakem PDP parabolik-eliptik-hiperbolik, d'Alembert, dan prinsip maksimum pada contoh kasus, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data contoh kasus yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang contoh kasus dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam gagasan keluarga polinomial ortogonal. Ruang subbab sebelumnya ("Bobot dan selang") dan subbab berikutnya ("Memeriksa hasil") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bobot dan selang" sebagai bekal masuk; tanpa bekal itu, contoh kasus kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Memeriksa hasil", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Persamaan Diferensial ditopang oleh pakem Wronskian dan identitas Abel, variasi parameter, reduksi orde; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil contoh kasus sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>C. Memeriksa hasil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu memeriksa hasil secara tepat dalam rangkaian gagasan keluarga polinomial ortogonal. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil memeriksa hasil dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok memeriksa hasil dalam gagasan keluarga polinomial ortogonal</li>
    <li>Kerangka: Wronskian dan identitas Abel, variasi parameter, reduksi orde; dimensi hitung terkait: Frobenius: selisih bulat memunculkan suku logaritma</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: memeriksa hasil dipahami mengikuti pakem cabang Persamaan Diferensial — Bernoulli substitusi v = y^(1-n) dan Riccati solusi khusus. Istilah penyusunnya — memeriksa hasil — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam gagasan keluarga polinomial ortogonal. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada memeriksa hasil bertumpu pada pakem cabang ini: Poincare-Bendixson bidang dua dan bifurkasi Hopf saddle-node. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal memeriksa hasil dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi gagasan keluarga polinomial ortogonal diambil kasus yang memuat memeriksa hasil, lalu memeriksa hasil dikerjakan mengikuti pakem Picard-Lindelöf: Lipschitz menjamin keunikan garis fase stabil sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data memeriksa hasil dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga memeriksa hasil harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam gagasan keluarga polinomial ortogonal. Ruang subbab sebelumnya ("Contoh kasus") dan subbab berikutnya ("Menyimpulkan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Contoh kasus" sebagai bekal masuk; tanpa bekal itu, memeriksa hasil kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Menyimpulkan", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Persamaan Diferensial, subbab ini menempati simpul yang menghubungkan gagasan keluarga polinomial ortogonal dengan pakem Frobenius: selisih bulat memunculkan suku logaritma; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>D. Menyimpulkan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menyimpulkan secara tepat dalam rangkaian gagasan keluarga polinomial ortogonal. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai menyimpulkan — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok menyimpulkan dalam gagasan keluarga polinomial ortogonal</li>
    <li>Kerangka: Cauchy-Euler coba x^m dan koefisien tak tentu kali x^ pangkat s; kerangka kerja terkait: Frobenius: selisih bulat memunculkan suku logaritma</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah menyimpulkan, dibaca persis dalam pakem cabang Persamaan Diferensial: PDP parabolik-eliptik-hiperbolik, d'Alembert, dan prinsip maksimum. Unsur istilah yang menyusunnya (menyimpulkan) diurai lebih dulu, sebab kekeliruan pada gagasan keluarga polinomial ortogonal umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: Frobenius: selisih bulat memunculkan suku logaritma. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks menyimpulkan.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada menyimpulkan, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang gagasan keluarga polinomial ortogonal yang memuat menyimpulkan: diketahui dan ditanyakan ditulis lebih dulu, pakem Picard-Lindelöf: Lipschitz menjamin keunikan garis fase stabil diterapkan pada menyimpulkan baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada menyimpulkan diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada menyimpulkan, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam gagasan keluarga polinomial ortogonal. Ruang subbab sebelumnya ("Memeriksa hasil") dan subbab berikutnya ("Latihan menyusun polinom ortogonal") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Memeriksa hasil" sebagai bekal masuk; tanpa bekal itu, menyimpulkan kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Latihan menyusun polinom ortogonal", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Persamaan Diferensial, pokok ini bertumpu pada pakem persamaan eksak turunan parsial M terhadap y = N terhadap x dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>E. Latihan menyusun polinom ortogonal</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan latihan menyusun polinom ortogonal secara tepat dalam rangkaian gagasan keluarga polinomial ortogonal. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai latihan menyusun polinom ortogonal — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok latihan menyusun polinom ortogonal dalam gagasan keluarga polinomial ortogonal</li>
    <li>Kerangka: Frobenius: selisih bulat memunculkan suku logaritma; dimensi hitung terkait: Frobenius: selisih bulat memunculkan suku logaritma</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti latihan menyusun polinom ortogonal sebagaimana dirumuskan pakem cabang Persamaan Diferensial: Picard-Lindelöf: Lipschitz menjamin keunikan garis fase stabil. Istilah penyusunnya — latihan menyusun polinom ortogonal — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam gagasan keluarga polinomial ortogonal. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur latihan menyusun polinom ortogonal diringkas oleh pakem cabang berikut: matriks fundamental exp(At) dan Jordan memberi t e lambda t. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi latihan menyusun polinom ortogonal pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus latihan menyusun polinom ortogonal dari awal sampai akhir: rumusan soal, penerapan pakem Bernoulli substitusi v = y^(1-n) dan Riccati solusi khusus pada latihan menyusun polinom ortogonal, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data latihan menyusun polinom ortogonal yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang latihan menyusun polinom ortogonal dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam gagasan keluarga polinomial ortogonal. Ruang subbab sebelumnya ("Menyimpulkan") dan subbab berikutnya ("Memeriksa bobot") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Menyimpulkan" sebagai bekal masuk; tanpa bekal itu, latihan menyusun polinom ortogonal kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Memeriksa bobot", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Persamaan Diferensial ditopang oleh pakem PDP parabolik-eliptik-hiperbolik, d'Alembert, dan prinsip maksimum; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil latihan menyusun polinom ortogonal sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada latihan menyusun polinom ortogonal rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam gagasan keluarga polinomial ortogonal. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem matriks fundamental exp(At) dan Jordan memberi t e lambda t, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>F. Memeriksa bobot</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu memeriksa bobot secara tepat dalam rangkaian gagasan keluarga polinomial ortogonal. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok memeriksa bobot tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok memeriksa bobot dalam gagasan keluarga polinomial ortogonal</li>
    <li>Kerangka: Bessel, Legendre (Rodrigues), Hermite, Laguerre, dan Chebyshev; kerangka kerja terkait: Bessel, Legendre (Rodrigues), Hermite, Laguerre, dan Chebyshev</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah memeriksa bobot, dibaca persis dalam pakem cabang Persamaan Diferensial: Wronskian dan identitas Abel, variasi parameter, reduksi orde. Unsur istilah yang menyusunnya (memeriksa bobot) diurai lebih dulu, sebab kekeliruan pada gagasan keluarga polinomial ortogonal umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: Frobenius: selisih bulat memunculkan suku logaritma. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks memeriksa bobot.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada memeriksa bobot, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang gagasan keluarga polinomial ortogonal yang memuat memeriksa bobot: diketahui dan ditanyakan ditulis lebih dulu, pakem persamaan eksak turunan parsial M terhadap y = N terhadap x diterapkan pada memeriksa bobot baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada memeriksa bobot diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada memeriksa bobot, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam gagasan keluarga polinomial ortogonal. Ruang subbab sebelumnya ("Latihan menyusun polinom ortogonal") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Latihan menyusun polinom ortogonal" sebagai bekal masuk; tanpa bekal itu, memeriksa bobot kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal gagasan keluarga polinomial ortogonal untuk dipakai pada bab berikutnya, "Persamaan dan sifat Laguerre". Pada peta cabang Persamaan Diferensial, pokok ini bertumpu pada pakem Bessel, Legendre (Rodrigues), Hermite, Laguerre, dan Chebyshev dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 2: Persamaan dan sifat Laguerre</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Fungsi Ortogonal Lanjutan: Laguerre, Hermite, dan Chebyshev" (Bidang Matematika, cabang Persamaan Diferensial, kelompok 03. Solusi Deret dan Fungsi Spesial). Isi bab bergerak melalui bentuk baku; Contoh kasus; Memeriksa hasil; Menyimpulkan. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan persamaan dan sifat Laguerre sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Bentuk baku</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan bentuk baku secara tepat dalam rangkaian persamaan dan sifat Laguerre. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok bentuk baku tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bentuk baku dalam persamaan dan sifat Laguerre</li>
    <li>Kerangka: Laplace pergeseran e pangkat as, fungsi tangga, dan delta Dirac; dimensi hitung terkait: Bessel, Legendre (Rodrigues), Hermite, Laguerre, dan Chebyshev</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti bentuk baku sebagaimana dirumuskan pakem cabang Persamaan Diferensial: Bessel, Legendre (Rodrigues), Hermite, Laguerre, dan Chebyshev. Istilah penyusunnya — bentuk baku — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam persamaan dan sifat Laguerre. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur bentuk baku diringkas oleh pakem cabang berikut: persamaan eksak turunan parsial M terhadap y = N terhadap x. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi bentuk baku pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus bentuk baku dari awal sampai akhir: rumusan soal, penerapan pakem Bernoulli substitusi v = y^(1-n) dan Riccati solusi khusus pada bentuk baku, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data bentuk baku yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang bentuk baku dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam persamaan dan sifat Laguerre. Ruang subbab berikutnya ("Contoh kasus") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, bentuk baku meletakkan bekal bagi seluruh rangkaian persamaan dan sifat Laguerre. Ke depan, hasilnya diteruskan ke "Contoh kasus", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Persamaan Diferensial ditopang oleh pakem Poincare-Bendixson bidang dua dan bifurkasi Hopf saddle-node; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil bentuk baku sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada bentuk baku rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam persamaan dan sifat Laguerre. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem persamaan eksak turunan parsial M terhadap y = N terhadap x, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>B. Contoh kasus</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan contoh kasus secara tepat dalam rangkaian persamaan dan sifat Laguerre. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai contoh kasus — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok contoh kasus dalam persamaan dan sifat Laguerre</li>
    <li>Kerangka: matriks fundamental exp(At) dan Jordan memberi t e lambda t; kerangka kerja terkait: Bessel, Legendre (Rodrigues), Hermite, Laguerre, dan Chebyshev</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah contoh kasus, dibaca persis dalam pakem cabang Persamaan Diferensial: persamaan eksak turunan parsial M terhadap y = N terhadap x. Pembaca dikenalkan pada kosakata pokoknya — contoh kasus — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di persamaan dan sifat Laguerre, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: Bessel, Legendre (Rodrigues), Hermite, Laguerre, dan Chebyshev. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks contoh kasus.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada contoh kasus, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang persamaan dan sifat Laguerre yang memuat contoh kasus: diketahui dan ditanyakan ditulis lebih dulu, pakem Frobenius: selisih bulat memunculkan suku logaritma diterapkan pada contoh kasus baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada contoh kasus diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada contoh kasus, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam persamaan dan sifat Laguerre. Ruang subbab sebelumnya ("Bentuk baku") dan subbab berikutnya ("Memeriksa hasil") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bentuk baku" sebagai bekal masuk; tanpa bekal itu, contoh kasus kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Memeriksa hasil", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Persamaan Diferensial, pokok ini bertumpu pada pakem Poincare-Bendixson bidang dua dan bifurkasi Hopf saddle-node dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>C. Memeriksa hasil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu memeriksa hasil secara tepat dalam rangkaian persamaan dan sifat Laguerre. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok memeriksa hasil tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok memeriksa hasil dalam persamaan dan sifat Laguerre</li>
    <li>Kerangka: kriteria Hurwitz bagian real negatif dan Lyapunov V dot negatif; dimensi hitung terkait: Laplace pergeseran e pangkat as, fungsi tangga, dan delta Dirac</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: memeriksa hasil dipahami mengikuti pakem cabang Persamaan Diferensial — Bessel, Legendre (Rodrigues), Hermite, Laguerre, dan Chebyshev. Istilah penyusunnya — memeriksa hasil — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam persamaan dan sifat Laguerre. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada memeriksa hasil bertumpu pada pakem cabang ini: persamaan eksak turunan parsial M terhadap y = N terhadap x. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal memeriksa hasil dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi persamaan dan sifat Laguerre diambil kasus yang memuat memeriksa hasil, lalu memeriksa hasil dikerjakan mengikuti pakem kriteria Hurwitz bagian real negatif dan Lyapunov V dot negatif sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data memeriksa hasil dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga memeriksa hasil harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam persamaan dan sifat Laguerre. Ruang subbab sebelumnya ("Contoh kasus") dan subbab berikutnya ("Menyimpulkan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Contoh kasus" sebagai bekal masuk; tanpa bekal itu, memeriksa hasil kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Menyimpulkan", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Persamaan Diferensial, subbab ini menempati simpul yang menghubungkan persamaan dan sifat Laguerre dengan pakem Wronskian dan identitas Abel, variasi parameter, reduksi orde; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada memeriksa hasil, kekeliruan khas pembaca adalah tertukar antara memeriksa hasil dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>D. Menyimpulkan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menyimpulkan secara tepat dalam rangkaian persamaan dan sifat Laguerre. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai menyimpulkan — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok menyimpulkan dalam persamaan dan sifat Laguerre</li>
    <li>Kerangka: Poincare-Bendixson bidang dua dan bifurkasi Hopf saddle-node; kerangka kerja terkait: Laplace pergeseran e pangkat as, fungsi tangga, dan delta Dirac</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti menyimpulkan sebagaimana dirumuskan pakem cabang Persamaan Diferensial: persamaan eksak turunan parsial M terhadap y = N terhadap x. Istilah penyusunnya — menyimpulkan — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam persamaan dan sifat Laguerre. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur menyimpulkan diringkas oleh pakem cabang berikut: Bessel, Legendre (Rodrigues), Hermite, Laguerre, dan Chebyshev. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi menyimpulkan pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus menyimpulkan dari awal sampai akhir: rumusan soal, penerapan pakem Frobenius: selisih bulat memunculkan suku logaritma pada menyimpulkan, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data menyimpulkan yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang menyimpulkan dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam persamaan dan sifat Laguerre. Ruang subbab sebelumnya ("Memeriksa hasil") dan subbab berikutnya ("Memeriksa bobot") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Memeriksa hasil" sebagai bekal masuk; tanpa bekal itu, menyimpulkan kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Memeriksa bobot", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Persamaan Diferensial ditopang oleh pakem Cauchy-Euler coba x^m dan koefisien tak tentu kali x^ pangkat s; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil menyimpulkan sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>E. Memeriksa bobot</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu memeriksa bobot secara tepat dalam rangkaian persamaan dan sifat Laguerre. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai memeriksa bobot — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok memeriksa bobot dalam persamaan dan sifat Laguerre</li>
    <li>Kerangka: PDP parabolik-eliptik-hiperbolik, d'Alembert, dan prinsip maksimum; dimensi hitung terkait: Laplace pergeseran e pangkat as, fungsi tangga, dan delta Dirac</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah memeriksa bobot, dibaca persis dalam pakem cabang Persamaan Diferensial: persamaan eksak turunan parsial M terhadap y = N terhadap x. Istilah penyusunnya — memeriksa bobot — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam persamaan dan sifat Laguerre. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: Bessel, Legendre (Rodrigues), Hermite, Laguerre, dan Chebyshev. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks memeriksa bobot.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada memeriksa bobot, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang persamaan dan sifat Laguerre yang memuat memeriksa bobot: diketahui dan ditanyakan ditulis lebih dulu, pakem Bernoulli substitusi v = y^(1-n) dan Riccati solusi khusus diterapkan pada memeriksa bobot baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada memeriksa bobot diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada memeriksa bobot, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam persamaan dan sifat Laguerre. Ruang subbab sebelumnya ("Menyimpulkan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Menyimpulkan" sebagai bekal masuk; tanpa bekal itu, memeriksa bobot kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal persamaan dan sifat Laguerre untuk dipakai pada bab berikutnya, "Polinomial Laguerre tingkat rendah". Pada peta cabang Persamaan Diferensial, pokok ini bertumpu pada pakem PDP parabolik-eliptik-hiperbolik, d'Alembert, dan prinsip maksimum dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 3: Polinomial Laguerre tingkat rendah</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Fungsi Ortogonal Lanjutan: Laguerre, Hermite, dan Chebyshev" (Bidang Matematika, cabang Persamaan Diferensial, kelompok 03. Solusi Deret dan Fungsi Spesial). Isi bab bergerak melalui contoh kasus; Memeriksa hasil; Menyimpulkan; Mencatat hasil. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan polinomial Laguerre tingkat rendah sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Contoh kasus</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan contoh kasus secara tepat dalam rangkaian polinomial Laguerre tingkat rendah. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai contoh kasus — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok contoh kasus dalam polinomial Laguerre tingkat rendah</li>
    <li>Kerangka: persamaan eksak turunan parsial M terhadap y = N terhadap x; dimensi hitung terkait: matriks fundamental exp(At) dan Jordan memberi t e lambda t</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: contoh kasus dipahami mengikuti pakem cabang Persamaan Diferensial — Bessel, Legendre (Rodrigues), Hermite, Laguerre, dan Chebyshev. Unsur istilah yang menyusunnya (contoh kasus) diurai lebih dulu, sebab kekeliruan pada polinomial Laguerre tingkat rendah umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada contoh kasus bertumpu pada pakem cabang ini: Frobenius: selisih bulat memunculkan suku logaritma. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal contoh kasus dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi polinomial Laguerre tingkat rendah diambil kasus yang memuat contoh kasus, lalu contoh kasus dikerjakan mengikuti pakem Wronskian dan identitas Abel, variasi parameter, reduksi orde sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data contoh kasus dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga contoh kasus harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam polinomial Laguerre tingkat rendah. Ruang subbab berikutnya ("Memeriksa hasil") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, contoh kasus meletakkan bekal bagi seluruh rangkaian polinomial Laguerre tingkat rendah. Ke depan, hasilnya diteruskan ke "Memeriksa hasil", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Persamaan Diferensial, subbab ini menempati simpul yang menghubungkan polinomial Laguerre tingkat rendah dengan pakem Poincare-Bendixson bidang dua dan bifurkasi Hopf saddle-node; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>B. Memeriksa hasil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu memeriksa hasil secara tepat dalam rangkaian polinomial Laguerre tingkat rendah. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok memeriksa hasil tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok memeriksa hasil dalam polinomial Laguerre tingkat rendah</li>
    <li>Kerangka: Bernoulli substitusi v = y^(1-n) dan Riccati solusi khusus; kerangka kerja terkait: matriks fundamental exp(At) dan Jordan memberi t e lambda t</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah memeriksa hasil, dibaca persis dalam pakem cabang Persamaan Diferensial: Bessel, Legendre (Rodrigues), Hermite, Laguerre, dan Chebyshev. Istilah penyusunnya — memeriksa hasil — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam polinomial Laguerre tingkat rendah. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: Laplace pergeseran e pangkat as, fungsi tangga, dan delta Dirac. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks memeriksa hasil.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada memeriksa hasil, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang polinomial Laguerre tingkat rendah yang memuat memeriksa hasil: diketahui dan ditanyakan ditulis lebih dulu, pakem Frobenius: selisih bulat memunculkan suku logaritma diterapkan pada memeriksa hasil baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada memeriksa hasil diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada memeriksa hasil, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam polinomial Laguerre tingkat rendah. Ruang subbab sebelumnya ("Contoh kasus") dan subbab berikutnya ("Menyimpulkan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Contoh kasus" sebagai bekal masuk; tanpa bekal itu, memeriksa hasil kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Menyimpulkan", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Persamaan Diferensial, pokok ini bertumpu pada pakem kriteria Hurwitz bagian real negatif dan Lyapunov V dot negatif dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>C. Menyimpulkan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menyimpulkan secara tepat dalam rangkaian polinomial Laguerre tingkat rendah. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil menyimpulkan dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok menyimpulkan dalam polinomial Laguerre tingkat rendah</li>
    <li>Kerangka: Picard-Lindelöf: Lipschitz menjamin keunikan garis fase stabil; dimensi hitung terkait: matriks fundamental exp(At) dan Jordan memberi t e lambda t</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah menyimpulkan, dibaca persis dalam pakem cabang Persamaan Diferensial: Bessel, Legendre (Rodrigues), Hermite, Laguerre, dan Chebyshev. Istilah penyusunnya — menyimpulkan — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam polinomial Laguerre tingkat rendah. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: Frobenius: selisih bulat memunculkan suku logaritma. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks menyimpulkan.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada menyimpulkan, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang polinomial Laguerre tingkat rendah yang memuat menyimpulkan: diketahui dan ditanyakan ditulis lebih dulu, pakem Cauchy-Euler coba x^m dan koefisien tak tentu kali x^ pangkat s diterapkan pada menyimpulkan baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada menyimpulkan diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada menyimpulkan, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam polinomial Laguerre tingkat rendah. Ruang subbab sebelumnya ("Memeriksa hasil") dan subbab berikutnya ("Mencatat hasil") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Memeriksa hasil" sebagai bekal masuk; tanpa bekal itu, menyimpulkan kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Mencatat hasil", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Persamaan Diferensial, pokok ini bertumpu pada pakem Wronskian dan identitas Abel, variasi parameter, reduksi orde dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>D. Mencatat hasil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu mencatat hasil secara tepat dalam rangkaian polinomial Laguerre tingkat rendah. Pada akhir subbab, pembaca sanggup membedakan mencatat hasil dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam polinomial Laguerre tingkat rendah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mencatat hasil dalam polinomial Laguerre tingkat rendah</li>
    <li>Kerangka: Wronskian dan identitas Abel, variasi parameter, reduksi orde; kerangka kerja terkait: kriteria Hurwitz bagian real negatif dan Lyapunov V dot negatif</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti mencatat hasil sebagaimana dirumuskan pakem cabang Persamaan Diferensial: Bessel, Legendre (Rodrigues), Hermite, Laguerre, dan Chebyshev. Istilah penyusunnya — mencatat hasil — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam polinomial Laguerre tingkat rendah. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur mencatat hasil diringkas oleh pakem cabang berikut: kriteria Hurwitz bagian real negatif dan Lyapunov V dot negatif. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi mencatat hasil pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus mencatat hasil dari awal sampai akhir: rumusan soal, penerapan pakem matriks fundamental exp(At) dan Jordan memberi t e lambda t pada mencatat hasil, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data mencatat hasil yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang mencatat hasil dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini polinomial Laguerre tingkat rendah dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Menyimpulkan") dan subbab berikutnya ("Latihan menyusun polinom ortogonal") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Menyimpulkan" sebagai bekal masuk; tanpa bekal itu, mencatat hasil kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Latihan menyusun polinom ortogonal", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Persamaan Diferensial ditopang oleh pakem Wronskian dan identitas Abel, variasi parameter, reduksi orde; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil mencatat hasil sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>E. Latihan menyusun polinom ortogonal</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan latihan menyusun polinom ortogonal secara tepat dalam rangkaian polinomial Laguerre tingkat rendah. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil latihan menyusun polinom ortogonal dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok latihan menyusun polinom ortogonal dalam polinomial Laguerre tingkat rendah</li>
    <li>Kerangka: Cauchy-Euler coba x^m dan koefisien tak tentu kali x^ pangkat s; dimensi hitung terkait: kriteria Hurwitz bagian real negatif dan Lyapunov V dot negatif</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti latihan menyusun polinom ortogonal sebagaimana dirumuskan pakem cabang Persamaan Diferensial: Bessel, Legendre (Rodrigues), Hermite, Laguerre, dan Chebyshev. Pembaca dikenalkan pada kosakata pokoknya — latihan menyusun polinom ortogonal — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di polinomial Laguerre tingkat rendah, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur latihan menyusun polinom ortogonal diringkas oleh pakem cabang berikut: Wronskian dan identitas Abel, variasi parameter, reduksi orde. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi latihan menyusun polinom ortogonal pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus latihan menyusun polinom ortogonal dari awal sampai akhir: rumusan soal, penerapan pakem Picard-Lindelöf: Lipschitz menjamin keunikan garis fase stabil pada latihan menyusun polinom ortogonal, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data latihan menyusun polinom ortogonal yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang latihan menyusun polinom ortogonal dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam polinomial Laguerre tingkat rendah. Ruang subbab sebelumnya ("Mencatat hasil") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mencatat hasil" sebagai bekal masuk; tanpa bekal itu, latihan menyusun polinom ortogonal kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal polinomial Laguerre tingkat rendah untuk dipakai pada bab berikutnya, "Ortogonalitas Laguerre". Kedudukan subbab ini pada cabang Persamaan Diferensial ditopang oleh pakem Frobenius: selisih bulat memunculkan suku logaritma; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil latihan menyusun polinom ortogonal sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada latihan menyusun polinom ortogonal rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam polinomial Laguerre tingkat rendah. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem Wronskian dan identitas Abel, variasi parameter, reduksi orde, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

</details>

<details>
<summary><h2>Bab 4: Ortogonalitas Laguerre</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Fungsi Ortogonal Lanjutan: Laguerre, Hermite, dan Chebyshev" (Bidang Matematika, cabang Persamaan Diferensial, kelompok 03. Solusi Deret dan Fungsi Spesial). Isi bab bergerak melalui bobot eksponen; Contoh kasus; Memeriksa hasil; Menyimpulkan. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan ortogonalitas Laguerre sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Bobot eksponen</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan bobot eksponen secara tepat dalam rangkaian ortogonalitas Laguerre. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok bobot eksponen tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bobot eksponen dalam ortogonalitas Laguerre</li>
    <li>Kerangka: Frobenius: selisih bulat memunculkan suku logaritma; dimensi hitung terkait: kriteria Hurwitz bagian real negatif dan Lyapunov V dot negatif</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: bobot eksponen dipahami mengikuti pakem cabang Persamaan Diferensial — Bessel, Legendre (Rodrigues), Hermite, Laguerre, dan Chebyshev. Unsur istilah yang menyusunnya (bobot eksponen) diurai lebih dulu, sebab kekeliruan pada ortogonalitas Laguerre umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada bobot eksponen bertumpu pada pakem cabang ini: Cauchy-Euler coba x^m dan koefisien tak tentu kali x^ pangkat s. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal bobot eksponen dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi ortogonalitas Laguerre diambil kasus yang memuat bobot eksponen, lalu bobot eksponen dikerjakan mengikuti pakem Poincare-Bendixson bidang dua dan bifurkasi Hopf saddle-node sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data bobot eksponen dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga bobot eksponen harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini ortogonalitas Laguerre dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Contoh kasus") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, bobot eksponen meletakkan bekal bagi seluruh rangkaian ortogonalitas Laguerre. Ke depan, hasilnya diteruskan ke "Contoh kasus", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Persamaan Diferensial, subbab ini menempati simpul yang menghubungkan ortogonalitas Laguerre dengan pakem Picard-Lindelöf: Lipschitz menjamin keunikan garis fase stabil; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada bobot eksponen, kekeliruan khas pembaca adalah tertukar antara bobot eksponen dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>B. Contoh kasus</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan contoh kasus secara tepat dalam rangkaian ortogonalitas Laguerre. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai contoh kasus — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok contoh kasus dalam ortogonalitas Laguerre</li>
    <li>Kerangka: Bessel, Legendre (Rodrigues), Hermite, Laguerre, dan Chebyshev; kerangka kerja terkait: Poincare-Bendixson bidang dua dan bifurkasi Hopf saddle-node</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: contoh kasus dipahami mengikuti pakem cabang Persamaan Diferensial — Bessel, Legendre (Rodrigues), Hermite, Laguerre, dan Chebyshev. Unsur istilah yang menyusunnya (contoh kasus) diurai lebih dulu, sebab kekeliruan pada ortogonalitas Laguerre umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada contoh kasus bertumpu pada pakem cabang ini: matriks fundamental exp(At) dan Jordan memberi t e lambda t. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal contoh kasus dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi ortogonalitas Laguerre diambil kasus yang memuat contoh kasus, lalu contoh kasus dikerjakan mengikuti pakem persamaan eksak turunan parsial M terhadap y = N terhadap x sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data contoh kasus dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga contoh kasus harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini ortogonalitas Laguerre dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Bobot eksponen") dan subbab berikutnya ("Memeriksa hasil") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bobot eksponen" sebagai bekal masuk; tanpa bekal itu, contoh kasus kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Memeriksa hasil", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Persamaan Diferensial, subbab ini menempati simpul yang menghubungkan ortogonalitas Laguerre dengan pakem Cauchy-Euler coba x^m dan koefisien tak tentu kali x^ pangkat s; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>C. Memeriksa hasil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu memeriksa hasil secara tepat dalam rangkaian ortogonalitas Laguerre. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil memeriksa hasil dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok memeriksa hasil dalam ortogonalitas Laguerre</li>
    <li>Kerangka: Laplace pergeseran e pangkat as, fungsi tangga, dan delta Dirac; dimensi hitung terkait: Poincare-Bendixson bidang dua dan bifurkasi Hopf saddle-node</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti memeriksa hasil sebagaimana dirumuskan pakem cabang Persamaan Diferensial: Bessel, Legendre (Rodrigues), Hermite, Laguerre, dan Chebyshev. Unsur istilah yang menyusunnya (memeriksa hasil) diurai lebih dulu, sebab kekeliruan pada ortogonalitas Laguerre umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur memeriksa hasil diringkas oleh pakem cabang berikut: Cauchy-Euler coba x^m dan koefisien tak tentu kali x^ pangkat s. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi memeriksa hasil pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus memeriksa hasil dari awal sampai akhir: rumusan soal, penerapan pakem kriteria Hurwitz bagian real negatif dan Lyapunov V dot negatif pada memeriksa hasil, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data memeriksa hasil yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang memeriksa hasil dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam ortogonalitas Laguerre. Ruang subbab sebelumnya ("Contoh kasus") dan subbab berikutnya ("Menyimpulkan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Contoh kasus" sebagai bekal masuk; tanpa bekal itu, memeriksa hasil kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Menyimpulkan", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Persamaan Diferensial ditopang oleh pakem Frobenius: selisih bulat memunculkan suku logaritma; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil memeriksa hasil sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada memeriksa hasil rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam ortogonalitas Laguerre. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem Cauchy-Euler coba x^m dan koefisien tak tentu kali x^ pangkat s, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>D. Menyimpulkan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menyimpulkan secara tepat dalam rangkaian ortogonalitas Laguerre. Pada akhir subbab, pembaca sanggup membedakan menyimpulkan dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam ortogonalitas Laguerre.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok menyimpulkan dalam ortogonalitas Laguerre</li>
    <li>Kerangka: matriks fundamental exp(At) dan Jordan memberi t e lambda t; kerangka kerja terkait: Poincare-Bendixson bidang dua dan bifurkasi Hopf saddle-node</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah menyimpulkan, dibaca persis dalam pakem cabang Persamaan Diferensial: Bessel, Legendre (Rodrigues), Hermite, Laguerre, dan Chebyshev. Unsur istilah yang menyusunnya (menyimpulkan) diurai lebih dulu, sebab kekeliruan pada ortogonalitas Laguerre umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: Cauchy-Euler coba x^m dan koefisien tak tentu kali x^ pangkat s. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks menyimpulkan.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada menyimpulkan, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang ortogonalitas Laguerre yang memuat menyimpulkan: diketahui dan ditanyakan ditulis lebih dulu, pakem kriteria Hurwitz bagian real negatif dan Lyapunov V dot negatif diterapkan pada menyimpulkan baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada menyimpulkan diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada menyimpulkan, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam ortogonalitas Laguerre. Ruang subbab sebelumnya ("Memeriksa hasil") dan subbab berikutnya ("Latihan menyusun polinom ortogonal") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Memeriksa hasil" sebagai bekal masuk; tanpa bekal itu, menyimpulkan kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Latihan menyusun polinom ortogonal", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Persamaan Diferensial, pokok ini bertumpu pada pakem Picard-Lindelöf: Lipschitz menjamin keunikan garis fase stabil dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada menyimpulkan ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (Cauchy-Euler coba x^m dan koefisien tak tentu kali x^ pangkat s); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>E. Latihan menyusun polinom ortogonal</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan latihan menyusun polinom ortogonal secara tepat dalam rangkaian ortogonalitas Laguerre. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai latihan menyusun polinom ortogonal — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok latihan menyusun polinom ortogonal dalam ortogonalitas Laguerre</li>
    <li>Kerangka: kriteria Hurwitz bagian real negatif dan Lyapunov V dot negatif; dimensi hitung terkait: PDP parabolik-eliptik-hiperbolik, d'Alembert, dan prinsip maksimum</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah latihan menyusun polinom ortogonal, dibaca persis dalam pakem cabang Persamaan Diferensial: Bessel, Legendre (Rodrigues), Hermite, Laguerre, dan Chebyshev. Istilah penyusunnya — latihan menyusun polinom ortogonal — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam ortogonalitas Laguerre. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: Cauchy-Euler coba x^m dan koefisien tak tentu kali x^ pangkat s. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks latihan menyusun polinom ortogonal.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada latihan menyusun polinom ortogonal, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang ortogonalitas Laguerre yang memuat latihan menyusun polinom ortogonal: diketahui dan ditanyakan ditulis lebih dulu, pakem Wronskian dan identitas Abel, variasi parameter, reduksi orde diterapkan pada latihan menyusun polinom ortogonal baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada latihan menyusun polinom ortogonal diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada latihan menyusun polinom ortogonal, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini ortogonalitas Laguerre dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Menyimpulkan") dan subbab berikutnya ("Memeriksa bobot") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Menyimpulkan" sebagai bekal masuk; tanpa bekal itu, latihan menyusun polinom ortogonal kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Memeriksa bobot", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Persamaan Diferensial, pokok ini bertumpu pada pakem PDP parabolik-eliptik-hiperbolik, d'Alembert, dan prinsip maksimum dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada latihan menyusun polinom ortogonal ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (Cauchy-Euler coba x^m dan koefisien tak tentu kali x^ pangkat s); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>F. Memeriksa bobot</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu memeriksa bobot secara tepat dalam rangkaian ortogonalitas Laguerre. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok memeriksa bobot tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok memeriksa bobot dalam ortogonalitas Laguerre</li>
    <li>Kerangka: Poincare-Bendixson bidang dua dan bifurkasi Hopf saddle-node; kerangka kerja terkait: PDP parabolik-eliptik-hiperbolik, d'Alembert, dan prinsip maksimum</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti memeriksa bobot sebagaimana dirumuskan pakem cabang Persamaan Diferensial: Bessel, Legendre (Rodrigues), Hermite, Laguerre, dan Chebyshev. Unsur istilah yang menyusunnya (memeriksa bobot) diurai lebih dulu, sebab kekeliruan pada ortogonalitas Laguerre umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur memeriksa bobot diringkas oleh pakem cabang berikut: Cauchy-Euler coba x^m dan koefisien tak tentu kali x^ pangkat s. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi memeriksa bobot pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus memeriksa bobot dari awal sampai akhir: rumusan soal, penerapan pakem persamaan eksak turunan parsial M terhadap y = N terhadap x pada memeriksa bobot, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data memeriksa bobot yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang memeriksa bobot dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam ortogonalitas Laguerre. Ruang subbab sebelumnya ("Latihan menyusun polinom ortogonal") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Latihan menyusun polinom ortogonal" sebagai bekal masuk; tanpa bekal itu, memeriksa bobot kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal ortogonalitas Laguerre untuk dipakai pada bab berikutnya, "Persamaan Hermite". Kedudukan subbab ini pada cabang Persamaan Diferensial ditopang oleh pakem Picard-Lindelöf: Lipschitz menjamin keunikan garis fase stabil; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil memeriksa bobot sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada memeriksa bobot rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam ortogonalitas Laguerre. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem Cauchy-Euler coba x^m dan koefisien tak tentu kali x^ pangkat s, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

</details>

<details>
<summary><h2>Bab 5: Persamaan Hermite</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Fungsi Ortogonal Lanjutan: Laguerre, Hermite, dan Chebyshev" (Bidang Matematika, cabang Persamaan Diferensial, kelompok 03. Solusi Deret dan Fungsi Spesial). Isi bab bergerak melalui bentuk baku; Contoh kasus; Memeriksa hasil; Menyimpulkan. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan persamaan Hermite sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Bentuk baku</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan bentuk baku secara tepat dalam rangkaian persamaan Hermite. Pada akhir subbab, pembaca sanggup membedakan bentuk baku dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam persamaan Hermite.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bentuk baku dalam persamaan Hermite</li>
    <li>Kerangka: PDP parabolik-eliptik-hiperbolik, d'Alembert, dan prinsip maksimum; dimensi hitung terkait: PDP parabolik-eliptik-hiperbolik, d'Alembert, dan prinsip maksimum</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti bentuk baku sebagaimana dirumuskan pakem cabang Persamaan Diferensial: persamaan eksak turunan parsial M terhadap y = N terhadap x. Istilah penyusunnya — bentuk baku — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam persamaan Hermite. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur bentuk baku diringkas oleh pakem cabang berikut: Bessel, Legendre (Rodrigues), Hermite, Laguerre, dan Chebyshev. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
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
  <p>Di sini persamaan Hermite dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Contoh kasus") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, bentuk baku meletakkan bekal bagi seluruh rangkaian persamaan Hermite. Ke depan, hasilnya diteruskan ke "Contoh kasus", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Persamaan Diferensial ditopang oleh pakem Frobenius: selisih bulat memunculkan suku logaritma; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil bentuk baku sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>B. Contoh kasus</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan contoh kasus secara tepat dalam rangkaian persamaan Hermite. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil contoh kasus dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok contoh kasus dalam persamaan Hermite</li>
    <li>Kerangka: persamaan eksak turunan parsial M terhadap y = N terhadap x; kerangka kerja terkait: persamaan eksak turunan parsial M terhadap y = N terhadap x</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah contoh kasus, dibaca persis dalam pakem cabang Persamaan Diferensial: persamaan eksak turunan parsial M terhadap y = N terhadap x. Pembaca dikenalkan pada kosakata pokoknya — contoh kasus — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di persamaan Hermite, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: Bessel, Legendre (Rodrigues), Hermite, Laguerre, dan Chebyshev. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks contoh kasus.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada contoh kasus, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang persamaan Hermite yang memuat contoh kasus: diketahui dan ditanyakan ditulis lebih dulu, pakem Wronskian dan identitas Abel, variasi parameter, reduksi orde diterapkan pada contoh kasus baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada contoh kasus diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada contoh kasus, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam persamaan Hermite. Ruang subbab sebelumnya ("Bentuk baku") dan subbab berikutnya ("Memeriksa hasil") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bentuk baku" sebagai bekal masuk; tanpa bekal itu, contoh kasus kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Memeriksa hasil", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Persamaan Diferensial, pokok ini bertumpu pada pakem Bernoulli substitusi v = y^(1-n) dan Riccati solusi khusus dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>C. Memeriksa hasil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu memeriksa hasil secara tepat dalam rangkaian persamaan Hermite. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil memeriksa hasil dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok memeriksa hasil dalam persamaan Hermite</li>
    <li>Kerangka: Bernoulli substitusi v = y^(1-n) dan Riccati solusi khusus; dimensi hitung terkait: persamaan eksak turunan parsial M terhadap y = N terhadap x</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti memeriksa hasil sebagaimana dirumuskan pakem cabang Persamaan Diferensial: persamaan eksak turunan parsial M terhadap y = N terhadap x. Istilah penyusunnya — memeriksa hasil — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam persamaan Hermite. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur memeriksa hasil diringkas oleh pakem cabang berikut: Bessel, Legendre (Rodrigues), Hermite, Laguerre, dan Chebyshev. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi memeriksa hasil pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus memeriksa hasil dari awal sampai akhir: rumusan soal, penerapan pakem Frobenius: selisih bulat memunculkan suku logaritma pada memeriksa hasil, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data memeriksa hasil yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang memeriksa hasil dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini persamaan Hermite dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Contoh kasus") dan subbab berikutnya ("Menyimpulkan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Contoh kasus" sebagai bekal masuk; tanpa bekal itu, memeriksa hasil kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Menyimpulkan", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Persamaan Diferensial ditopang oleh pakem Wronskian dan identitas Abel, variasi parameter, reduksi orde; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil memeriksa hasil sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>D. Menyimpulkan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menyimpulkan secara tepat dalam rangkaian persamaan Hermite. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil menyimpulkan dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok menyimpulkan dalam persamaan Hermite</li>
    <li>Kerangka: Picard-Lindelöf: Lipschitz menjamin keunikan garis fase stabil; kerangka kerja terkait: persamaan eksak turunan parsial M terhadap y = N terhadap x</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: menyimpulkan dipahami mengikuti pakem cabang Persamaan Diferensial — persamaan eksak turunan parsial M terhadap y = N terhadap x. Istilah penyusunnya — menyimpulkan — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam persamaan Hermite. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada menyimpulkan bertumpu pada pakem cabang ini: Bessel, Legendre (Rodrigues), Hermite, Laguerre, dan Chebyshev. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal menyimpulkan dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi persamaan Hermite diambil kasus yang memuat menyimpulkan, lalu menyimpulkan dikerjakan mengikuti pakem Bernoulli substitusi v = y^(1-n) dan Riccati solusi khusus sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data menyimpulkan dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga menyimpulkan harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini persamaan Hermite dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Memeriksa hasil") dan subbab berikutnya ("Memeriksa bobot") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Memeriksa hasil" sebagai bekal masuk; tanpa bekal itu, menyimpulkan kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Memeriksa bobot", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Persamaan Diferensial, subbab ini menempati simpul yang menghubungkan persamaan Hermite dengan pakem PDP parabolik-eliptik-hiperbolik, d'Alembert, dan prinsip maksimum; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>E. Memeriksa bobot</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu memeriksa bobot secara tepat dalam rangkaian persamaan Hermite. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil memeriksa bobot dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok memeriksa bobot dalam persamaan Hermite</li>
    <li>Kerangka: Wronskian dan identitas Abel, variasi parameter, reduksi orde; dimensi hitung terkait: Bernoulli substitusi v = y^(1-n) dan Riccati solusi khusus</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti memeriksa bobot sebagaimana dirumuskan pakem cabang Persamaan Diferensial: Bessel, Legendre (Rodrigues), Hermite, Laguerre, dan Chebyshev. Istilah penyusunnya — memeriksa bobot — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam persamaan Hermite. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur memeriksa bobot diringkas oleh pakem cabang berikut: persamaan eksak turunan parsial M terhadap y = N terhadap x. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi memeriksa bobot pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus memeriksa bobot dari awal sampai akhir: rumusan soal, penerapan pakem Cauchy-Euler coba x^m dan koefisien tak tentu kali x^ pangkat s pada memeriksa bobot, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data memeriksa bobot yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang memeriksa bobot dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini persamaan Hermite dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Menyimpulkan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Menyimpulkan" sebagai bekal masuk; tanpa bekal itu, memeriksa bobot kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal persamaan Hermite untuk dipakai pada bab berikutnya, "Polinomial Hermite tingkat rendah". Kedudukan subbab ini pada cabang Persamaan Diferensial ditopang oleh pakem Bernoulli substitusi v = y^(1-n) dan Riccati solusi khusus; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil memeriksa bobot sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada memeriksa bobot rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam persamaan Hermite. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem persamaan eksak turunan parsial M terhadap y = N terhadap x, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

</details>

<details>
<summary><h2>Bab 6: Polinomial Hermite tingkat rendah</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Fungsi Ortogonal Lanjutan: Laguerre, Hermite, dan Chebyshev" (Bidang Matematika, cabang Persamaan Diferensial, kelompok 03. Solusi Deret dan Fungsi Spesial). Isi bab bergerak melalui contoh kasus; Memeriksa hasil; Menyimpulkan; Mencatat hasil. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan polinomial Hermite tingkat rendah sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Contoh kasus</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan contoh kasus secara tepat dalam rangkaian polinomial Hermite tingkat rendah. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok contoh kasus tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok contoh kasus dalam polinomial Hermite tingkat rendah</li>
    <li>Kerangka: Cauchy-Euler coba x^m dan koefisien tak tentu kali x^ pangkat s; dimensi hitung terkait: Bernoulli substitusi v = y^(1-n) dan Riccati solusi khusus</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah contoh kasus, dibaca persis dalam pakem cabang Persamaan Diferensial: Bessel, Legendre (Rodrigues), Hermite, Laguerre, dan Chebyshev. Unsur istilah yang menyusunnya (contoh kasus) diurai lebih dulu, sebab kekeliruan pada polinomial Hermite tingkat rendah umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: kriteria Hurwitz bagian real negatif dan Lyapunov V dot negatif. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks contoh kasus.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada contoh kasus, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang polinomial Hermite tingkat rendah yang memuat contoh kasus: diketahui dan ditanyakan ditulis lebih dulu, pakem Cauchy-Euler coba x^m dan koefisien tak tentu kali x^ pangkat s diterapkan pada contoh kasus baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada contoh kasus diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada contoh kasus, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini polinomial Hermite tingkat rendah dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Memeriksa hasil") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, contoh kasus meletakkan bekal bagi seluruh rangkaian polinomial Hermite tingkat rendah. Ke depan, hasilnya diteruskan ke "Memeriksa hasil", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Persamaan Diferensial, pokok ini bertumpu pada pakem Picard-Lindelöf: Lipschitz menjamin keunikan garis fase stabil dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>B. Memeriksa hasil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu memeriksa hasil secara tepat dalam rangkaian polinomial Hermite tingkat rendah. Pada akhir subbab, pembaca sanggup membedakan memeriksa hasil dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam polinomial Hermite tingkat rendah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok memeriksa hasil dalam polinomial Hermite tingkat rendah</li>
    <li>Kerangka: Frobenius: selisih bulat memunculkan suku logaritma; kerangka kerja terkait: Bernoulli substitusi v = y^(1-n) dan Riccati solusi khusus</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti memeriksa hasil sebagaimana dirumuskan pakem cabang Persamaan Diferensial: Bessel, Legendre (Rodrigues), Hermite, Laguerre, dan Chebyshev. Pembaca dikenalkan pada kosakata pokoknya — memeriksa hasil — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di polinomial Hermite tingkat rendah, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur memeriksa hasil diringkas oleh pakem cabang berikut: matriks fundamental exp(At) dan Jordan memberi t e lambda t. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi memeriksa hasil pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus memeriksa hasil dari awal sampai akhir: rumusan soal, penerapan pakem Picard-Lindelöf: Lipschitz menjamin keunikan garis fase stabil pada memeriksa hasil, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data memeriksa hasil yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang memeriksa hasil dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam polinomial Hermite tingkat rendah. Ruang subbab sebelumnya ("Contoh kasus") dan subbab berikutnya ("Menyimpulkan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Contoh kasus" sebagai bekal masuk; tanpa bekal itu, memeriksa hasil kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Menyimpulkan", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Persamaan Diferensial ditopang oleh pakem Poincare-Bendixson bidang dua dan bifurkasi Hopf saddle-node; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil memeriksa hasil sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>C. Menyimpulkan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menyimpulkan secara tepat dalam rangkaian polinomial Hermite tingkat rendah. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai menyimpulkan — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok menyimpulkan dalam polinomial Hermite tingkat rendah</li>
    <li>Kerangka: Bessel, Legendre (Rodrigues), Hermite, Laguerre, dan Chebyshev; dimensi hitung terkait: Picard-Lindelöf: Lipschitz menjamin keunikan garis fase stabil</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti menyimpulkan sebagaimana dirumuskan pakem cabang Persamaan Diferensial: Bessel, Legendre (Rodrigues), Hermite, Laguerre, dan Chebyshev. Unsur istilah yang menyusunnya (menyimpulkan) diurai lebih dulu, sebab kekeliruan pada polinomial Hermite tingkat rendah umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur menyimpulkan diringkas oleh pakem cabang berikut: Bernoulli substitusi v = y^(1-n) dan Riccati solusi khusus. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi menyimpulkan pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus menyimpulkan dari awal sampai akhir: rumusan soal, penerapan pakem matriks fundamental exp(At) dan Jordan memberi t e lambda t pada menyimpulkan, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data menyimpulkan yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang menyimpulkan dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam polinomial Hermite tingkat rendah. Ruang subbab sebelumnya ("Memeriksa hasil") dan subbab berikutnya ("Mencatat hasil") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Memeriksa hasil" sebagai bekal masuk; tanpa bekal itu, menyimpulkan kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Mencatat hasil", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Persamaan Diferensial ditopang oleh pakem Laplace pergeseran e pangkat as, fungsi tangga, dan delta Dirac; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil menyimpulkan sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada menyimpulkan rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam polinomial Hermite tingkat rendah. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem Bernoulli substitusi v = y^(1-n) dan Riccati solusi khusus, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>D. Mencatat hasil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu mencatat hasil secara tepat dalam rangkaian polinomial Hermite tingkat rendah. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok mencatat hasil tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mencatat hasil dalam polinomial Hermite tingkat rendah</li>
    <li>Kerangka: Laplace pergeseran e pangkat as, fungsi tangga, dan delta Dirac; kerangka kerja terkait: Picard-Lindelöf: Lipschitz menjamin keunikan garis fase stabil</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti mencatat hasil sebagaimana dirumuskan pakem cabang Persamaan Diferensial: Bessel, Legendre (Rodrigues), Hermite, Laguerre, dan Chebyshev. Unsur istilah yang menyusunnya (mencatat hasil) diurai lebih dulu, sebab kekeliruan pada polinomial Hermite tingkat rendah umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur mencatat hasil diringkas oleh pakem cabang berikut: persamaan eksak turunan parsial M terhadap y = N terhadap x. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi mencatat hasil pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus mencatat hasil dari awal sampai akhir: rumusan soal, penerapan pakem Picard-Lindelöf: Lipschitz menjamin keunikan garis fase stabil pada mencatat hasil, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data mencatat hasil yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang mencatat hasil dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam polinomial Hermite tingkat rendah. Ruang subbab sebelumnya ("Menyimpulkan") dan subbab berikutnya ("Latihan menyusun polinom ortogonal") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Menyimpulkan" sebagai bekal masuk; tanpa bekal itu, mencatat hasil kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Latihan menyusun polinom ortogonal", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Persamaan Diferensial ditopang oleh pakem PDP parabolik-eliptik-hiperbolik, d'Alembert, dan prinsip maksimum; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil mencatat hasil sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada mencatat hasil rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam polinomial Hermite tingkat rendah. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem persamaan eksak turunan parsial M terhadap y = N terhadap x, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>E. Latihan menyusun polinom ortogonal</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan latihan menyusun polinom ortogonal secara tepat dalam rangkaian polinomial Hermite tingkat rendah. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai latihan menyusun polinom ortogonal — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok latihan menyusun polinom ortogonal dalam polinomial Hermite tingkat rendah</li>
    <li>Kerangka: matriks fundamental exp(At) dan Jordan memberi t e lambda t; dimensi hitung terkait: Picard-Lindelöf: Lipschitz menjamin keunikan garis fase stabil</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah latihan menyusun polinom ortogonal, dibaca persis dalam pakem cabang Persamaan Diferensial: Bessel, Legendre (Rodrigues), Hermite, Laguerre, dan Chebyshev. Istilah penyusunnya — latihan menyusun polinom ortogonal — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam polinomial Hermite tingkat rendah. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: persamaan eksak turunan parsial M terhadap y = N terhadap x. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks latihan menyusun polinom ortogonal.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada latihan menyusun polinom ortogonal, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang polinomial Hermite tingkat rendah yang memuat latihan menyusun polinom ortogonal: diketahui dan ditanyakan ditulis lebih dulu, pakem Picard-Lindelöf: Lipschitz menjamin keunikan garis fase stabil diterapkan pada latihan menyusun polinom ortogonal baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada latihan menyusun polinom ortogonal diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada latihan menyusun polinom ortogonal, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam polinomial Hermite tingkat rendah. Ruang subbab sebelumnya ("Mencatat hasil") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mencatat hasil" sebagai bekal masuk; tanpa bekal itu, latihan menyusun polinom ortogonal kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal polinomial Hermite tingkat rendah untuk dipakai pada bab berikutnya, "Ortogonalitas Hermite". Pada peta cabang Persamaan Diferensial, pokok ini bertumpu pada pakem Poincare-Bendixson bidang dua dan bifurkasi Hopf saddle-node dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada latihan menyusun polinom ortogonal ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (persamaan eksak turunan parsial M terhadap y = N terhadap x); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

</details>

<details>
<summary><h2>Bab 7: Ortogonalitas Hermite</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Fungsi Ortogonal Lanjutan: Laguerre, Hermite, dan Chebyshev" (Bidang Matematika, cabang Persamaan Diferensial, kelompok 03. Solusi Deret dan Fungsi Spesial). Isi bab bergerak melalui bobot lonceng; Contoh kasus; Memeriksa hasil; Menyimpulkan. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan ortogonalitas Hermite sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Bobot lonceng</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan bobot lonceng secara tepat dalam rangkaian ortogonalitas Hermite. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai bobot lonceng — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bobot lonceng dalam ortogonalitas Hermite</li>
    <li>Kerangka: kriteria Hurwitz bagian real negatif dan Lyapunov V dot negatif; dimensi hitung terkait: Wronskian dan identitas Abel, variasi parameter, reduksi orde</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: bobot lonceng dipahami mengikuti pakem cabang Persamaan Diferensial — Bessel, Legendre (Rodrigues), Hermite, Laguerre, dan Chebyshev. Istilah penyusunnya — bobot lonceng — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam ortogonalitas Hermite. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada bobot lonceng bertumpu pada pakem cabang ini: Picard-Lindelöf: Lipschitz menjamin keunikan garis fase stabil. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal bobot lonceng dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi ortogonalitas Hermite diambil kasus yang memuat bobot lonceng, lalu bobot lonceng dikerjakan mengikuti pakem Bernoulli substitusi v = y^(1-n) dan Riccati solusi khusus sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data bobot lonceng dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga bobot lonceng harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam ortogonalitas Hermite. Ruang subbab berikutnya ("Contoh kasus") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, bobot lonceng meletakkan bekal bagi seluruh rangkaian ortogonalitas Hermite. Ke depan, hasilnya diteruskan ke "Contoh kasus", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Persamaan Diferensial, subbab ini menempati simpul yang menghubungkan ortogonalitas Hermite dengan pakem PDP parabolik-eliptik-hiperbolik, d'Alembert, dan prinsip maksimum; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>B. Contoh kasus</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan contoh kasus secara tepat dalam rangkaian ortogonalitas Hermite. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil contoh kasus dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok contoh kasus dalam ortogonalitas Hermite</li>
    <li>Kerangka: Poincare-Bendixson bidang dua dan bifurkasi Hopf saddle-node; kerangka kerja terkait: Wronskian dan identitas Abel, variasi parameter, reduksi orde</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah contoh kasus, dibaca persis dalam pakem cabang Persamaan Diferensial: Bessel, Legendre (Rodrigues), Hermite, Laguerre, dan Chebyshev. Unsur istilah yang menyusunnya (contoh kasus) diurai lebih dulu, sebab kekeliruan pada ortogonalitas Hermite umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: Bernoulli substitusi v = y^(1-n) dan Riccati solusi khusus. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks contoh kasus.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada contoh kasus, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang ortogonalitas Hermite yang memuat contoh kasus: diketahui dan ditanyakan ditulis lebih dulu, pakem Poincare-Bendixson bidang dua dan bifurkasi Hopf saddle-node diterapkan pada contoh kasus baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada contoh kasus diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada contoh kasus, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam ortogonalitas Hermite. Ruang subbab sebelumnya ("Bobot lonceng") dan subbab berikutnya ("Memeriksa hasil") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bobot lonceng" sebagai bekal masuk; tanpa bekal itu, contoh kasus kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Memeriksa hasil", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Persamaan Diferensial, pokok ini bertumpu pada pakem Frobenius: selisih bulat memunculkan suku logaritma dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada contoh kasus ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (Bernoulli substitusi v = y^(1-n) dan Riccati solusi khusus); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>C. Memeriksa hasil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu memeriksa hasil secara tepat dalam rangkaian ortogonalitas Hermite. Pada akhir subbab, pembaca sanggup membedakan memeriksa hasil dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam ortogonalitas Hermite.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok memeriksa hasil dalam ortogonalitas Hermite</li>
    <li>Kerangka: PDP parabolik-eliptik-hiperbolik, d'Alembert, dan prinsip maksimum; dimensi hitung terkait: Wronskian dan identitas Abel, variasi parameter, reduksi orde</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: memeriksa hasil dipahami mengikuti pakem cabang Persamaan Diferensial — Bessel, Legendre (Rodrigues), Hermite, Laguerre, dan Chebyshev. Pembaca dikenalkan pada kosakata pokoknya — memeriksa hasil — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di ortogonalitas Hermite, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada memeriksa hasil bertumpu pada pakem cabang ini: kriteria Hurwitz bagian real negatif dan Lyapunov V dot negatif. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal memeriksa hasil dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi ortogonalitas Hermite diambil kasus yang memuat memeriksa hasil, lalu memeriksa hasil dikerjakan mengikuti pakem PDP parabolik-eliptik-hiperbolik, d'Alembert, dan prinsip maksimum sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data memeriksa hasil dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga memeriksa hasil harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam ortogonalitas Hermite. Ruang subbab sebelumnya ("Contoh kasus") dan subbab berikutnya ("Menyimpulkan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Contoh kasus" sebagai bekal masuk; tanpa bekal itu, memeriksa hasil kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Menyimpulkan", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Persamaan Diferensial, subbab ini menempati simpul yang menghubungkan ortogonalitas Hermite dengan pakem Frobenius: selisih bulat memunculkan suku logaritma; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>D. Menyimpulkan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menyimpulkan secara tepat dalam rangkaian ortogonalitas Hermite. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok menyimpulkan tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok menyimpulkan dalam ortogonalitas Hermite</li>
    <li>Kerangka: persamaan eksak turunan parsial M terhadap y = N terhadap x; kerangka kerja terkait: Cauchy-Euler coba x^m dan koefisien tak tentu kali x^ pangkat s</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah menyimpulkan, dibaca persis dalam pakem cabang Persamaan Diferensial: Bessel, Legendre (Rodrigues), Hermite, Laguerre, dan Chebyshev. Pembaca dikenalkan pada kosakata pokoknya — menyimpulkan — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di ortogonalitas Hermite, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: Poincare-Bendixson bidang dua dan bifurkasi Hopf saddle-node. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks menyimpulkan.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada menyimpulkan, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang ortogonalitas Hermite yang memuat menyimpulkan: diketahui dan ditanyakan ditulis lebih dulu, pakem kriteria Hurwitz bagian real negatif dan Lyapunov V dot negatif diterapkan pada menyimpulkan baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada menyimpulkan diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada menyimpulkan, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam ortogonalitas Hermite. Ruang subbab sebelumnya ("Memeriksa hasil") dan subbab berikutnya ("Latihan menyusun polinom ortogonal") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Memeriksa hasil" sebagai bekal masuk; tanpa bekal itu, menyimpulkan kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Latihan menyusun polinom ortogonal", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Persamaan Diferensial, pokok ini bertumpu pada pakem matriks fundamental exp(At) dan Jordan memberi t e lambda t dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>E. Latihan menyusun polinom ortogonal</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan latihan menyusun polinom ortogonal secara tepat dalam rangkaian ortogonalitas Hermite. Pada akhir subbab, pembaca sanggup membedakan latihan menyusun polinom ortogonal dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam ortogonalitas Hermite.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok latihan menyusun polinom ortogonal dalam ortogonalitas Hermite</li>
    <li>Kerangka: Bernoulli substitusi v = y^(1-n) dan Riccati solusi khusus; dimensi hitung terkait: Cauchy-Euler coba x^m dan koefisien tak tentu kali x^ pangkat s</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: latihan menyusun polinom ortogonal dipahami mengikuti pakem cabang Persamaan Diferensial — Bessel, Legendre (Rodrigues), Hermite, Laguerre, dan Chebyshev. Pembaca dikenalkan pada kosakata pokoknya — latihan menyusun polinom ortogonal — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di ortogonalitas Hermite, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada latihan menyusun polinom ortogonal bertumpu pada pakem cabang ini: Picard-Lindelöf: Lipschitz menjamin keunikan garis fase stabil. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal latihan menyusun polinom ortogonal dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi ortogonalitas Hermite diambil kasus yang memuat latihan menyusun polinom ortogonal, lalu latihan menyusun polinom ortogonal dikerjakan mengikuti pakem Bernoulli substitusi v = y^(1-n) dan Riccati solusi khusus sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data latihan menyusun polinom ortogonal dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga latihan menyusun polinom ortogonal harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam ortogonalitas Hermite. Ruang subbab sebelumnya ("Menyimpulkan") dan subbab berikutnya ("Memeriksa bobot") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Menyimpulkan" sebagai bekal masuk; tanpa bekal itu, latihan menyusun polinom ortogonal kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Memeriksa bobot", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Persamaan Diferensial, subbab ini menempati simpul yang menghubungkan ortogonalitas Hermite dengan pakem persamaan eksak turunan parsial M terhadap y = N terhadap x; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada latihan menyusun polinom ortogonal, kekeliruan khas pembaca adalah tertukar antara latihan menyusun polinom ortogonal dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>F. Memeriksa bobot</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu memeriksa bobot secara tepat dalam rangkaian ortogonalitas Hermite. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil memeriksa bobot dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok memeriksa bobot dalam ortogonalitas Hermite</li>
    <li>Kerangka: Picard-Lindelöf: Lipschitz menjamin keunikan garis fase stabil; kerangka kerja terkait: Cauchy-Euler coba x^m dan koefisien tak tentu kali x^ pangkat s</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti memeriksa bobot sebagaimana dirumuskan pakem cabang Persamaan Diferensial: Bessel, Legendre (Rodrigues), Hermite, Laguerre, dan Chebyshev. Pembaca dikenalkan pada kosakata pokoknya — memeriksa bobot — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di ortogonalitas Hermite, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur memeriksa bobot diringkas oleh pakem cabang berikut: Poincare-Bendixson bidang dua dan bifurkasi Hopf saddle-node. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi memeriksa bobot pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus memeriksa bobot dari awal sampai akhir: rumusan soal, penerapan pakem Cauchy-Euler coba x^m dan koefisien tak tentu kali x^ pangkat s pada memeriksa bobot, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data memeriksa bobot yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang memeriksa bobot dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam ortogonalitas Hermite. Ruang subbab sebelumnya ("Latihan menyusun polinom ortogonal") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Latihan menyusun polinom ortogonal" sebagai bekal masuk; tanpa bekal itu, memeriksa bobot kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal ortogonalitas Hermite untuk dipakai pada bab berikutnya, "Hubungan rekursi Hermite". Kedudukan subbab ini pada cabang Persamaan Diferensial ditopang oleh pakem matriks fundamental exp(At) dan Jordan memberi t e lambda t; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil memeriksa bobot sebagai bahan mentahnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 8: Hubungan rekursi Hermite</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Fungsi Ortogonal Lanjutan: Laguerre, Hermite, dan Chebyshev" (Bidang Matematika, cabang Persamaan Diferensial, kelompok 03. Solusi Deret dan Fungsi Spesial). Isi bab bergerak melalui contoh kasus; Memeriksa hasil; Menyimpulkan; Mencatat hasil. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan hubungan rekursi Hermite sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Contoh kasus</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan contoh kasus secara tepat dalam rangkaian hubungan rekursi Hermite. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai contoh kasus — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok contoh kasus dalam hubungan rekursi Hermite</li>
    <li>Kerangka: Wronskian dan identitas Abel, variasi parameter, reduksi orde; dimensi hitung terkait: Frobenius: selisih bulat memunculkan suku logaritma</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: contoh kasus dipahami mengikuti pakem cabang Persamaan Diferensial — Bessel, Legendre (Rodrigues), Hermite, Laguerre, dan Chebyshev. Unsur istilah yang menyusunnya (contoh kasus) diurai lebih dulu, sebab kekeliruan pada hubungan rekursi Hermite umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada contoh kasus bertumpu pada pakem cabang ini: Picard-Lindelöf: Lipschitz menjamin keunikan garis fase stabil. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal contoh kasus dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi hubungan rekursi Hermite diambil kasus yang memuat contoh kasus, lalu contoh kasus dikerjakan mengikuti pakem Frobenius: selisih bulat memunculkan suku logaritma sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data contoh kasus dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga contoh kasus harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini hubungan rekursi Hermite dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Memeriksa hasil") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, contoh kasus meletakkan bekal bagi seluruh rangkaian hubungan rekursi Hermite. Ke depan, hasilnya diteruskan ke "Memeriksa hasil", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Persamaan Diferensial, subbab ini menempati simpul yang menghubungkan hubungan rekursi Hermite dengan pakem kriteria Hurwitz bagian real negatif dan Lyapunov V dot negatif; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>B. Memeriksa hasil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu memeriksa hasil secara tepat dalam rangkaian hubungan rekursi Hermite. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai memeriksa hasil — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok memeriksa hasil dalam hubungan rekursi Hermite</li>
    <li>Kerangka: Cauchy-Euler coba x^m dan koefisien tak tentu kali x^ pangkat s; kerangka kerja terkait: Frobenius: selisih bulat memunculkan suku logaritma</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: memeriksa hasil dipahami mengikuti pakem cabang Persamaan Diferensial — Bessel, Legendre (Rodrigues), Hermite, Laguerre, dan Chebyshev. Unsur istilah yang menyusunnya (memeriksa hasil) diurai lebih dulu, sebab kekeliruan pada hubungan rekursi Hermite umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada memeriksa hasil bertumpu pada pakem cabang ini: Wronskian dan identitas Abel, variasi parameter, reduksi orde. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal memeriksa hasil dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi hubungan rekursi Hermite diambil kasus yang memuat memeriksa hasil, lalu memeriksa hasil dikerjakan mengikuti pakem PDP parabolik-eliptik-hiperbolik, d'Alembert, dan prinsip maksimum sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data memeriksa hasil dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga memeriksa hasil harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam hubungan rekursi Hermite. Ruang subbab sebelumnya ("Contoh kasus") dan subbab berikutnya ("Menyimpulkan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Contoh kasus" sebagai bekal masuk; tanpa bekal itu, memeriksa hasil kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Menyimpulkan", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Persamaan Diferensial, subbab ini menempati simpul yang menghubungkan hubungan rekursi Hermite dengan pakem Laplace pergeseran e pangkat as, fungsi tangga, dan delta Dirac; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>C. Menyimpulkan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menyimpulkan secara tepat dalam rangkaian hubungan rekursi Hermite. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai menyimpulkan — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok menyimpulkan dalam hubungan rekursi Hermite</li>
    <li>Kerangka: Frobenius: selisih bulat memunculkan suku logaritma; dimensi hitung terkait: Frobenius: selisih bulat memunculkan suku logaritma</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti menyimpulkan sebagaimana dirumuskan pakem cabang Persamaan Diferensial: Bessel, Legendre (Rodrigues), Hermite, Laguerre, dan Chebyshev. Pembaca dikenalkan pada kosakata pokoknya — menyimpulkan — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di hubungan rekursi Hermite, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur menyimpulkan diringkas oleh pakem cabang berikut: Picard-Lindelöf: Lipschitz menjamin keunikan garis fase stabil. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi menyimpulkan pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus menyimpulkan dari awal sampai akhir: rumusan soal, penerapan pakem persamaan eksak turunan parsial M terhadap y = N terhadap x pada menyimpulkan, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data menyimpulkan yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang menyimpulkan dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam hubungan rekursi Hermite. Ruang subbab sebelumnya ("Memeriksa hasil") dan subbab berikutnya ("Mencatat hasil") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Memeriksa hasil" sebagai bekal masuk; tanpa bekal itu, menyimpulkan kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Mencatat hasil", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Persamaan Diferensial ditopang oleh pakem Laplace pergeseran e pangkat as, fungsi tangga, dan delta Dirac; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil menyimpulkan sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>D. Mencatat hasil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu mencatat hasil secara tepat dalam rangkaian hubungan rekursi Hermite. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai mencatat hasil — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mencatat hasil dalam hubungan rekursi Hermite</li>
    <li>Kerangka: Bessel, Legendre (Rodrigues), Hermite, Laguerre, dan Chebyshev; kerangka kerja terkait: Bessel, Legendre (Rodrigues), Hermite, Laguerre, dan Chebyshev</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti mencatat hasil sebagaimana dirumuskan pakem cabang Persamaan Diferensial: Bessel, Legendre (Rodrigues), Hermite, Laguerre, dan Chebyshev. Pembaca dikenalkan pada kosakata pokoknya — mencatat hasil — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di hubungan rekursi Hermite, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur mencatat hasil diringkas oleh pakem cabang berikut: persamaan eksak turunan parsial M terhadap y = N terhadap x. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi mencatat hasil pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus mencatat hasil dari awal sampai akhir: rumusan soal, penerapan pakem Cauchy-Euler coba x^m dan koefisien tak tentu kali x^ pangkat s pada mencatat hasil, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data mencatat hasil yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang mencatat hasil dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam hubungan rekursi Hermite. Ruang subbab sebelumnya ("Menyimpulkan") dan subbab berikutnya ("Memeriksa bobot") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Menyimpulkan" sebagai bekal masuk; tanpa bekal itu, mencatat hasil kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Memeriksa bobot", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Persamaan Diferensial ditopang oleh pakem matriks fundamental exp(At) dan Jordan memberi t e lambda t; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil mencatat hasil sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada mencatat hasil rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam hubungan rekursi Hermite. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem persamaan eksak turunan parsial M terhadap y = N terhadap x, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>E. Memeriksa bobot</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu memeriksa bobot secara tepat dalam rangkaian hubungan rekursi Hermite. Pada akhir subbab, pembaca sanggup membedakan memeriksa bobot dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam hubungan rekursi Hermite.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok memeriksa bobot dalam hubungan rekursi Hermite</li>
    <li>Kerangka: Laplace pergeseran e pangkat as, fungsi tangga, dan delta Dirac; dimensi hitung terkait: Bessel, Legendre (Rodrigues), Hermite, Laguerre, dan Chebyshev</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti memeriksa bobot sebagaimana dirumuskan pakem cabang Persamaan Diferensial: Bessel, Legendre (Rodrigues), Hermite, Laguerre, dan Chebyshev. Istilah penyusunnya — memeriksa bobot — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam hubungan rekursi Hermite. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur memeriksa bobot diringkas oleh pakem cabang berikut: kriteria Hurwitz bagian real negatif dan Lyapunov V dot negatif. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi memeriksa bobot pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus memeriksa bobot dari awal sampai akhir: rumusan soal, penerapan pakem Poincare-Bendixson bidang dua dan bifurkasi Hopf saddle-node pada memeriksa bobot, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data memeriksa bobot yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang memeriksa bobot dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini hubungan rekursi Hermite dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Mencatat hasil") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mencatat hasil" sebagai bekal masuk; tanpa bekal itu, memeriksa bobot kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal hubungan rekursi Hermite untuk dipakai pada bab berikutnya, "Persamaan Chebyshev". Kedudukan subbab ini pada cabang Persamaan Diferensial ditopang oleh pakem Wronskian dan identitas Abel, variasi parameter, reduksi orde; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil memeriksa bobot sebagai bahan mentahnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 9: Persamaan Chebyshev</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Fungsi Ortogonal Lanjutan: Laguerre, Hermite, dan Chebyshev" (Bidang Matematika, cabang Persamaan Diferensial, kelompok 03. Solusi Deret dan Fungsi Spesial). Isi bab bergerak melalui bentuk baku; Contoh kasus; Memeriksa hasil; Menyimpulkan. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan persamaan Chebyshev sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Bentuk baku</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan bentuk baku secara tepat dalam rangkaian persamaan Chebyshev. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok bentuk baku tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bentuk baku dalam persamaan Chebyshev</li>
    <li>Kerangka: matriks fundamental exp(At) dan Jordan memberi t e lambda t; dimensi hitung terkait: Bessel, Legendre (Rodrigues), Hermite, Laguerre, dan Chebyshev</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: bentuk baku dipahami mengikuti pakem cabang Persamaan Diferensial — Bessel, Legendre (Rodrigues), Hermite, Laguerre, dan Chebyshev. Istilah penyusunnya — bentuk baku — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam persamaan Chebyshev. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada bentuk baku bertumpu pada pakem cabang ini: persamaan eksak turunan parsial M terhadap y = N terhadap x. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal bentuk baku dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi persamaan Chebyshev diambil kasus yang memuat bentuk baku, lalu bentuk baku dikerjakan mengikuti pakem kriteria Hurwitz bagian real negatif dan Lyapunov V dot negatif sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data bentuk baku dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga bentuk baku harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini persamaan Chebyshev dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Contoh kasus") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, bentuk baku meletakkan bekal bagi seluruh rangkaian persamaan Chebyshev. Ke depan, hasilnya diteruskan ke "Contoh kasus", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Persamaan Diferensial, subbab ini menempati simpul yang menghubungkan persamaan Chebyshev dengan pakem Wronskian dan identitas Abel, variasi parameter, reduksi orde; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada bentuk baku, kekeliruan khas pembaca adalah tertukar antara bentuk baku dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>B. Contoh kasus</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan contoh kasus secara tepat dalam rangkaian persamaan Chebyshev. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai contoh kasus — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok contoh kasus dalam persamaan Chebyshev</li>
    <li>Kerangka: kriteria Hurwitz bagian real negatif dan Lyapunov V dot negatif; kerangka kerja terkait: Laplace pergeseran e pangkat as, fungsi tangga, dan delta Dirac</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah contoh kasus, dibaca persis dalam pakem cabang Persamaan Diferensial: persamaan eksak turunan parsial M terhadap y = N terhadap x. Istilah penyusunnya — contoh kasus — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam persamaan Chebyshev. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: Bessel, Legendre (Rodrigues), Hermite, Laguerre, dan Chebyshev. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks contoh kasus.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada contoh kasus, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang persamaan Chebyshev yang memuat contoh kasus: diketahui dan ditanyakan ditulis lebih dulu, pakem PDP parabolik-eliptik-hiperbolik, d'Alembert, dan prinsip maksimum diterapkan pada contoh kasus baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada contoh kasus diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada contoh kasus, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam persamaan Chebyshev. Ruang subbab sebelumnya ("Bentuk baku") dan subbab berikutnya ("Memeriksa hasil") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bentuk baku" sebagai bekal masuk; tanpa bekal itu, contoh kasus kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Memeriksa hasil", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Persamaan Diferensial, pokok ini bertumpu pada pakem kriteria Hurwitz bagian real negatif dan Lyapunov V dot negatif dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>C. Memeriksa hasil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu memeriksa hasil secara tepat dalam rangkaian persamaan Chebyshev. Pada akhir subbab, pembaca sanggup membedakan memeriksa hasil dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam persamaan Chebyshev.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok memeriksa hasil dalam persamaan Chebyshev</li>
    <li>Kerangka: Poincare-Bendixson bidang dua dan bifurkasi Hopf saddle-node; dimensi hitung terkait: Laplace pergeseran e pangkat as, fungsi tangga, dan delta Dirac</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: memeriksa hasil dipahami mengikuti pakem cabang Persamaan Diferensial — persamaan eksak turunan parsial M terhadap y = N terhadap x. Istilah penyusunnya — memeriksa hasil — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam persamaan Chebyshev. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada memeriksa hasil bertumpu pada pakem cabang ini: Bessel, Legendre (Rodrigues), Hermite, Laguerre, dan Chebyshev. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal memeriksa hasil dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi persamaan Chebyshev diambil kasus yang memuat memeriksa hasil, lalu memeriksa hasil dikerjakan mengikuti pakem Cauchy-Euler coba x^m dan koefisien tak tentu kali x^ pangkat s sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data memeriksa hasil dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga memeriksa hasil harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini persamaan Chebyshev dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Contoh kasus") dan subbab berikutnya ("Menyimpulkan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Contoh kasus" sebagai bekal masuk; tanpa bekal itu, memeriksa hasil kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Menyimpulkan", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Persamaan Diferensial, subbab ini menempati simpul yang menghubungkan persamaan Chebyshev dengan pakem Frobenius: selisih bulat memunculkan suku logaritma; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>D. Menyimpulkan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menyimpulkan secara tepat dalam rangkaian persamaan Chebyshev. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai menyimpulkan — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok menyimpulkan dalam persamaan Chebyshev</li>
    <li>Kerangka: PDP parabolik-eliptik-hiperbolik, d'Alembert, dan prinsip maksimum; kerangka kerja terkait: Laplace pergeseran e pangkat as, fungsi tangga, dan delta Dirac</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti menyimpulkan sebagaimana dirumuskan pakem cabang Persamaan Diferensial: Bessel, Legendre (Rodrigues), Hermite, Laguerre, dan Chebyshev. Unsur istilah yang menyusunnya (menyimpulkan) diurai lebih dulu, sebab kekeliruan pada persamaan Chebyshev umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur menyimpulkan diringkas oleh pakem cabang berikut: persamaan eksak turunan parsial M terhadap y = N terhadap x. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi menyimpulkan pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus menyimpulkan dari awal sampai akhir: rumusan soal, penerapan pakem Bernoulli substitusi v = y^(1-n) dan Riccati solusi khusus pada menyimpulkan, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data menyimpulkan yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang menyimpulkan dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam persamaan Chebyshev. Ruang subbab sebelumnya ("Memeriksa hasil") dan subbab berikutnya ("Mencatat hasil") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Memeriksa hasil" sebagai bekal masuk; tanpa bekal itu, menyimpulkan kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Mencatat hasil", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Persamaan Diferensial ditopang oleh pakem Poincare-Bendixson bidang dua dan bifurkasi Hopf saddle-node; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil menyimpulkan sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada menyimpulkan rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam persamaan Chebyshev. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem persamaan eksak turunan parsial M terhadap y = N terhadap x, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>E. Mencatat hasil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu mencatat hasil secara tepat dalam rangkaian persamaan Chebyshev. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil mencatat hasil dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mencatat hasil dalam persamaan Chebyshev</li>
    <li>Kerangka: persamaan eksak turunan parsial M terhadap y = N terhadap x; dimensi hitung terkait: matriks fundamental exp(At) dan Jordan memberi t e lambda t</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti mencatat hasil sebagaimana dirumuskan pakem cabang Persamaan Diferensial: Bessel, Legendre (Rodrigues), Hermite, Laguerre, dan Chebyshev. Unsur istilah yang menyusunnya (mencatat hasil) diurai lebih dulu, sebab kekeliruan pada persamaan Chebyshev umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur mencatat hasil diringkas oleh pakem cabang berikut: persamaan eksak turunan parsial M terhadap y = N terhadap x. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi mencatat hasil pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus mencatat hasil dari awal sampai akhir: rumusan soal, penerapan pakem matriks fundamental exp(At) dan Jordan memberi t e lambda t pada mencatat hasil, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data mencatat hasil yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang mencatat hasil dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini persamaan Chebyshev dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Menyimpulkan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Menyimpulkan" sebagai bekal masuk; tanpa bekal itu, mencatat hasil kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal persamaan Chebyshev untuk dipakai pada bab berikutnya, "Polinomial Chebyshev dan sifat minimaks". Kedudukan subbab ini pada cabang Persamaan Diferensial ditopang oleh pakem Bernoulli substitusi v = y^(1-n) dan Riccati solusi khusus; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil mencatat hasil sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada mencatat hasil rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam persamaan Chebyshev. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem persamaan eksak turunan parsial M terhadap y = N terhadap x, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

</details>

<details>
<summary><h2>Bab 10: Polinomial Chebyshev dan sifat minimaks</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Fungsi Ortogonal Lanjutan: Laguerre, Hermite, dan Chebyshev" (Bidang Matematika, cabang Persamaan Diferensial, kelompok 03. Solusi Deret dan Fungsi Spesial). Isi bab bergerak melalui contoh kasus; Memeriksa hasil; Menyimpulkan; Mencatat hasil. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan polinomial Chebyshev dan sifat minimaks sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Contoh kasus</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan contoh kasus secara tepat dalam rangkaian polinomial Chebyshev dan sifat minimaks. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil contoh kasus dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok contoh kasus dalam polinomial Chebyshev dan sifat minimaks</li>
    <li>Kerangka: Bernoulli substitusi v = y^(1-n) dan Riccati solusi khusus; dimensi hitung terkait: matriks fundamental exp(At) dan Jordan memberi t e lambda t</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: contoh kasus dipahami mengikuti pakem cabang Persamaan Diferensial — Bessel, Legendre (Rodrigues), Hermite, Laguerre, dan Chebyshev. Pembaca dikenalkan pada kosakata pokoknya — contoh kasus — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di polinomial Chebyshev dan sifat minimaks, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada contoh kasus bertumpu pada pakem cabang ini: kriteria Hurwitz bagian real negatif dan Lyapunov V dot negatif. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal contoh kasus dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi polinomial Chebyshev dan sifat minimaks diambil kasus yang memuat contoh kasus, lalu contoh kasus dikerjakan mengikuti pakem persamaan eksak turunan parsial M terhadap y = N terhadap x sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data contoh kasus dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga contoh kasus harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam polinomial Chebyshev dan sifat minimaks. Ruang subbab berikutnya ("Memeriksa hasil") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, contoh kasus meletakkan bekal bagi seluruh rangkaian polinomial Chebyshev dan sifat minimaks. Ke depan, hasilnya diteruskan ke "Memeriksa hasil", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Persamaan Diferensial, subbab ini menempati simpul yang menghubungkan polinomial Chebyshev dan sifat minimaks dengan pakem Cauchy-Euler coba x^m dan koefisien tak tentu kali x^ pangkat s; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>B. Memeriksa hasil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu memeriksa hasil secara tepat dalam rangkaian polinomial Chebyshev dan sifat minimaks. Pada akhir subbab, pembaca sanggup membedakan memeriksa hasil dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam polinomial Chebyshev dan sifat minimaks.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok memeriksa hasil dalam polinomial Chebyshev dan sifat minimaks</li>
    <li>Kerangka: Picard-Lindelöf: Lipschitz menjamin keunikan garis fase stabil; kerangka kerja terkait: matriks fundamental exp(At) dan Jordan memberi t e lambda t</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: memeriksa hasil dipahami mengikuti pakem cabang Persamaan Diferensial — Bessel, Legendre (Rodrigues), Hermite, Laguerre, dan Chebyshev. Pembaca dikenalkan pada kosakata pokoknya — memeriksa hasil — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di polinomial Chebyshev dan sifat minimaks, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada memeriksa hasil bertumpu pada pakem cabang ini: Wronskian dan identitas Abel, variasi parameter, reduksi orde. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal memeriksa hasil dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi polinomial Chebyshev dan sifat minimaks diambil kasus yang memuat memeriksa hasil, lalu memeriksa hasil dikerjakan mengikuti pakem PDP parabolik-eliptik-hiperbolik, d'Alembert, dan prinsip maksimum sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data memeriksa hasil dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga memeriksa hasil harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini polinomial Chebyshev dan sifat minimaks dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Contoh kasus") dan subbab berikutnya ("Menyimpulkan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Contoh kasus" sebagai bekal masuk; tanpa bekal itu, memeriksa hasil kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Menyimpulkan", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Persamaan Diferensial, subbab ini menempati simpul yang menghubungkan polinomial Chebyshev dan sifat minimaks dengan pakem matriks fundamental exp(At) dan Jordan memberi t e lambda t; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>C. Menyimpulkan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menyimpulkan secara tepat dalam rangkaian polinomial Chebyshev dan sifat minimaks. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok menyimpulkan tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok menyimpulkan dalam polinomial Chebyshev dan sifat minimaks</li>
    <li>Kerangka: Wronskian dan identitas Abel, variasi parameter, reduksi orde; dimensi hitung terkait: kriteria Hurwitz bagian real negatif dan Lyapunov V dot negatif</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: menyimpulkan dipahami mengikuti pakem cabang Persamaan Diferensial — Bessel, Legendre (Rodrigues), Hermite, Laguerre, dan Chebyshev. Unsur istilah yang menyusunnya (menyimpulkan) diurai lebih dulu, sebab kekeliruan pada polinomial Chebyshev dan sifat minimaks umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada menyimpulkan bertumpu pada pakem cabang ini: Poincare-Bendixson bidang dua dan bifurkasi Hopf saddle-node. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal menyimpulkan dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi polinomial Chebyshev dan sifat minimaks diambil kasus yang memuat menyimpulkan, lalu menyimpulkan dikerjakan mengikuti pakem Cauchy-Euler coba x^m dan koefisien tak tentu kali x^ pangkat s sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data menyimpulkan dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga menyimpulkan harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam polinomial Chebyshev dan sifat minimaks. Ruang subbab sebelumnya ("Memeriksa hasil") dan subbab berikutnya ("Mencatat hasil") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Memeriksa hasil" sebagai bekal masuk; tanpa bekal itu, menyimpulkan kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Mencatat hasil", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Persamaan Diferensial, subbab ini menempati simpul yang menghubungkan polinomial Chebyshev dan sifat minimaks dengan pakem Bernoulli substitusi v = y^(1-n) dan Riccati solusi khusus; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>D. Mencatat hasil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu mencatat hasil secara tepat dalam rangkaian polinomial Chebyshev dan sifat minimaks. Pada akhir subbab, pembaca sanggup membedakan mencatat hasil dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam polinomial Chebyshev dan sifat minimaks.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mencatat hasil dalam polinomial Chebyshev dan sifat minimaks</li>
    <li>Kerangka: Cauchy-Euler coba x^m dan koefisien tak tentu kali x^ pangkat s; kerangka kerja terkait: kriteria Hurwitz bagian real negatif dan Lyapunov V dot negatif</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: mencatat hasil dipahami mengikuti pakem cabang Persamaan Diferensial — Bessel, Legendre (Rodrigues), Hermite, Laguerre, dan Chebyshev. Unsur istilah yang menyusunnya (mencatat hasil) diurai lebih dulu, sebab kekeliruan pada polinomial Chebyshev dan sifat minimaks umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada mencatat hasil bertumpu pada pakem cabang ini: Bernoulli substitusi v = y^(1-n) dan Riccati solusi khusus. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal mencatat hasil dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi polinomial Chebyshev dan sifat minimaks diambil kasus yang memuat mencatat hasil, lalu mencatat hasil dikerjakan mengikuti pakem Cauchy-Euler coba x^m dan koefisien tak tentu kali x^ pangkat s sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data mencatat hasil dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga mencatat hasil harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam polinomial Chebyshev dan sifat minimaks. Ruang subbab sebelumnya ("Menyimpulkan") dan subbab berikutnya ("Latihan menyusun polinom ortogonal") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Menyimpulkan" sebagai bekal masuk; tanpa bekal itu, mencatat hasil kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Latihan menyusun polinom ortogonal", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Persamaan Diferensial, subbab ini menempati simpul yang menghubungkan polinomial Chebyshev dan sifat minimaks dengan pakem Picard-Lindelöf: Lipschitz menjamin keunikan garis fase stabil; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada mencatat hasil, kekeliruan khas pembaca adalah tertukar antara mencatat hasil dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>E. Latihan menyusun polinom ortogonal</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan latihan menyusun polinom ortogonal secara tepat dalam rangkaian polinomial Chebyshev dan sifat minimaks. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai latihan menyusun polinom ortogonal — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok latihan menyusun polinom ortogonal dalam polinomial Chebyshev dan sifat minimaks</li>
    <li>Kerangka: Frobenius: selisih bulat memunculkan suku logaritma; dimensi hitung terkait: kriteria Hurwitz bagian real negatif dan Lyapunov V dot negatif</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti latihan menyusun polinom ortogonal sebagaimana dirumuskan pakem cabang Persamaan Diferensial: Bessel, Legendre (Rodrigues), Hermite, Laguerre, dan Chebyshev. Istilah penyusunnya — latihan menyusun polinom ortogonal — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam polinomial Chebyshev dan sifat minimaks. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur latihan menyusun polinom ortogonal diringkas oleh pakem cabang berikut: Bernoulli substitusi v = y^(1-n) dan Riccati solusi khusus. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi latihan menyusun polinom ortogonal pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus latihan menyusun polinom ortogonal dari awal sampai akhir: rumusan soal, penerapan pakem Wronskian dan identitas Abel, variasi parameter, reduksi orde pada latihan menyusun polinom ortogonal, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data latihan menyusun polinom ortogonal yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang latihan menyusun polinom ortogonal dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam polinomial Chebyshev dan sifat minimaks. Ruang subbab sebelumnya ("Mencatat hasil") dan subbab berikutnya ("Memeriksa bobot") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mencatat hasil" sebagai bekal masuk; tanpa bekal itu, latihan menyusun polinom ortogonal kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Memeriksa bobot", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Persamaan Diferensial ditopang oleh pakem Cauchy-Euler coba x^m dan koefisien tak tentu kali x^ pangkat s; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil latihan menyusun polinom ortogonal sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada latihan menyusun polinom ortogonal rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam polinomial Chebyshev dan sifat minimaks. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem Bernoulli substitusi v = y^(1-n) dan Riccati solusi khusus, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>F. Memeriksa bobot</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu memeriksa bobot secara tepat dalam rangkaian polinomial Chebyshev dan sifat minimaks. Pada akhir subbab, pembaca sanggup membedakan memeriksa bobot dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam polinomial Chebyshev dan sifat minimaks.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok memeriksa bobot dalam polinomial Chebyshev dan sifat minimaks</li>
    <li>Kerangka: Bessel, Legendre (Rodrigues), Hermite, Laguerre, dan Chebyshev; kerangka kerja terkait: Poincare-Bendixson bidang dua dan bifurkasi Hopf saddle-node</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: memeriksa bobot dipahami mengikuti pakem cabang Persamaan Diferensial — Bessel, Legendre (Rodrigues), Hermite, Laguerre, dan Chebyshev. Unsur istilah yang menyusunnya (memeriksa bobot) diurai lebih dulu, sebab kekeliruan pada polinomial Chebyshev dan sifat minimaks umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada memeriksa bobot bertumpu pada pakem cabang ini: Laplace pergeseran e pangkat as, fungsi tangga, dan delta Dirac. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal memeriksa bobot dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi polinomial Chebyshev dan sifat minimaks diambil kasus yang memuat memeriksa bobot, lalu memeriksa bobot dikerjakan mengikuti pakem kriteria Hurwitz bagian real negatif dan Lyapunov V dot negatif sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data memeriksa bobot dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga memeriksa bobot harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam polinomial Chebyshev dan sifat minimaks. Ruang subbab sebelumnya ("Latihan menyusun polinom ortogonal") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Latihan menyusun polinom ortogonal" sebagai bekal masuk; tanpa bekal itu, memeriksa bobot kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal polinomial Chebyshev dan sifat minimaks untuk dipakai pada bab berikutnya, "Ortogonalitas Chebyshev". Dalam susunan cabang Persamaan Diferensial, subbab ini menempati simpul yang menghubungkan polinomial Chebyshev dan sifat minimaks dengan pakem Wronskian dan identitas Abel, variasi parameter, reduksi orde; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 11: Ortogonalitas Chebyshev</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Fungsi Ortogonal Lanjutan: Laguerre, Hermite, dan Chebyshev" (Bidang Matematika, cabang Persamaan Diferensial, kelompok 03. Solusi Deret dan Fungsi Spesial). Isi bab bergerak melalui bobot akar; Contoh kasus; Memeriksa hasil; Menyimpulkan. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan ortogonalitas Chebyshev sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Bobot akar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan bobot akar secara tepat dalam rangkaian ortogonalitas Chebyshev. Pada akhir subbab, pembaca sanggup membedakan bobot akar dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam ortogonalitas Chebyshev.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bobot akar dalam ortogonalitas Chebyshev</li>
    <li>Kerangka: Laplace pergeseran e pangkat as, fungsi tangga, dan delta Dirac; dimensi hitung terkait: Poincare-Bendixson bidang dua dan bifurkasi Hopf saddle-node</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah bobot akar, dibaca persis dalam pakem cabang Persamaan Diferensial: Bessel, Legendre (Rodrigues), Hermite, Laguerre, dan Chebyshev. Pembaca dikenalkan pada kosakata pokoknya — bobot akar — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di ortogonalitas Chebyshev, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: Bernoulli substitusi v = y^(1-n) dan Riccati solusi khusus. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks bobot akar.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada bobot akar, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang ortogonalitas Chebyshev yang memuat bobot akar: diketahui dan ditanyakan ditulis lebih dulu, pakem Picard-Lindelöf: Lipschitz menjamin keunikan garis fase stabil diterapkan pada bobot akar baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada bobot akar diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada bobot akar, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam ortogonalitas Chebyshev. Ruang subbab berikutnya ("Contoh kasus") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, bobot akar meletakkan bekal bagi seluruh rangkaian ortogonalitas Chebyshev. Ke depan, hasilnya diteruskan ke "Contoh kasus", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Persamaan Diferensial, pokok ini bertumpu pada pakem kriteria Hurwitz bagian real negatif dan Lyapunov V dot negatif dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada bobot akar ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (Bernoulli substitusi v = y^(1-n) dan Riccati solusi khusus); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>B. Contoh kasus</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan contoh kasus secara tepat dalam rangkaian ortogonalitas Chebyshev. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok contoh kasus tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok contoh kasus dalam ortogonalitas Chebyshev</li>
    <li>Kerangka: matriks fundamental exp(At) dan Jordan memberi t e lambda t; kerangka kerja terkait: Poincare-Bendixson bidang dua dan bifurkasi Hopf saddle-node</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti contoh kasus sebagaimana dirumuskan pakem cabang Persamaan Diferensial: Bessel, Legendre (Rodrigues), Hermite, Laguerre, dan Chebyshev. Pembaca dikenalkan pada kosakata pokoknya — contoh kasus — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di ortogonalitas Chebyshev, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur contoh kasus diringkas oleh pakem cabang berikut: Poincare-Bendixson bidang dua dan bifurkasi Hopf saddle-node. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi contoh kasus pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus contoh kasus dari awal sampai akhir: rumusan soal, penerapan pakem Laplace pergeseran e pangkat as, fungsi tangga, dan delta Dirac pada contoh kasus, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data contoh kasus yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang contoh kasus dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini ortogonalitas Chebyshev dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Bobot akar") dan subbab berikutnya ("Memeriksa hasil") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bobot akar" sebagai bekal masuk; tanpa bekal itu, contoh kasus kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Memeriksa hasil", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Persamaan Diferensial ditopang oleh pakem persamaan eksak turunan parsial M terhadap y = N terhadap x; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil contoh kasus sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>C. Memeriksa hasil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu memeriksa hasil secara tepat dalam rangkaian ortogonalitas Chebyshev. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai memeriksa hasil — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok memeriksa hasil dalam ortogonalitas Chebyshev</li>
    <li>Kerangka: kriteria Hurwitz bagian real negatif dan Lyapunov V dot negatif; dimensi hitung terkait: PDP parabolik-eliptik-hiperbolik, d'Alembert, dan prinsip maksimum</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah memeriksa hasil, dibaca persis dalam pakem cabang Persamaan Diferensial: Bessel, Legendre (Rodrigues), Hermite, Laguerre, dan Chebyshev. Pembaca dikenalkan pada kosakata pokoknya — memeriksa hasil — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di ortogonalitas Chebyshev, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: persamaan eksak turunan parsial M terhadap y = N terhadap x. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks memeriksa hasil.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada memeriksa hasil, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang ortogonalitas Chebyshev yang memuat memeriksa hasil: diketahui dan ditanyakan ditulis lebih dulu, pakem Laplace pergeseran e pangkat as, fungsi tangga, dan delta Dirac diterapkan pada memeriksa hasil baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada memeriksa hasil diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada memeriksa hasil, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam ortogonalitas Chebyshev. Ruang subbab sebelumnya ("Contoh kasus") dan subbab berikutnya ("Menyimpulkan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Contoh kasus" sebagai bekal masuk; tanpa bekal itu, memeriksa hasil kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Menyimpulkan", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Persamaan Diferensial, pokok ini bertumpu pada pakem kriteria Hurwitz bagian real negatif dan Lyapunov V dot negatif dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada memeriksa hasil ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (persamaan eksak turunan parsial M terhadap y = N terhadap x); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>D. Menyimpulkan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menyimpulkan secara tepat dalam rangkaian ortogonalitas Chebyshev. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai menyimpulkan — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok menyimpulkan dalam ortogonalitas Chebyshev</li>
    <li>Kerangka: Poincare-Bendixson bidang dua dan bifurkasi Hopf saddle-node; kerangka kerja terkait: PDP parabolik-eliptik-hiperbolik, d'Alembert, dan prinsip maksimum</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: menyimpulkan dipahami mengikuti pakem cabang Persamaan Diferensial — Bessel, Legendre (Rodrigues), Hermite, Laguerre, dan Chebyshev. Istilah penyusunnya — menyimpulkan — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam ortogonalitas Chebyshev. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada menyimpulkan bertumpu pada pakem cabang ini: Picard-Lindelöf: Lipschitz menjamin keunikan garis fase stabil. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal menyimpulkan dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi ortogonalitas Chebyshev diambil kasus yang memuat menyimpulkan, lalu menyimpulkan dikerjakan mengikuti pakem Laplace pergeseran e pangkat as, fungsi tangga, dan delta Dirac sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data menyimpulkan dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga menyimpulkan harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam ortogonalitas Chebyshev. Ruang subbab sebelumnya ("Memeriksa hasil") dan subbab berikutnya ("Memeriksa bobot") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Memeriksa hasil" sebagai bekal masuk; tanpa bekal itu, menyimpulkan kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Memeriksa bobot", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Persamaan Diferensial, subbab ini menempati simpul yang menghubungkan ortogonalitas Chebyshev dengan pakem Wronskian dan identitas Abel, variasi parameter, reduksi orde; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>E. Memeriksa bobot</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu memeriksa bobot secara tepat dalam rangkaian ortogonalitas Chebyshev. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil memeriksa bobot dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok memeriksa bobot dalam ortogonalitas Chebyshev</li>
    <li>Kerangka: PDP parabolik-eliptik-hiperbolik, d'Alembert, dan prinsip maksimum; dimensi hitung terkait: PDP parabolik-eliptik-hiperbolik, d'Alembert, dan prinsip maksimum</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah memeriksa bobot, dibaca persis dalam pakem cabang Persamaan Diferensial: Bessel, Legendre (Rodrigues), Hermite, Laguerre, dan Chebyshev. Istilah penyusunnya — memeriksa bobot — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam ortogonalitas Chebyshev. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: persamaan eksak turunan parsial M terhadap y = N terhadap x. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks memeriksa bobot.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada memeriksa bobot, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang ortogonalitas Chebyshev yang memuat memeriksa bobot: diketahui dan ditanyakan ditulis lebih dulu, pakem Poincare-Bendixson bidang dua dan bifurkasi Hopf saddle-node diterapkan pada memeriksa bobot baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada memeriksa bobot diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada memeriksa bobot, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam ortogonalitas Chebyshev. Ruang subbab sebelumnya ("Menyimpulkan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Menyimpulkan" sebagai bekal masuk; tanpa bekal itu, memeriksa bobot kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal ortogonalitas Chebyshev untuk dipakai pada bab berikutnya, "Tabel tiga keluarga polinomial". Pada peta cabang Persamaan Diferensial, pokok ini bertumpu pada pakem PDP parabolik-eliptik-hiperbolik, d'Alembert, dan prinsip maksimum dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada memeriksa bobot ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (persamaan eksak turunan parsial M terhadap y = N terhadap x); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

</details>

<details>
<summary><h2>Bab 12: Tabel tiga keluarga polinomial</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Fungsi Ortogonal Lanjutan: Laguerre, Hermite, dan Chebyshev" (Bidang Matematika, cabang Persamaan Diferensial, kelompok 03. Solusi Deret dan Fungsi Spesial). Isi bab bergerak melalui kolom keluarga; Kolom bobot dan selang; Contoh pengisian; Memeriksa hasil. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan tabel tiga keluarga polinomial sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Kolom keluarga</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan kolom keluarga secara tepat dalam rangkaian tabel tiga keluarga polinomial. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil kolom keluarga dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok kolom keluarga dalam tabel tiga keluarga polinomial</li>
    <li>Kerangka: persamaan eksak turunan parsial M terhadap y = N terhadap x; dimensi hitung terkait: persamaan eksak turunan parsial M terhadap y = N terhadap x</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: kolom keluarga dipahami mengikuti pakem cabang Persamaan Diferensial — persamaan eksak turunan parsial M terhadap y = N terhadap x. Pembaca dikenalkan pada kosakata pokoknya — kolom keluarga — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di tabel tiga keluarga polinomial, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada kolom keluarga bertumpu pada pakem cabang ini: Poincare-Bendixson bidang dua dan bifurkasi Hopf saddle-node. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal kolom keluarga dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi tabel tiga keluarga polinomial diambil kasus yang memuat kolom keluarga, lalu kolom keluarga dikerjakan mengikuti pakem PDP parabolik-eliptik-hiperbolik, d'Alembert, dan prinsip maksimum sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data kolom keluarga dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga kolom keluarga harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini tabel tiga keluarga polinomial dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Kolom bobot dan selang") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, kolom keluarga meletakkan bekal bagi seluruh rangkaian tabel tiga keluarga polinomial. Ke depan, hasilnya diteruskan ke "Kolom bobot dan selang", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Persamaan Diferensial, subbab ini menempati simpul yang menghubungkan tabel tiga keluarga polinomial dengan pakem kriteria Hurwitz bagian real negatif dan Lyapunov V dot negatif; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>B. Kolom bobot dan selang</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan kolom bobot dan selang secara tepat dalam rangkaian tabel tiga keluarga polinomial. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok kolom bobot tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok kolom bobot dalam tabel tiga keluarga polinomial</li>
    <li>Pokok selang pada subbab ini</li>
    <li>Kerangka: Bernoulli substitusi v = y^(1-n) dan Riccati solusi khusus; kerangka kerja terkait: persamaan eksak turunan parsial M terhadap y = N terhadap x</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti kolom bobot dan selang sebagaimana dirumuskan pakem cabang Persamaan Diferensial: Laplace pergeseran e pangkat as, fungsi tangga, dan delta Dirac. Istilah penyusunnya — kolom bobot; selang — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam tabel tiga keluarga polinomial. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur kolom bobot dan selang diringkas oleh pakem cabang berikut: matriks fundamental exp(At) dan Jordan memberi t e lambda t. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi kolom bobot dan selang pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus kolom bobot dari awal sampai akhir: rumusan soal, penerapan pakem Frobenius: selisih bulat memunculkan suku logaritma pada kolom bobot dan selang, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data kolom bobot yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang kolom bobot dan selang dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini tabel tiga keluarga polinomial dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Kolom keluarga") dan subbab berikutnya ("Contoh pengisian") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Kolom keluarga" sebagai bekal masuk; tanpa bekal itu, kolom bobot dan selang kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Contoh pengisian", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Persamaan Diferensial ditopang oleh pakem Bernoulli substitusi v = y^(1-n) dan Riccati solusi khusus; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil kolom bobot dan selang sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>C. Contoh pengisian</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan contoh pengisian secara tepat dalam rangkaian tabel tiga keluarga polinomial. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok contoh pengisian tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok contoh pengisian dalam tabel tiga keluarga polinomial</li>
    <li>Kerangka: Picard-Lindelöf: Lipschitz menjamin keunikan garis fase stabil; dimensi hitung terkait: persamaan eksak turunan parsial M terhadap y = N terhadap x</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: contoh pengisian dipahami mengikuti pakem cabang Persamaan Diferensial — Cauchy-Euler coba x^m dan koefisien tak tentu kali x^ pangkat s. Istilah penyusunnya — contoh pengisian — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam tabel tiga keluarga polinomial. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada contoh pengisian bertumpu pada pakem cabang ini: matriks fundamental exp(At) dan Jordan memberi t e lambda t. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal contoh pengisian dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi tabel tiga keluarga polinomial diambil kasus yang memuat contoh pengisian, lalu contoh pengisian dikerjakan mengikuti pakem Picard-Lindelöf: Lipschitz menjamin keunikan garis fase stabil sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data contoh pengisian dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga contoh pengisian harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam tabel tiga keluarga polinomial. Ruang subbab sebelumnya ("Kolom bobot dan selang") dan subbab berikutnya ("Memeriksa hasil") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Kolom bobot dan selang" sebagai bekal masuk; tanpa bekal itu, contoh pengisian kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Memeriksa hasil", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Persamaan Diferensial, subbab ini menempati simpul yang menghubungkan tabel tiga keluarga polinomial dengan pakem Laplace pergeseran e pangkat as, fungsi tangga, dan delta Dirac; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>D. Memeriksa hasil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu memeriksa hasil secara tepat dalam rangkaian tabel tiga keluarga polinomial. Pada akhir subbab, pembaca sanggup membedakan memeriksa hasil dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam tabel tiga keluarga polinomial.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok memeriksa hasil dalam tabel tiga keluarga polinomial</li>
    <li>Kerangka: Wronskian dan identitas Abel, variasi parameter, reduksi orde; kerangka kerja terkait: Bernoulli substitusi v = y^(1-n) dan Riccati solusi khusus</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: memeriksa hasil dipahami mengikuti pakem cabang Persamaan Diferensial — kriteria Hurwitz bagian real negatif dan Lyapunov V dot negatif. Istilah penyusunnya — memeriksa hasil — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam tabel tiga keluarga polinomial. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada memeriksa hasil bertumpu pada pakem cabang ini: PDP parabolik-eliptik-hiperbolik, d'Alembert, dan prinsip maksimum. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal memeriksa hasil dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi tabel tiga keluarga polinomial diambil kasus yang memuat memeriksa hasil, lalu memeriksa hasil dikerjakan mengikuti pakem Frobenius: selisih bulat memunculkan suku logaritma sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data memeriksa hasil dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga memeriksa hasil harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini tabel tiga keluarga polinomial dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Contoh pengisian") dan subbab berikutnya ("Mencatat hasil") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Contoh pengisian" sebagai bekal masuk; tanpa bekal itu, memeriksa hasil kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Mencatat hasil", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Persamaan Diferensial, subbab ini menempati simpul yang menghubungkan tabel tiga keluarga polinomial dengan pakem matriks fundamental exp(At) dan Jordan memberi t e lambda t; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>E. Mencatat hasil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu mencatat hasil secara tepat dalam rangkaian tabel tiga keluarga polinomial. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil mencatat hasil dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mencatat hasil dalam tabel tiga keluarga polinomial</li>
    <li>Kerangka: Cauchy-Euler coba x^m dan koefisien tak tentu kali x^ pangkat s; dimensi hitung terkait: Bernoulli substitusi v = y^(1-n) dan Riccati solusi khusus</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah mencatat hasil, dibaca persis dalam pakem cabang Persamaan Diferensial: Cauchy-Euler coba x^m dan koefisien tak tentu kali x^ pangkat s. Pembaca dikenalkan pada kosakata pokoknya — mencatat hasil — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di tabel tiga keluarga polinomial, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: Laplace pergeseran e pangkat as, fungsi tangga, dan delta Dirac. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks mencatat hasil.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada mencatat hasil, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang tabel tiga keluarga polinomial yang memuat mencatat hasil: diketahui dan ditanyakan ditulis lebih dulu, pakem kriteria Hurwitz bagian real negatif dan Lyapunov V dot negatif diterapkan pada mencatat hasil baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada mencatat hasil diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada mencatat hasil, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam tabel tiga keluarga polinomial. Ruang subbab sebelumnya ("Memeriksa hasil") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Memeriksa hasil" sebagai bekal masuk; tanpa bekal itu, mencatat hasil kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal tabel tiga keluarga polinomial untuk dipakai pada bab berikutnya, "Kesalahan umum polinomial ortogonal". Pada peta cabang Persamaan Diferensial, pokok ini bertumpu pada pakem Picard-Lindelöf: Lipschitz menjamin keunikan garis fase stabil dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 13: Kesalahan umum polinomial ortogonal</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Fungsi Ortogonal Lanjutan: Laguerre, Hermite, dan Chebyshev" (Bidang Matematika, cabang Persamaan Diferensial, kelompok 03. Solusi Deret dan Fungsi Spesial). Isi bab bergerak melalui salah bobot; Tertukar selang; Lupa menormalkan; Cara memperbaiki. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan kesalahan umum polinomial ortogonal sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Salah bobot</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan salah bobot secara tepat dalam rangkaian kesalahan umum polinomial ortogonal. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil salah bobot dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah bobot dalam kesalahan umum polinomial ortogonal</li>
    <li>Kerangka: Frobenius: selisih bulat memunculkan suku logaritma; dimensi hitung terkait: Bernoulli substitusi v = y^(1-n) dan Riccati solusi khusus</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti salah bobot sebagaimana dirumuskan pakem cabang Persamaan Diferensial: PDP parabolik-eliptik-hiperbolik, d'Alembert, dan prinsip maksimum. Istilah penyusunnya — salah bobot — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam kesalahan umum polinomial ortogonal. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur salah bobot diringkas oleh pakem cabang berikut: Cauchy-Euler coba x^m dan koefisien tak tentu kali x^ pangkat s. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi salah bobot pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus salah bobot dari awal sampai akhir: rumusan soal, penerapan pakem persamaan eksak turunan parsial M terhadap y = N terhadap x pada salah bobot, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data salah bobot yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang salah bobot dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam kesalahan umum polinomial ortogonal. Ruang subbab berikutnya ("Tertukar selang") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, salah bobot meletakkan bekal bagi seluruh rangkaian kesalahan umum polinomial ortogonal. Ke depan, hasilnya diteruskan ke "Tertukar selang", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Persamaan Diferensial ditopang oleh pakem matriks fundamental exp(At) dan Jordan memberi t e lambda t; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil salah bobot sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada salah bobot rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam kesalahan umum polinomial ortogonal. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem Cauchy-Euler coba x^m dan koefisien tak tentu kali x^ pangkat s, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>B. Tertukar selang</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan tertukar selang secara tepat dalam rangkaian kesalahan umum polinomial ortogonal. Pada akhir subbab, pembaca sanggup membedakan tertukar selang dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam kesalahan umum polinomial ortogonal.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok tertukar selang dalam kesalahan umum polinomial ortogonal</li>
    <li>Kerangka: Bessel, Legendre (Rodrigues), Hermite, Laguerre, dan Chebyshev; kerangka kerja terkait: Picard-Lindelöf: Lipschitz menjamin keunikan garis fase stabil</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: tertukar selang dipahami mengikuti pakem cabang Persamaan Diferensial — Wronskian dan identitas Abel, variasi parameter, reduksi orde. Pembaca dikenalkan pada kosakata pokoknya — tertukar selang — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di kesalahan umum polinomial ortogonal, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada tertukar selang bertumpu pada pakem cabang ini: persamaan eksak turunan parsial M terhadap y = N terhadap x. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal tertukar selang dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi kesalahan umum polinomial ortogonal diambil kasus yang memuat tertukar selang, lalu tertukar selang dikerjakan mengikuti pakem Poincare-Bendixson bidang dua dan bifurkasi Hopf saddle-node sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data tertukar selang dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga tertukar selang harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini kesalahan umum polinomial ortogonal dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Salah bobot") dan subbab berikutnya ("Lupa menormalkan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah bobot" sebagai bekal masuk; tanpa bekal itu, tertukar selang kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Lupa menormalkan", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Persamaan Diferensial, subbab ini menempati simpul yang menghubungkan kesalahan umum polinomial ortogonal dengan pakem Laplace pergeseran e pangkat as, fungsi tangga, dan delta Dirac; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada tertukar selang, kekeliruan khas pembaca adalah tertukar antara tertukar selang dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>C. Lupa menormalkan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan lupa menormalkan secara tepat dalam rangkaian kesalahan umum polinomial ortogonal. Pada akhir subbab, pembaca sanggup membedakan lupa menormalkan dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam kesalahan umum polinomial ortogonal.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok lupa menormalkan dalam kesalahan umum polinomial ortogonal</li>
    <li>Kerangka: Laplace pergeseran e pangkat as, fungsi tangga, dan delta Dirac; dimensi hitung terkait: Picard-Lindelöf: Lipschitz menjamin keunikan garis fase stabil</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: lupa menormalkan dipahami mengikuti pakem cabang Persamaan Diferensial — matriks fundamental exp(At) dan Jordan memberi t e lambda t. Istilah penyusunnya — lupa menormalkan — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam kesalahan umum polinomial ortogonal. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada lupa menormalkan bertumpu pada pakem cabang ini: Laplace pergeseran e pangkat as, fungsi tangga, dan delta Dirac. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal lupa menormalkan dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi kesalahan umum polinomial ortogonal diambil kasus yang memuat lupa menormalkan, lalu lupa menormalkan dikerjakan mengikuti pakem Cauchy-Euler coba x^m dan koefisien tak tentu kali x^ pangkat s sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data lupa menormalkan dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga lupa menormalkan harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam kesalahan umum polinomial ortogonal. Ruang subbab sebelumnya ("Tertukar selang") dan subbab berikutnya ("Cara memperbaiki") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Tertukar selang" sebagai bekal masuk; tanpa bekal itu, lupa menormalkan kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Cara memperbaiki", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Persamaan Diferensial, subbab ini menempati simpul yang menghubungkan kesalahan umum polinomial ortogonal dengan pakem PDP parabolik-eliptik-hiperbolik, d'Alembert, dan prinsip maksimum; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>D. Cara memperbaiki</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan cara memperbaiki secara tepat dalam rangkaian kesalahan umum polinomial ortogonal. Pada akhir subbab, pembaca sanggup membedakan cara memperbaiki dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam kesalahan umum polinomial ortogonal.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok cara memperbaiki dalam kesalahan umum polinomial ortogonal</li>
    <li>Kerangka: matriks fundamental exp(At) dan Jordan memberi t e lambda t; kerangka kerja terkait: Picard-Lindelöf: Lipschitz menjamin keunikan garis fase stabil</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah cara memperbaiki, dibaca persis dalam pakem cabang Persamaan Diferensial: matriks fundamental exp(At) dan Jordan memberi t e lambda t. Pembaca dikenalkan pada kosakata pokoknya — cara memperbaiki — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di kesalahan umum polinomial ortogonal, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: Picard-Lindelöf: Lipschitz menjamin keunikan garis fase stabil. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks cara memperbaiki.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada cara memperbaiki, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang kesalahan umum polinomial ortogonal yang memuat cara memperbaiki: diketahui dan ditanyakan ditulis lebih dulu, pakem Cauchy-Euler coba x^m dan koefisien tak tentu kali x^ pangkat s diterapkan pada cara memperbaiki baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada cara memperbaiki diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada cara memperbaiki, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam kesalahan umum polinomial ortogonal. Ruang subbab sebelumnya ("Lupa menormalkan") dan subbab berikutnya ("Latihan menyusun polinom ortogonal") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Lupa menormalkan" sebagai bekal masuk; tanpa bekal itu, cara memperbaiki kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Latihan menyusun polinom ortogonal", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Persamaan Diferensial, pokok ini bertumpu pada pakem kriteria Hurwitz bagian real negatif dan Lyapunov V dot negatif dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>E. Latihan menyusun polinom ortogonal</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan latihan menyusun polinom ortogonal secara tepat dalam rangkaian kesalahan umum polinomial ortogonal. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok latihan menyusun polinom ortogonal tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok latihan menyusun polinom ortogonal dalam kesalahan umum polinomial ortogonal</li>
    <li>Kerangka: kriteria Hurwitz bagian real negatif dan Lyapunov V dot negatif; dimensi hitung terkait: Wronskian dan identitas Abel, variasi parameter, reduksi orde</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah latihan menyusun polinom ortogonal, dibaca persis dalam pakem cabang Persamaan Diferensial: Bernoulli substitusi v = y^(1-n) dan Riccati solusi khusus. Istilah penyusunnya — latihan menyusun polinom ortogonal — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam kesalahan umum polinomial ortogonal. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: matriks fundamental exp(At) dan Jordan memberi t e lambda t. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks latihan menyusun polinom ortogonal.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada latihan menyusun polinom ortogonal, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang kesalahan umum polinomial ortogonal yang memuat latihan menyusun polinom ortogonal: diketahui dan ditanyakan ditulis lebih dulu, pakem Cauchy-Euler coba x^m dan koefisien tak tentu kali x^ pangkat s diterapkan pada latihan menyusun polinom ortogonal baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada latihan menyusun polinom ortogonal diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada latihan menyusun polinom ortogonal, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam kesalahan umum polinomial ortogonal. Ruang subbab sebelumnya ("Cara memperbaiki") dan subbab berikutnya ("Memeriksa bobot") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Cara memperbaiki" sebagai bekal masuk; tanpa bekal itu, latihan menyusun polinom ortogonal kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Memeriksa bobot", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Persamaan Diferensial, pokok ini bertumpu pada pakem Picard-Lindelöf: Lipschitz menjamin keunikan garis fase stabil dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada latihan menyusun polinom ortogonal ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (matriks fundamental exp(At) dan Jordan memberi t e lambda t); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>F. Memeriksa bobot</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu memeriksa bobot secara tepat dalam rangkaian kesalahan umum polinomial ortogonal. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil memeriksa bobot dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok memeriksa bobot dalam kesalahan umum polinomial ortogonal</li>
    <li>Kerangka: Poincare-Bendixson bidang dua dan bifurkasi Hopf saddle-node; kerangka kerja terkait: Wronskian dan identitas Abel, variasi parameter, reduksi orde</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: memeriksa bobot dipahami mengikuti pakem cabang Persamaan Diferensial — Poincare-Bendixson bidang dua dan bifurkasi Hopf saddle-node. Istilah penyusunnya — memeriksa bobot — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam kesalahan umum polinomial ortogonal. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada memeriksa bobot bertumpu pada pakem cabang ini: kriteria Hurwitz bagian real negatif dan Lyapunov V dot negatif. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal memeriksa bobot dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi kesalahan umum polinomial ortogonal diambil kasus yang memuat memeriksa bobot, lalu memeriksa bobot dikerjakan mengikuti pakem Wronskian dan identitas Abel, variasi parameter, reduksi orde sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data memeriksa bobot dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga memeriksa bobot harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam kesalahan umum polinomial ortogonal. Ruang subbab sebelumnya ("Latihan menyusun polinom ortogonal") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Latihan menyusun polinom ortogonal" sebagai bekal masuk; tanpa bekal itu, memeriksa bobot kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal kesalahan umum polinomial ortogonal untuk dipakai pada bab berikutnya, "Latihan Laguerre". Dalam susunan cabang Persamaan Diferensial, subbab ini menempati simpul yang menghubungkan kesalahan umum polinomial ortogonal dengan pakem Frobenius: selisih bulat memunculkan suku logaritma; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 14: Latihan Laguerre</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Fungsi Ortogonal Lanjutan: Laguerre, Hermite, dan Chebyshev" (Bidang Matematika, cabang Persamaan Diferensial, kelompok 03. Solusi Deret dan Fungsi Spesial). Isi bab bergerak melalui soal tingkat dua; Soal perluasan; Soal campuran; Pembahasan. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan latihan Laguerre sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Soal tingkat dua</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan soal tingkat dua secara tepat dalam rangkaian latihan Laguerre. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil soal tingkat dua dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok soal tingkat dua dalam latihan Laguerre</li>
    <li>Kerangka: PDP parabolik-eliptik-hiperbolik, d'Alembert, dan prinsip maksimum; dimensi hitung terkait: Wronskian dan identitas Abel, variasi parameter, reduksi orde</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah soal tingkat dua, dibaca persis dalam pakem cabang Persamaan Diferensial: Bessel, Legendre (Rodrigues), Hermite, Laguerre, dan Chebyshev. Pembaca dikenalkan pada kosakata pokoknya — soal tingkat dua — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di latihan Laguerre, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: kriteria Hurwitz bagian real negatif dan Lyapunov V dot negatif. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks soal tingkat dua.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada soal tingkat dua, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang latihan Laguerre yang memuat soal tingkat dua: diketahui dan ditanyakan ditulis lebih dulu, pakem matriks fundamental exp(At) dan Jordan memberi t e lambda t diterapkan pada soal tingkat dua baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada soal tingkat dua diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada soal tingkat dua, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini latihan Laguerre dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Soal perluasan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, soal tingkat dua meletakkan bekal bagi seluruh rangkaian latihan Laguerre. Ke depan, hasilnya diteruskan ke "Soal perluasan", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Persamaan Diferensial, pokok ini bertumpu pada pakem Cauchy-Euler coba x^m dan koefisien tak tentu kali x^ pangkat s dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>B. Soal perluasan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan soal perluasan secara tepat dalam rangkaian latihan Laguerre. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil soal perluasan dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok soal perluasan dalam latihan Laguerre</li>
    <li>Kerangka: persamaan eksak turunan parsial M terhadap y = N terhadap x; kerangka kerja terkait: Cauchy-Euler coba x^m dan koefisien tak tentu kali x^ pangkat s</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: soal perluasan dipahami mengikuti pakem cabang Persamaan Diferensial — Bessel, Legendre (Rodrigues), Hermite, Laguerre, dan Chebyshev. Istilah penyusunnya — soal perluasan — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam latihan Laguerre. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada soal perluasan bertumpu pada pakem cabang ini: kriteria Hurwitz bagian real negatif dan Lyapunov V dot negatif. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal soal perluasan dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi latihan Laguerre diambil kasus yang memuat soal perluasan, lalu soal perluasan dikerjakan mengikuti pakem Laplace pergeseran e pangkat as, fungsi tangga, dan delta Dirac sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data soal perluasan dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga soal perluasan harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam latihan Laguerre. Ruang subbab sebelumnya ("Soal tingkat dua") dan subbab berikutnya ("Soal campuran") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Soal tingkat dua" sebagai bekal masuk; tanpa bekal itu, soal perluasan kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Soal campuran", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Persamaan Diferensial, subbab ini menempati simpul yang menghubungkan latihan Laguerre dengan pakem Frobenius: selisih bulat memunculkan suku logaritma; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>C. Soal campuran</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan soal campuran secara tepat dalam rangkaian latihan Laguerre. Pada akhir subbab, pembaca sanggup membedakan soal campuran dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam latihan Laguerre.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok soal campuran dalam latihan Laguerre</li>
    <li>Kerangka: Bernoulli substitusi v = y^(1-n) dan Riccati solusi khusus; dimensi hitung terkait: Cauchy-Euler coba x^m dan koefisien tak tentu kali x^ pangkat s</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah soal campuran, dibaca persis dalam pakem cabang Persamaan Diferensial: Bessel, Legendre (Rodrigues), Hermite, Laguerre, dan Chebyshev. Istilah penyusunnya — soal campuran — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam latihan Laguerre. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: kriteria Hurwitz bagian real negatif dan Lyapunov V dot negatif. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks soal campuran.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada soal campuran, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang latihan Laguerre yang memuat soal campuran: diketahui dan ditanyakan ditulis lebih dulu, pakem PDP parabolik-eliptik-hiperbolik, d'Alembert, dan prinsip maksimum diterapkan pada soal campuran baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada soal campuran diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada soal campuran, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini latihan Laguerre dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Soal perluasan") dan subbab berikutnya ("Pembahasan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Soal perluasan" sebagai bekal masuk; tanpa bekal itu, soal campuran kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pembahasan", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Persamaan Diferensial, pokok ini bertumpu pada pakem Picard-Lindelöf: Lipschitz menjamin keunikan garis fase stabil dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>D. Pembahasan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan pembahasan secara tepat dalam rangkaian latihan Laguerre. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai pembahasan — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pembahasan dalam latihan Laguerre</li>
    <li>Kerangka: Picard-Lindelöf: Lipschitz menjamin keunikan garis fase stabil; kerangka kerja terkait: Cauchy-Euler coba x^m dan koefisien tak tentu kali x^ pangkat s</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: pembahasan dipahami mengikuti pakem cabang Persamaan Diferensial — Bessel, Legendre (Rodrigues), Hermite, Laguerre, dan Chebyshev. Pembaca dikenalkan pada kosakata pokoknya — pembahasan — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di latihan Laguerre, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada pembahasan bertumpu pada pakem cabang ini: Frobenius: selisih bulat memunculkan suku logaritma. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal pembahasan dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi latihan Laguerre diambil kasus yang memuat pembahasan, lalu pembahasan dikerjakan mengikuti pakem Picard-Lindelöf: Lipschitz menjamin keunikan garis fase stabil sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data pembahasan dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga pembahasan harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini latihan Laguerre dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Soal campuran") dan subbab berikutnya ("Memeriksa bobot") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Soal campuran" sebagai bekal masuk; tanpa bekal itu, pembahasan kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Memeriksa bobot", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Persamaan Diferensial, subbab ini menempati simpul yang menghubungkan latihan Laguerre dengan pakem Bernoulli substitusi v = y^(1-n) dan Riccati solusi khusus; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>E. Memeriksa bobot</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu memeriksa bobot secara tepat dalam rangkaian latihan Laguerre. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai memeriksa bobot — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok memeriksa bobot dalam latihan Laguerre</li>
    <li>Kerangka: Wronskian dan identitas Abel, variasi parameter, reduksi orde; dimensi hitung terkait: Frobenius: selisih bulat memunculkan suku logaritma</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah memeriksa bobot, dibaca persis dalam pakem cabang Persamaan Diferensial: Bessel, Legendre (Rodrigues), Hermite, Laguerre, dan Chebyshev. Unsur istilah yang menyusunnya (memeriksa bobot) diurai lebih dulu, sebab kekeliruan pada latihan Laguerre umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: kriteria Hurwitz bagian real negatif dan Lyapunov V dot negatif. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks memeriksa bobot.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada memeriksa bobot, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang latihan Laguerre yang memuat memeriksa bobot: diketahui dan ditanyakan ditulis lebih dulu, pakem Picard-Lindelöf: Lipschitz menjamin keunikan garis fase stabil diterapkan pada memeriksa bobot baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada memeriksa bobot diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada memeriksa bobot, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam latihan Laguerre. Ruang subbab sebelumnya ("Pembahasan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pembahasan" sebagai bekal masuk; tanpa bekal itu, memeriksa bobot kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal latihan Laguerre untuk dipakai pada bab berikutnya, "Latihan Hermite". Pada peta cabang Persamaan Diferensial, pokok ini bertumpu pada pakem Frobenius: selisih bulat memunculkan suku logaritma dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 15: Latihan Hermite</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Fungsi Ortogonal Lanjutan: Laguerre, Hermite, dan Chebyshev" (Bidang Matematika, cabang Persamaan Diferensial, kelompok 03. Solusi Deret dan Fungsi Spesial). Isi bab bergerak melalui soal tingkat dua; Soal perluasan; Soal campuran; Pembahasan. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan latihan Hermite sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Soal tingkat dua</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan soal tingkat dua secara tepat dalam rangkaian latihan Hermite. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil soal tingkat dua dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok soal tingkat dua dalam latihan Hermite</li>
    <li>Kerangka: Cauchy-Euler coba x^m dan koefisien tak tentu kali x^ pangkat s; dimensi hitung terkait: Frobenius: selisih bulat memunculkan suku logaritma</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: soal tingkat dua dipahami mengikuti pakem cabang Persamaan Diferensial — Bessel, Legendre (Rodrigues), Hermite, Laguerre, dan Chebyshev. Istilah penyusunnya — soal tingkat dua — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam latihan Hermite. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada soal tingkat dua bertumpu pada pakem cabang ini: matriks fundamental exp(At) dan Jordan memberi t e lambda t. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal soal tingkat dua dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi latihan Hermite diambil kasus yang memuat soal tingkat dua, lalu soal tingkat dua dikerjakan mengikuti pakem Poincare-Bendixson bidang dua dan bifurkasi Hopf saddle-node sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data soal tingkat dua dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga soal tingkat dua harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini latihan Hermite dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Soal perluasan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, soal tingkat dua meletakkan bekal bagi seluruh rangkaian latihan Hermite. Ke depan, hasilnya diteruskan ke "Soal perluasan", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Persamaan Diferensial, subbab ini menempati simpul yang menghubungkan latihan Hermite dengan pakem Picard-Lindelöf: Lipschitz menjamin keunikan garis fase stabil; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>B. Soal perluasan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan soal perluasan secara tepat dalam rangkaian latihan Hermite. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil soal perluasan dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok soal perluasan dalam latihan Hermite</li>
    <li>Kerangka: Frobenius: selisih bulat memunculkan suku logaritma; kerangka kerja terkait: Frobenius: selisih bulat memunculkan suku logaritma</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah soal perluasan, dibaca persis dalam pakem cabang Persamaan Diferensial: Bessel, Legendre (Rodrigues), Hermite, Laguerre, dan Chebyshev. Pembaca dikenalkan pada kosakata pokoknya — soal perluasan — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di latihan Hermite, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: kriteria Hurwitz bagian real negatif dan Lyapunov V dot negatif. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks soal perluasan.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada soal perluasan, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang latihan Hermite yang memuat soal perluasan: diketahui dan ditanyakan ditulis lebih dulu, pakem Wronskian dan identitas Abel, variasi parameter, reduksi orde diterapkan pada soal perluasan baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada soal perluasan diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada soal perluasan, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam latihan Hermite. Ruang subbab sebelumnya ("Soal tingkat dua") dan subbab berikutnya ("Soal campuran") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Soal tingkat dua" sebagai bekal masuk; tanpa bekal itu, soal perluasan kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Soal campuran", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Persamaan Diferensial, pokok ini bertumpu pada pakem matriks fundamental exp(At) dan Jordan memberi t e lambda t dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>C. Soal campuran</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan soal campuran secara tepat dalam rangkaian latihan Hermite. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok soal campuran tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok soal campuran dalam latihan Hermite</li>
    <li>Kerangka: Bessel, Legendre (Rodrigues), Hermite, Laguerre, dan Chebyshev; dimensi hitung terkait: Bessel, Legendre (Rodrigues), Hermite, Laguerre, dan Chebyshev</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah soal campuran, dibaca persis dalam pakem cabang Persamaan Diferensial: Bessel, Legendre (Rodrigues), Hermite, Laguerre, dan Chebyshev. Istilah penyusunnya — soal campuran — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam latihan Hermite. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: persamaan eksak turunan parsial M terhadap y = N terhadap x. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks soal campuran.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada soal campuran, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang latihan Hermite yang memuat soal campuran: diketahui dan ditanyakan ditulis lebih dulu, pakem Laplace pergeseran e pangkat as, fungsi tangga, dan delta Dirac diterapkan pada soal campuran baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada soal campuran diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada soal campuran, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam latihan Hermite. Ruang subbab sebelumnya ("Soal perluasan") dan subbab berikutnya ("Pembahasan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Soal perluasan" sebagai bekal masuk; tanpa bekal itu, soal campuran kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pembahasan", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Persamaan Diferensial, pokok ini bertumpu pada pakem Poincare-Bendixson bidang dua dan bifurkasi Hopf saddle-node dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada soal campuran ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (persamaan eksak turunan parsial M terhadap y = N terhadap x); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>D. Pembahasan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan pembahasan secara tepat dalam rangkaian latihan Hermite. Pada akhir subbab, pembaca sanggup membedakan pembahasan dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam latihan Hermite.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pembahasan dalam latihan Hermite</li>
    <li>Kerangka: Laplace pergeseran e pangkat as, fungsi tangga, dan delta Dirac; kerangka kerja terkait: Bessel, Legendre (Rodrigues), Hermite, Laguerre, dan Chebyshev</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti pembahasan sebagaimana dirumuskan pakem cabang Persamaan Diferensial: Bessel, Legendre (Rodrigues), Hermite, Laguerre, dan Chebyshev. Unsur istilah yang menyusunnya (pembahasan) diurai lebih dulu, sebab kekeliruan pada latihan Hermite umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur pembahasan diringkas oleh pakem cabang berikut: persamaan eksak turunan parsial M terhadap y = N terhadap x. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi pembahasan pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus pembahasan dari awal sampai akhir: rumusan soal, penerapan pakem Frobenius: selisih bulat memunculkan suku logaritma pada pembahasan, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data pembahasan yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang pembahasan dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam latihan Hermite. Ruang subbab sebelumnya ("Soal campuran") dan subbab berikutnya ("Mencatat hasil") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Soal campuran" sebagai bekal masuk; tanpa bekal itu, pembahasan kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Mencatat hasil", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Persamaan Diferensial ditopang oleh pakem Cauchy-Euler coba x^m dan koefisien tak tentu kali x^ pangkat s; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil pembahasan sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada pembahasan rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam latihan Hermite. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem persamaan eksak turunan parsial M terhadap y = N terhadap x, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>E. Mencatat hasil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu mencatat hasil secara tepat dalam rangkaian latihan Hermite. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok mencatat hasil tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mencatat hasil dalam latihan Hermite</li>
    <li>Kerangka: matriks fundamental exp(At) dan Jordan memberi t e lambda t; dimensi hitung terkait: Bessel, Legendre (Rodrigues), Hermite, Laguerre, dan Chebyshev</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: mencatat hasil dipahami mengikuti pakem cabang Persamaan Diferensial — Bessel, Legendre (Rodrigues), Hermite, Laguerre, dan Chebyshev. Pembaca dikenalkan pada kosakata pokoknya — mencatat hasil — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di latihan Hermite, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada mencatat hasil bertumpu pada pakem cabang ini: Bernoulli substitusi v = y^(1-n) dan Riccati solusi khusus. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal mencatat hasil dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi latihan Hermite diambil kasus yang memuat mencatat hasil, lalu mencatat hasil dikerjakan mengikuti pakem Cauchy-Euler coba x^m dan koefisien tak tentu kali x^ pangkat s sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data mencatat hasil dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga mencatat hasil harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam latihan Hermite. Ruang subbab sebelumnya ("Pembahasan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pembahasan" sebagai bekal masuk; tanpa bekal itu, mencatat hasil kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal latihan Hermite untuk dipakai pada bab berikutnya, "Soal cerita hampiran dengan Chebyshev". Dalam susunan cabang Persamaan Diferensial, subbab ini menempati simpul yang menghubungkan latihan Hermite dengan pakem Frobenius: selisih bulat memunculkan suku logaritma; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada mencatat hasil, kekeliruan khas pembaca adalah tertukar antara mencatat hasil dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 16: Soal cerita hampiran dengan Chebyshev</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Fungsi Ortogonal Lanjutan: Laguerre, Hermite, dan Chebyshev" (Bidang Matematika, cabang Persamaan Diferensial, kelompok 03. Solusi Deret dan Fungsi Spesial). Isi bab bergerak melalui membaca fungsi; Menyusun hampiran; Menghitung; Memeriksa. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan soal cerita hampiran dengan Chebyshev sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Membaca fungsi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu membaca fungsi secara tepat dalam rangkaian soal cerita hampiran dengan Chebyshev. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai membaca fungsi — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok membaca fungsi dalam soal cerita hampiran dengan Chebyshev</li>
    <li>Kerangka: kriteria Hurwitz bagian real negatif dan Lyapunov V dot negatif; dimensi hitung terkait: Laplace pergeseran e pangkat as, fungsi tangga, dan delta Dirac</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti membaca fungsi sebagaimana dirumuskan pakem cabang Persamaan Diferensial: Bessel, Legendre (Rodrigues), Hermite, Laguerre, dan Chebyshev. Istilah penyusunnya — membaca fungsi — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam soal cerita hampiran dengan Chebyshev. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur membaca fungsi diringkas oleh pakem cabang berikut: Laplace pergeseran e pangkat as, fungsi tangga, dan delta Dirac. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi membaca fungsi pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus membaca fungsi dari awal sampai akhir: rumusan soal, penerapan pakem Cauchy-Euler coba x^m dan koefisien tak tentu kali x^ pangkat s pada membaca fungsi, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data membaca fungsi yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang membaca fungsi dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam soal cerita hampiran dengan Chebyshev. Ruang subbab berikutnya ("Menyusun hampiran") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, membaca fungsi meletakkan bekal bagi seluruh rangkaian soal cerita hampiran dengan Chebyshev. Ke depan, hasilnya diteruskan ke "Menyusun hampiran", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Persamaan Diferensial ditopang oleh pakem PDP parabolik-eliptik-hiperbolik, d'Alembert, dan prinsip maksimum; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil membaca fungsi sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>B. Menyusun hampiran</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menyusun hampiran secara tepat dalam rangkaian soal cerita hampiran dengan Chebyshev. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil menyusun hampiran dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok menyusun hampiran dalam soal cerita hampiran dengan Chebyshev</li>
    <li>Kerangka: Poincare-Bendixson bidang dua dan bifurkasi Hopf saddle-node; kerangka kerja terkait: Laplace pergeseran e pangkat as, fungsi tangga, dan delta Dirac</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: menyusun hampiran dipahami mengikuti pakem cabang Persamaan Diferensial — Bessel, Legendre (Rodrigues), Hermite, Laguerre, dan Chebyshev. Pembaca dikenalkan pada kosakata pokoknya — menyusun hampiran — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di soal cerita hampiran dengan Chebyshev, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada menyusun hampiran bertumpu pada pakem cabang ini: Wronskian dan identitas Abel, variasi parameter, reduksi orde. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal menyusun hampiran dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi soal cerita hampiran dengan Chebyshev diambil kasus yang memuat menyusun hampiran, lalu menyusun hampiran dikerjakan mengikuti pakem matriks fundamental exp(At) dan Jordan memberi t e lambda t sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data menyusun hampiran dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga menyusun hampiran harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam soal cerita hampiran dengan Chebyshev. Ruang subbab sebelumnya ("Membaca fungsi") dan subbab berikutnya ("Menghitung") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Membaca fungsi" sebagai bekal masuk; tanpa bekal itu, menyusun hampiran kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Menghitung", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Persamaan Diferensial, subbab ini menempati simpul yang menghubungkan soal cerita hampiran dengan Chebyshev dengan pakem Poincare-Bendixson bidang dua dan bifurkasi Hopf saddle-node; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada menyusun hampiran, kekeliruan khas pembaca adalah tertukar antara menyusun hampiran dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>C. Menghitung</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menghitung secara tepat dalam rangkaian soal cerita hampiran dengan Chebyshev. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai menghitung — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok menghitung dalam soal cerita hampiran dengan Chebyshev</li>
    <li>Kerangka: PDP parabolik-eliptik-hiperbolik, d'Alembert, dan prinsip maksimum; dimensi hitung terkait: Laplace pergeseran e pangkat as, fungsi tangga, dan delta Dirac</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah menghitung, dibaca persis dalam pakem cabang Persamaan Diferensial: Bessel, Legendre (Rodrigues), Hermite, Laguerre, dan Chebyshev. Istilah penyusunnya — menghitung — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam soal cerita hampiran dengan Chebyshev. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: Frobenius: selisih bulat memunculkan suku logaritma. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks menghitung.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada menghitung, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang soal cerita hampiran dengan Chebyshev yang memuat menghitung: diketahui dan ditanyakan ditulis lebih dulu, pakem PDP parabolik-eliptik-hiperbolik, d'Alembert, dan prinsip maksimum diterapkan pada menghitung baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada menghitung diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada menghitung, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam soal cerita hampiran dengan Chebyshev. Ruang subbab sebelumnya ("Menyusun hampiran") dan subbab berikutnya ("Memeriksa") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Menyusun hampiran" sebagai bekal masuk; tanpa bekal itu, menghitung kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Memeriksa", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Persamaan Diferensial, pokok ini bertumpu pada pakem matriks fundamental exp(At) dan Jordan memberi t e lambda t dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada menghitung ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (Frobenius: selisih bulat memunculkan suku logaritma); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>D. Memeriksa</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu memeriksa secara tepat dalam rangkaian soal cerita hampiran dengan Chebyshev. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil memeriksa dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok memeriksa dalam soal cerita hampiran dengan Chebyshev</li>
    <li>Kerangka: persamaan eksak turunan parsial M terhadap y = N terhadap x; kerangka kerja terkait: matriks fundamental exp(At) dan Jordan memberi t e lambda t</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah memeriksa, dibaca persis dalam pakem cabang Persamaan Diferensial: Bessel, Legendre (Rodrigues), Hermite, Laguerre, dan Chebyshev. Pembaca dikenalkan pada kosakata pokoknya — memeriksa — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di soal cerita hampiran dengan Chebyshev, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: Laplace pergeseran e pangkat as, fungsi tangga, dan delta Dirac. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks memeriksa.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada memeriksa, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang soal cerita hampiran dengan Chebyshev yang memuat memeriksa: diketahui dan ditanyakan ditulis lebih dulu, pakem Wronskian dan identitas Abel, variasi parameter, reduksi orde diterapkan pada memeriksa baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada memeriksa diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada memeriksa, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam soal cerita hampiran dengan Chebyshev. Ruang subbab sebelumnya ("Menghitung") dan subbab berikutnya ("Latihan menyusun polinom ortogonal") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Menghitung" sebagai bekal masuk; tanpa bekal itu, memeriksa kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Latihan menyusun polinom ortogonal", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Persamaan Diferensial, pokok ini bertumpu pada pakem PDP parabolik-eliptik-hiperbolik, d'Alembert, dan prinsip maksimum dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>E. Latihan menyusun polinom ortogonal</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan latihan menyusun polinom ortogonal secara tepat dalam rangkaian soal cerita hampiran dengan Chebyshev. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok latihan menyusun polinom ortogonal tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok latihan menyusun polinom ortogonal dalam soal cerita hampiran dengan Chebyshev</li>
    <li>Kerangka: Bernoulli substitusi v = y^(1-n) dan Riccati solusi khusus; dimensi hitung terkait: matriks fundamental exp(At) dan Jordan memberi t e lambda t</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti latihan menyusun polinom ortogonal sebagaimana dirumuskan pakem cabang Persamaan Diferensial: Bessel, Legendre (Rodrigues), Hermite, Laguerre, dan Chebyshev. Istilah penyusunnya — latihan menyusun polinom ortogonal — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam soal cerita hampiran dengan Chebyshev. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur latihan menyusun polinom ortogonal diringkas oleh pakem cabang berikut: persamaan eksak turunan parsial M terhadap y = N terhadap x. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi latihan menyusun polinom ortogonal pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus latihan menyusun polinom ortogonal dari awal sampai akhir: rumusan soal, penerapan pakem Wronskian dan identitas Abel, variasi parameter, reduksi orde pada latihan menyusun polinom ortogonal, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data latihan menyusun polinom ortogonal yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang latihan menyusun polinom ortogonal dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini soal cerita hampiran dengan Chebyshev dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Memeriksa") dan subbab berikutnya ("Memeriksa bobot") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Memeriksa" sebagai bekal masuk; tanpa bekal itu, latihan menyusun polinom ortogonal kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Memeriksa bobot", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Persamaan Diferensial ditopang oleh pakem Poincare-Bendixson bidang dua dan bifurkasi Hopf saddle-node; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil latihan menyusun polinom ortogonal sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada latihan menyusun polinom ortogonal rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam soal cerita hampiran dengan Chebyshev. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem persamaan eksak turunan parsial M terhadap y = N terhadap x, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>F. Memeriksa bobot</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu memeriksa bobot secara tepat dalam rangkaian soal cerita hampiran dengan Chebyshev. Pada akhir subbab, pembaca sanggup membedakan memeriksa bobot dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam soal cerita hampiran dengan Chebyshev.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok memeriksa bobot dalam soal cerita hampiran dengan Chebyshev</li>
    <li>Kerangka: Picard-Lindelöf: Lipschitz menjamin keunikan garis fase stabil; kerangka kerja terkait: matriks fundamental exp(At) dan Jordan memberi t e lambda t</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti memeriksa bobot sebagaimana dirumuskan pakem cabang Persamaan Diferensial: Bessel, Legendre (Rodrigues), Hermite, Laguerre, dan Chebyshev. Pembaca dikenalkan pada kosakata pokoknya — memeriksa bobot — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di soal cerita hampiran dengan Chebyshev, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur memeriksa bobot diringkas oleh pakem cabang berikut: Frobenius: selisih bulat memunculkan suku logaritma. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi memeriksa bobot pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus memeriksa bobot dari awal sampai akhir: rumusan soal, penerapan pakem kriteria Hurwitz bagian real negatif dan Lyapunov V dot negatif pada memeriksa bobot, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data memeriksa bobot yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang memeriksa bobot dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam soal cerita hampiran dengan Chebyshev. Ruang subbab sebelumnya ("Latihan menyusun polinom ortogonal") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Latihan menyusun polinom ortogonal" sebagai bekal masuk; tanpa bekal itu, memeriksa bobot kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal soal cerita hampiran dengan Chebyshev untuk dipakai pada bab berikutnya, "Menaksir galat hampiran ortogonal". Kedudukan subbab ini pada cabang Persamaan Diferensial ditopang oleh pakem PDP parabolik-eliptik-hiperbolik, d'Alembert, dan prinsip maksimum; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil memeriksa bobot sebagai bahan mentahnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 17: Menaksir galat hampiran ortogonal</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Fungsi Ortogonal Lanjutan: Laguerre, Hermite, dan Chebyshev" (Bidang Matematika, cabang Persamaan Diferensial, kelompok 03. Solusi Deret dan Fungsi Spesial). Isi bab bergerak melalui contoh pembanding; Memeriksa kewajaran; Menyimpulkan; Mencatat hasil. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan menaksir galat hampiran ortogonal sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Contoh pembanding</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan contoh pembanding secara tepat dalam rangkaian menaksir galat hampiran ortogonal. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai contoh pembanding — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok contoh pembanding dalam menaksir galat hampiran ortogonal</li>
    <li>Kerangka: Wronskian dan identitas Abel, variasi parameter, reduksi orde; dimensi hitung terkait: kriteria Hurwitz bagian real negatif dan Lyapunov V dot negatif</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: contoh pembanding dipahami mengikuti pakem cabang Persamaan Diferensial — kriteria Hurwitz bagian real negatif dan Lyapunov V dot negatif. Istilah penyusunnya — contoh pembanding — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam menaksir galat hampiran ortogonal. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada contoh pembanding bertumpu pada pakem cabang ini: Poincare-Bendixson bidang dua dan bifurkasi Hopf saddle-node. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal contoh pembanding dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi menaksir galat hampiran ortogonal diambil kasus yang memuat contoh pembanding, lalu contoh pembanding dikerjakan mengikuti pakem persamaan eksak turunan parsial M terhadap y = N terhadap x sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data contoh pembanding dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga contoh pembanding harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam menaksir galat hampiran ortogonal. Ruang subbab berikutnya ("Memeriksa kewajaran") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, contoh pembanding meletakkan bekal bagi seluruh rangkaian menaksir galat hampiran ortogonal. Ke depan, hasilnya diteruskan ke "Memeriksa kewajaran", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Persamaan Diferensial, subbab ini menempati simpul yang menghubungkan menaksir galat hampiran ortogonal dengan pakem PDP parabolik-eliptik-hiperbolik, d'Alembert, dan prinsip maksimum; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>B. Memeriksa kewajaran</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu memeriksa kewajaran secara tepat dalam rangkaian menaksir galat hampiran ortogonal. Pada akhir subbab, pembaca sanggup membedakan memeriksa kewajaran dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam menaksir galat hampiran ortogonal.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok memeriksa kewajaran dalam menaksir galat hampiran ortogonal</li>
    <li>Kerangka: Cauchy-Euler coba x^m dan koefisien tak tentu kali x^ pangkat s; kerangka kerja terkait: kriteria Hurwitz bagian real negatif dan Lyapunov V dot negatif</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: memeriksa kewajaran dipahami mengikuti pakem cabang Persamaan Diferensial — persamaan eksak turunan parsial M terhadap y = N terhadap x. Istilah penyusunnya — memeriksa kewajaran — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam menaksir galat hampiran ortogonal. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada memeriksa kewajaran bertumpu pada pakem cabang ini: PDP parabolik-eliptik-hiperbolik, d'Alembert, dan prinsip maksimum. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal memeriksa kewajaran dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi menaksir galat hampiran ortogonal diambil kasus yang memuat memeriksa kewajaran, lalu memeriksa kewajaran dikerjakan mengikuti pakem Bernoulli substitusi v = y^(1-n) dan Riccati solusi khusus sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data memeriksa kewajaran dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga memeriksa kewajaran harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini menaksir galat hampiran ortogonal dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Contoh pembanding") dan subbab berikutnya ("Menyimpulkan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Contoh pembanding" sebagai bekal masuk; tanpa bekal itu, memeriksa kewajaran kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Menyimpulkan", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Persamaan Diferensial, subbab ini menempati simpul yang menghubungkan menaksir galat hampiran ortogonal dengan pakem Bessel, Legendre (Rodrigues), Hermite, Laguerre, dan Chebyshev; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>C. Menyimpulkan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menyimpulkan secara tepat dalam rangkaian menaksir galat hampiran ortogonal. Pada akhir subbab, pembaca sanggup membedakan menyimpulkan dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam menaksir galat hampiran ortogonal.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok menyimpulkan dalam menaksir galat hampiran ortogonal</li>
    <li>Kerangka: Frobenius: selisih bulat memunculkan suku logaritma; dimensi hitung terkait: kriteria Hurwitz bagian real negatif dan Lyapunov V dot negatif</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah menyimpulkan, dibaca persis dalam pakem cabang Persamaan Diferensial: Cauchy-Euler coba x^m dan koefisien tak tentu kali x^ pangkat s. Pembaca dikenalkan pada kosakata pokoknya — menyimpulkan — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di menaksir galat hampiran ortogonal, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: persamaan eksak turunan parsial M terhadap y = N terhadap x. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks menyimpulkan.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada menyimpulkan, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang menaksir galat hampiran ortogonal yang memuat menyimpulkan: diketahui dan ditanyakan ditulis lebih dulu, pakem matriks fundamental exp(At) dan Jordan memberi t e lambda t diterapkan pada menyimpulkan baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada menyimpulkan diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada menyimpulkan, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini menaksir galat hampiran ortogonal dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Memeriksa kewajaran") dan subbab berikutnya ("Mencatat hasil") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Memeriksa kewajaran" sebagai bekal masuk; tanpa bekal itu, menyimpulkan kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Mencatat hasil", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Persamaan Diferensial, pokok ini bertumpu pada pakem Poincare-Bendixson bidang dua dan bifurkasi Hopf saddle-node dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada menyimpulkan ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (persamaan eksak turunan parsial M terhadap y = N terhadap x); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>D. Mencatat hasil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu mencatat hasil secara tepat dalam rangkaian menaksir galat hampiran ortogonal. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai mencatat hasil — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mencatat hasil dalam menaksir galat hampiran ortogonal</li>
    <li>Kerangka: Bessel, Legendre (Rodrigues), Hermite, Laguerre, dan Chebyshev; kerangka kerja terkait: Poincare-Bendixson bidang dua dan bifurkasi Hopf saddle-node</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah mencatat hasil, dibaca persis dalam pakem cabang Persamaan Diferensial: PDP parabolik-eliptik-hiperbolik, d'Alembert, dan prinsip maksimum. Istilah penyusunnya — mencatat hasil — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam menaksir galat hampiran ortogonal. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: Picard-Lindelöf: Lipschitz menjamin keunikan garis fase stabil. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks mencatat hasil.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada mencatat hasil, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang menaksir galat hampiran ortogonal yang memuat mencatat hasil: diketahui dan ditanyakan ditulis lebih dulu, pakem Laplace pergeseran e pangkat as, fungsi tangga, dan delta Dirac diterapkan pada mencatat hasil baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada mencatat hasil diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada mencatat hasil, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini menaksir galat hampiran ortogonal dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Menyimpulkan") dan subbab berikutnya ("Memeriksa bobot") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Menyimpulkan" sebagai bekal masuk; tanpa bekal itu, mencatat hasil kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Memeriksa bobot", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Persamaan Diferensial, pokok ini bertumpu pada pakem kriteria Hurwitz bagian real negatif dan Lyapunov V dot negatif dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>E. Memeriksa bobot</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu memeriksa bobot secara tepat dalam rangkaian menaksir galat hampiran ortogonal. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai memeriksa bobot — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok memeriksa bobot dalam menaksir galat hampiran ortogonal</li>
    <li>Kerangka: Laplace pergeseran e pangkat as, fungsi tangga, dan delta Dirac; dimensi hitung terkait: Poincare-Bendixson bidang dua dan bifurkasi Hopf saddle-node</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti memeriksa bobot sebagaimana dirumuskan pakem cabang Persamaan Diferensial: kriteria Hurwitz bagian real negatif dan Lyapunov V dot negatif. Pembaca dikenalkan pada kosakata pokoknya — memeriksa bobot — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di menaksir galat hampiran ortogonal, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur memeriksa bobot diringkas oleh pakem cabang berikut: Wronskian dan identitas Abel, variasi parameter, reduksi orde. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi memeriksa bobot pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus memeriksa bobot dari awal sampai akhir: rumusan soal, penerapan pakem persamaan eksak turunan parsial M terhadap y = N terhadap x pada memeriksa bobot, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data memeriksa bobot yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang memeriksa bobot dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini menaksir galat hampiran ortogonal dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Mencatat hasil") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mencatat hasil" sebagai bekal masuk; tanpa bekal itu, memeriksa bobot kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal menaksir galat hampiran ortogonal untuk dipakai pada bab berikutnya, "Kajian kasus hampiran getaran kuantum". Kedudukan subbab ini pada cabang Persamaan Diferensial ditopang oleh pakem Poincare-Bendixson bidang dua dan bifurkasi Hopf saddle-node; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil memeriksa bobot sebagai bahan mentahnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 18: Kajian kasus hampiran getaran kuantum</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Fungsi Ortogonal Lanjutan: Laguerre, Hermite, dan Chebyshev" (Bidang Matematika, cabang Persamaan Diferensial, kelompok 03. Solusi Deret dan Fungsi Spesial). Isi bab bergerak melalui membaca data; Menyelesaikan; Menyimpulkan; Menyusun laporan. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan kajian kasus hampiran getaran kuantum sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Membaca data</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu membaca data secara tepat dalam rangkaian kajian kasus hampiran getaran kuantum. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil membaca data dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok membaca data dalam kajian kasus hampiran getaran kuantum</li>
    <li>Kerangka: matriks fundamental exp(At) dan Jordan memberi t e lambda t; dimensi hitung terkait: Poincare-Bendixson bidang dua dan bifurkasi Hopf saddle-node</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti membaca data sebagaimana dirumuskan pakem cabang Persamaan Diferensial: Bessel, Legendre (Rodrigues), Hermite, Laguerre, dan Chebyshev. Unsur istilah yang menyusunnya (membaca data) diurai lebih dulu, sebab kekeliruan pada kajian kasus hampiran getaran kuantum umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur membaca data diringkas oleh pakem cabang berikut: Cauchy-Euler coba x^m dan koefisien tak tentu kali x^ pangkat s. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi membaca data pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus membaca data dari awal sampai akhir: rumusan soal, penerapan pakem matriks fundamental exp(At) dan Jordan memberi t e lambda t pada membaca data, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data membaca data yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang membaca data dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam kajian kasus hampiran getaran kuantum. Ruang subbab berikutnya ("Menyelesaikan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, membaca data meletakkan bekal bagi seluruh rangkaian kajian kasus hampiran getaran kuantum. Ke depan, hasilnya diteruskan ke "Menyelesaikan", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Persamaan Diferensial ditopang oleh pakem Laplace pergeseran e pangkat as, fungsi tangga, dan delta Dirac; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil membaca data sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada membaca data rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam kajian kasus hampiran getaran kuantum. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem Cauchy-Euler coba x^m dan koefisien tak tentu kali x^ pangkat s, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>B. Menyelesaikan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menyelesaikan secara tepat dalam rangkaian kajian kasus hampiran getaran kuantum. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil menyelesaikan dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok menyelesaikan dalam kajian kasus hampiran getaran kuantum</li>
    <li>Kerangka: kriteria Hurwitz bagian real negatif dan Lyapunov V dot negatif; kerangka kerja terkait: PDP parabolik-eliptik-hiperbolik, d'Alembert, dan prinsip maksimum</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti menyelesaikan sebagaimana dirumuskan pakem cabang Persamaan Diferensial: persamaan eksak turunan parsial M terhadap y = N terhadap x. Unsur istilah yang menyusunnya (menyelesaikan) diurai lebih dulu, sebab kekeliruan pada kajian kasus hampiran getaran kuantum umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur menyelesaikan diringkas oleh pakem cabang berikut: PDP parabolik-eliptik-hiperbolik, d'Alembert, dan prinsip maksimum. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi menyelesaikan pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus menyelesaikan dari awal sampai akhir: rumusan soal, penerapan pakem Frobenius: selisih bulat memunculkan suku logaritma pada menyelesaikan, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data menyelesaikan yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang menyelesaikan dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini kajian kasus hampiran getaran kuantum dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Membaca data") dan subbab berikutnya ("Menyimpulkan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Membaca data" sebagai bekal masuk; tanpa bekal itu, menyelesaikan kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Menyimpulkan", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Persamaan Diferensial ditopang oleh pakem Wronskian dan identitas Abel, variasi parameter, reduksi orde; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil menyelesaikan sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada menyelesaikan rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam kajian kasus hampiran getaran kuantum. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem PDP parabolik-eliptik-hiperbolik, d'Alembert, dan prinsip maksimum, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>C. Menyimpulkan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menyimpulkan secara tepat dalam rangkaian kajian kasus hampiran getaran kuantum. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok menyimpulkan tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok menyimpulkan dalam kajian kasus hampiran getaran kuantum</li>
    <li>Kerangka: Poincare-Bendixson bidang dua dan bifurkasi Hopf saddle-node; dimensi hitung terkait: PDP parabolik-eliptik-hiperbolik, d'Alembert, dan prinsip maksimum</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti menyimpulkan sebagaimana dirumuskan pakem cabang Persamaan Diferensial: Frobenius: selisih bulat memunculkan suku logaritma. Unsur istilah yang menyusunnya (menyimpulkan) diurai lebih dulu, sebab kekeliruan pada kajian kasus hampiran getaran kuantum umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur menyimpulkan diringkas oleh pakem cabang berikut: matriks fundamental exp(At) dan Jordan memberi t e lambda t. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi menyimpulkan pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus menyimpulkan dari awal sampai akhir: rumusan soal, penerapan pakem Wronskian dan identitas Abel, variasi parameter, reduksi orde pada menyimpulkan, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data menyimpulkan yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang menyimpulkan dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam kajian kasus hampiran getaran kuantum. Ruang subbab sebelumnya ("Menyelesaikan") dan subbab berikutnya ("Menyusun laporan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Menyelesaikan" sebagai bekal masuk; tanpa bekal itu, menyimpulkan kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Menyusun laporan", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Persamaan Diferensial ditopang oleh pakem PDP parabolik-eliptik-hiperbolik, d'Alembert, dan prinsip maksimum; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil menyimpulkan sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>D. Menyusun laporan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menyusun laporan secara tepat dalam rangkaian kajian kasus hampiran getaran kuantum. Pada akhir subbab, pembaca sanggup membedakan menyusun laporan dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam kajian kasus hampiran getaran kuantum.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok menyusun laporan dalam kajian kasus hampiran getaran kuantum</li>
    <li>Kerangka: PDP parabolik-eliptik-hiperbolik, d'Alembert, dan prinsip maksimum; kerangka kerja terkait: PDP parabolik-eliptik-hiperbolik, d'Alembert, dan prinsip maksimum</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah menyusun laporan, dibaca persis dalam pakem cabang Persamaan Diferensial: matriks fundamental exp(At) dan Jordan memberi t e lambda t. Istilah penyusunnya — menyusun laporan — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam kajian kasus hampiran getaran kuantum. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: Bessel, Legendre (Rodrigues), Hermite, Laguerre, dan Chebyshev. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks menyusun laporan.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada menyusun laporan, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang kajian kasus hampiran getaran kuantum yang memuat menyusun laporan: diketahui dan ditanyakan ditulis lebih dulu, pakem Frobenius: selisih bulat memunculkan suku logaritma diterapkan pada menyusun laporan baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada menyusun laporan diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada menyusun laporan, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam kajian kasus hampiran getaran kuantum. Ruang subbab sebelumnya ("Menyimpulkan") dan subbab berikutnya ("Mencatat hasil") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Menyimpulkan" sebagai bekal masuk; tanpa bekal itu, menyusun laporan kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Mencatat hasil", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Persamaan Diferensial, pokok ini bertumpu pada pakem kriteria Hurwitz bagian real negatif dan Lyapunov V dot negatif dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada menyusun laporan ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (Bessel, Legendre (Rodrigues), Hermite, Laguerre, dan Chebyshev); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>E. Mencatat hasil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu mencatat hasil secara tepat dalam rangkaian kajian kasus hampiran getaran kuantum. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil mencatat hasil dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mencatat hasil dalam kajian kasus hampiran getaran kuantum</li>
    <li>Kerangka: persamaan eksak turunan parsial M terhadap y = N terhadap x; dimensi hitung terkait: persamaan eksak turunan parsial M terhadap y = N terhadap x</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah mencatat hasil, dibaca persis dalam pakem cabang Persamaan Diferensial: Laplace pergeseran e pangkat as, fungsi tangga, dan delta Dirac. Unsur istilah yang menyusunnya (mencatat hasil) diurai lebih dulu, sebab kekeliruan pada kajian kasus hampiran getaran kuantum umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: Frobenius: selisih bulat memunculkan suku logaritma. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks mencatat hasil.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada mencatat hasil, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang kajian kasus hampiran getaran kuantum yang memuat mencatat hasil: diketahui dan ditanyakan ditulis lebih dulu, pakem kriteria Hurwitz bagian real negatif dan Lyapunov V dot negatif diterapkan pada mencatat hasil baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada mencatat hasil diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada mencatat hasil, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini kajian kasus hampiran getaran kuantum dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Menyusun laporan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Menyusun laporan" sebagai bekal masuk; tanpa bekal itu, mencatat hasil kehilangan titik berangkatnya. Sebagai subbab penutup, pokok ini menjadi bekal akhir buku dan jembatan ke buku lain dalam kelompok 03. Solusi Deret dan Fungsi Spesial. Pada peta cabang Persamaan Diferensial, pokok ini bertumpu pada pakem Bernoulli substitusi v = y^(1-n) dan Riccati solusi khusus dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>
