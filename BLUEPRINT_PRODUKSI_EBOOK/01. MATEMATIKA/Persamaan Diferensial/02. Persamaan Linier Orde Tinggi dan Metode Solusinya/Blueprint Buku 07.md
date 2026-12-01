<h1>Persamaan Tak Homogen: Resonansi, Frekuensi Kritis, dan Solusi Khusus</h1>

<h2>Daftar Bab Buku 07</h2>

<p><strong>Batas Cakupan:</strong> respon khusus persamaan linier tak homogen — pembebanan konstan dan periodik, resonansi, serta frekuensi kritis; metode koefisien variasi parametriknya menjadi milik Buku 05, pemaksaan sistem matriksnya menjadi milik Buku 19, penerapan sirkuit serta getarannya menjadi milik rumpun 09.</p>

<details>
<summary><h2>Bab 1: Gagasan persamaan tak homogen</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Persamaan Tak Homogen: Resonansi, Frekuensi Kritis, dan Solusi Khusus" (Bidang Matematika, cabang Persamaan Diferensial, kelompok 02. Persamaan Linier Orde Tinggi dan Metode Solusinya). Isi bab bergerak melalui suku pemaksa; Contoh kasus; Memeriksa hasil; Menyimpulkan. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan gagasan persamaan tak homogen sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Suku pemaksa</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan suku pemaksa secara tepat dalam rangkaian gagasan persamaan tak homogen. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok suku pemaksa tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok suku pemaksa dalam gagasan persamaan tak homogen</li>
    <li>Kerangka: Bernoulli substitusi v = y^(1-n) dan Riccati solusi khusus; dimensi hitung terkait: Cauchy-Euler coba x^m dan koefisien tak tentu kali x^ pangkat s</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: suku pemaksa dipahami mengikuti pakem cabang Persamaan Diferensial — Frobenius: selisih bulat memunculkan suku logaritma. Unsur istilah yang menyusunnya (suku pemaksa) diurai lebih dulu, sebab kekeliruan pada gagasan persamaan tak homogen umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada suku pemaksa bertumpu pada pakem cabang ini: persamaan eksak turunan parsial M terhadap y = N terhadap x. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal suku pemaksa dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi gagasan persamaan tak homogen diambil kasus yang memuat suku pemaksa, lalu suku pemaksa dikerjakan mengikuti pakem kriteria Hurwitz bagian real negatif dan Lyapunov V dot negatif sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data suku pemaksa dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga suku pemaksa harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam gagasan persamaan tak homogen. Ruang subbab berikutnya ("Contoh kasus") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, suku pemaksa meletakkan bekal bagi seluruh rangkaian gagasan persamaan tak homogen. Ke depan, hasilnya diteruskan ke "Contoh kasus", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Persamaan Diferensial, subbab ini menempati simpul yang menghubungkan gagasan persamaan tak homogen dengan pakem Picard-Lindelöf: Lipschitz menjamin keunikan garis fase stabil; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada suku pemaksa, kekeliruan khas pembaca adalah tertukar antara suku pemaksa dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>B. Contoh kasus</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan contoh kasus secara tepat dalam rangkaian gagasan persamaan tak homogen. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil contoh kasus dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok contoh kasus dalam gagasan persamaan tak homogen</li>
    <li>Kerangka: Picard-Lindelöf: Lipschitz menjamin keunikan garis fase stabil; kerangka kerja terkait: Cauchy-Euler coba x^m dan koefisien tak tentu kali x^ pangkat s</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah contoh kasus, dibaca persis dalam pakem cabang Persamaan Diferensial: persamaan eksak turunan parsial M terhadap y = N terhadap x. Istilah penyusunnya — contoh kasus — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam gagasan persamaan tak homogen. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: matriks fundamental exp(At) dan Jordan memberi t e lambda t. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks contoh kasus.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada contoh kasus, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang gagasan persamaan tak homogen yang memuat contoh kasus: diketahui dan ditanyakan ditulis lebih dulu, pakem Poincare-Bendixson bidang dua dan bifurkasi Hopf saddle-node diterapkan pada contoh kasus baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada contoh kasus diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada contoh kasus, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam gagasan persamaan tak homogen. Ruang subbab sebelumnya ("Suku pemaksa") dan subbab berikutnya ("Memeriksa hasil") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Suku pemaksa" sebagai bekal masuk; tanpa bekal itu, contoh kasus kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Memeriksa hasil", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Persamaan Diferensial, pokok ini bertumpu pada pakem kriteria Hurwitz bagian real negatif dan Lyapunov V dot negatif dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>C. Memeriksa hasil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu memeriksa hasil secara tepat dalam rangkaian gagasan persamaan tak homogen. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil memeriksa hasil dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok memeriksa hasil dalam gagasan persamaan tak homogen</li>
    <li>Kerangka: Wronskian dan identitas Abel, variasi parameter, reduksi orde; dimensi hitung terkait: Frobenius: selisih bulat memunculkan suku logaritma</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah memeriksa hasil, dibaca persis dalam pakem cabang Persamaan Diferensial: persamaan eksak turunan parsial M terhadap y = N terhadap x. Unsur istilah yang menyusunnya (memeriksa hasil) diurai lebih dulu, sebab kekeliruan pada gagasan persamaan tak homogen umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: Bessel, Legendre (Rodrigues), Hermite, Laguerre, dan Chebyshev. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks memeriksa hasil.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada memeriksa hasil, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang gagasan persamaan tak homogen yang memuat memeriksa hasil: diketahui dan ditanyakan ditulis lebih dulu, pakem Frobenius: selisih bulat memunculkan suku logaritma diterapkan pada memeriksa hasil baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada memeriksa hasil diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada memeriksa hasil, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam gagasan persamaan tak homogen. Ruang subbab sebelumnya ("Contoh kasus") dan subbab berikutnya ("Menyimpulkan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Contoh kasus" sebagai bekal masuk; tanpa bekal itu, memeriksa hasil kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Menyimpulkan", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Persamaan Diferensial, pokok ini bertumpu pada pakem Poincare-Bendixson bidang dua dan bifurkasi Hopf saddle-node dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>D. Menyimpulkan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menyimpulkan secara tepat dalam rangkaian gagasan persamaan tak homogen. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil menyimpulkan dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok menyimpulkan dalam gagasan persamaan tak homogen</li>
    <li>Kerangka: Cauchy-Euler coba x^m dan koefisien tak tentu kali x^ pangkat s; kerangka kerja terkait: Frobenius: selisih bulat memunculkan suku logaritma</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah menyimpulkan, dibaca persis dalam pakem cabang Persamaan Diferensial: persamaan eksak turunan parsial M terhadap y = N terhadap x. Istilah penyusunnya — menyimpulkan — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam gagasan persamaan tak homogen. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: Poincare-Bendixson bidang dua dan bifurkasi Hopf saddle-node. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks menyimpulkan.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada menyimpulkan, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang gagasan persamaan tak homogen yang memuat menyimpulkan: diketahui dan ditanyakan ditulis lebih dulu, pakem Laplace pergeseran e pangkat as, fungsi tangga, dan delta Dirac diterapkan pada menyimpulkan baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada menyimpulkan diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada menyimpulkan, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini gagasan persamaan tak homogen dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Memeriksa hasil") dan subbab berikutnya ("Latihan menebak solusi khusus") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Memeriksa hasil" sebagai bekal masuk; tanpa bekal itu, menyimpulkan kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Latihan menebak solusi khusus", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Persamaan Diferensial, pokok ini bertumpu pada pakem Bernoulli substitusi v = y^(1-n) dan Riccati solusi khusus dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>E. Latihan menebak solusi khusus</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan latihan menebak solusi khusus secara tepat dalam rangkaian gagasan persamaan tak homogen. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai latihan menebak solusi khusus — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok latihan menebak solusi khusus dalam gagasan persamaan tak homogen</li>
    <li>Kerangka: Frobenius: selisih bulat memunculkan suku logaritma; dimensi hitung terkait: Frobenius: selisih bulat memunculkan suku logaritma</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti latihan menebak solusi khusus sebagaimana dirumuskan pakem cabang Persamaan Diferensial: Bernoulli substitusi v = y^(1-n) dan Riccati solusi khusus. Istilah penyusunnya — latihan menebak solusi khusus — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam gagasan persamaan tak homogen. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur latihan menebak solusi khusus diringkas oleh pakem cabang berikut: persamaan eksak turunan parsial M terhadap y = N terhadap x. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi latihan menebak solusi khusus pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus latihan menebak solusi khusus dari awal sampai akhir: rumusan soal, penerapan pakem Poincare-Bendixson bidang dua dan bifurkasi Hopf saddle-node pada latihan menebak solusi khusus, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data latihan menebak solusi khusus yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang latihan menebak solusi khusus dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam gagasan persamaan tak homogen. Ruang subbab sebelumnya ("Menyimpulkan") dan subbab berikutnya ("Memeriksa kasus resonansi") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Menyimpulkan" sebagai bekal masuk; tanpa bekal itu, latihan menebak solusi khusus kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Memeriksa kasus resonansi", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Persamaan Diferensial ditopang oleh pakem matriks fundamental exp(At) dan Jordan memberi t e lambda t; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil latihan menebak solusi khusus sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada latihan menebak solusi khusus rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam gagasan persamaan tak homogen. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem persamaan eksak turunan parsial M terhadap y = N terhadap x, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>F. Memeriksa kasus resonansi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu memeriksa kasus resonansi secara tepat dalam rangkaian gagasan persamaan tak homogen. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai memeriksa kasus resonansi — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok memeriksa kasus resonansi dalam gagasan persamaan tak homogen</li>
    <li>Kerangka: Bessel, Legendre (Rodrigues), Hermite, Laguerre, dan Chebyshev; kerangka kerja terkait: Bessel, Legendre (Rodrigues), Hermite, Laguerre, dan Chebyshev</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: memeriksa kasus resonansi dipahami mengikuti pakem cabang Persamaan Diferensial — persamaan eksak turunan parsial M terhadap y = N terhadap x. Unsur istilah yang menyusunnya (memeriksa kasus resonansi) diurai lebih dulu, sebab kekeliruan pada gagasan persamaan tak homogen umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada memeriksa kasus resonansi bertumpu pada pakem cabang ini: kriteria Hurwitz bagian real negatif dan Lyapunov V dot negatif. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal memeriksa kasus resonansi dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi gagasan persamaan tak homogen diambil kasus yang memuat memeriksa kasus resonansi, lalu memeriksa kasus resonansi dikerjakan mengikuti pakem Frobenius: selisih bulat memunculkan suku logaritma sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data memeriksa kasus resonansi dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga memeriksa kasus resonansi harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam gagasan persamaan tak homogen. Ruang subbab sebelumnya ("Latihan menebak solusi khusus") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Latihan menebak solusi khusus" sebagai bekal masuk; tanpa bekal itu, memeriksa kasus resonansi kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal gagasan persamaan tak homogen untuk dipakai pada bab berikutnya, "Metode koefisien tak tentu". Dalam susunan cabang Persamaan Diferensial, subbab ini menempati simpul yang menghubungkan gagasan persamaan tak homogen dengan pakem Laplace pergeseran e pangkat as, fungsi tangga, dan delta Dirac; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 2: Metode koefisien tak tentu</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Persamaan Tak Homogen: Resonansi, Frekuensi Kritis, dan Solusi Khusus" (Bidang Matematika, cabang Persamaan Diferensial, kelompok 02. Persamaan Linier Orde Tinggi dan Metode Solusinya). Isi bab bergerak melalui menebak bentuk; Contoh kasus; Memeriksa hasil; Menyimpulkan. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan metode koefisien tak tentu sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Menebak bentuk</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menebak bentuk secara tepat dalam rangkaian metode koefisien tak tentu. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai menebak bentuk — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok menebak bentuk dalam metode koefisien tak tentu</li>
    <li>Kerangka: Laplace pergeseran e pangkat as, fungsi tangga, dan delta Dirac; dimensi hitung terkait: Bessel, Legendre (Rodrigues), Hermite, Laguerre, dan Chebyshev</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah menebak bentuk, dibaca persis dalam pakem cabang Persamaan Diferensial: Cauchy-Euler coba x^m dan koefisien tak tentu kali x^ pangkat s. Unsur istilah yang menyusunnya (menebak bentuk) diurai lebih dulu, sebab kekeliruan pada metode koefisien tak tentu umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: Bernoulli substitusi v = y^(1-n) dan Riccati solusi khusus. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks menebak bentuk.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada menebak bentuk, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang metode koefisien tak tentu yang memuat menebak bentuk: diketahui dan ditanyakan ditulis lebih dulu, pakem PDP parabolik-eliptik-hiperbolik, d'Alembert, dan prinsip maksimum diterapkan pada menebak bentuk baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada menebak bentuk diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada menebak bentuk, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam metode koefisien tak tentu. Ruang subbab berikutnya ("Contoh kasus") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, menebak bentuk meletakkan bekal bagi seluruh rangkaian metode koefisien tak tentu. Ke depan, hasilnya diteruskan ke "Contoh kasus", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Persamaan Diferensial, pokok ini bertumpu pada pakem Picard-Lindelöf: Lipschitz menjamin keunikan garis fase stabil dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada menebak bentuk ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (Bernoulli substitusi v = y^(1-n) dan Riccati solusi khusus); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>B. Contoh kasus</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan contoh kasus secara tepat dalam rangkaian metode koefisien tak tentu. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai contoh kasus — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok contoh kasus dalam metode koefisien tak tentu</li>
    <li>Kerangka: matriks fundamental exp(At) dan Jordan memberi t e lambda t; kerangka kerja terkait: Bessel, Legendre (Rodrigues), Hermite, Laguerre, dan Chebyshev</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah contoh kasus, dibaca persis dalam pakem cabang Persamaan Diferensial: Cauchy-Euler coba x^m dan koefisien tak tentu kali x^ pangkat s. Pembaca dikenalkan pada kosakata pokoknya — contoh kasus — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di metode koefisien tak tentu, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: matriks fundamental exp(At) dan Jordan memberi t e lambda t. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks contoh kasus.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada contoh kasus, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang metode koefisien tak tentu yang memuat contoh kasus: diketahui dan ditanyakan ditulis lebih dulu, pakem Picard-Lindelöf: Lipschitz menjamin keunikan garis fase stabil diterapkan pada contoh kasus baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada contoh kasus diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada contoh kasus, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam metode koefisien tak tentu. Ruang subbab sebelumnya ("Menebak bentuk") dan subbab berikutnya ("Memeriksa hasil") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Menebak bentuk" sebagai bekal masuk; tanpa bekal itu, contoh kasus kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Memeriksa hasil", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Persamaan Diferensial, pokok ini bertumpu pada pakem Laplace pergeseran e pangkat as, fungsi tangga, dan delta Dirac dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>C. Memeriksa hasil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu memeriksa hasil secara tepat dalam rangkaian metode koefisien tak tentu. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai memeriksa hasil — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok memeriksa hasil dalam metode koefisien tak tentu</li>
    <li>Kerangka: kriteria Hurwitz bagian real negatif dan Lyapunov V dot negatif; dimensi hitung terkait: Laplace pergeseran e pangkat as, fungsi tangga, dan delta Dirac</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti memeriksa hasil sebagaimana dirumuskan pakem cabang Persamaan Diferensial: Cauchy-Euler coba x^m dan koefisien tak tentu kali x^ pangkat s. Pembaca dikenalkan pada kosakata pokoknya — memeriksa hasil — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di metode koefisien tak tentu, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur memeriksa hasil diringkas oleh pakem cabang berikut: Bernoulli substitusi v = y^(1-n) dan Riccati solusi khusus. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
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
  <p>Di sini metode koefisien tak tentu dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Contoh kasus") dan subbab berikutnya ("Menyimpulkan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Contoh kasus" sebagai bekal masuk; tanpa bekal itu, memeriksa hasil kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Menyimpulkan", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Persamaan Diferensial ditopang oleh pakem Bessel, Legendre (Rodrigues), Hermite, Laguerre, dan Chebyshev; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil memeriksa hasil sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada memeriksa hasil rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam metode koefisien tak tentu. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem Bernoulli substitusi v = y^(1-n) dan Riccati solusi khusus, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>D. Menyimpulkan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menyimpulkan secara tepat dalam rangkaian metode koefisien tak tentu. Pada akhir subbab, pembaca sanggup membedakan menyimpulkan dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam metode koefisien tak tentu.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok menyimpulkan dalam metode koefisien tak tentu</li>
    <li>Kerangka: Poincare-Bendixson bidang dua dan bifurkasi Hopf saddle-node; kerangka kerja terkait: Laplace pergeseran e pangkat as, fungsi tangga, dan delta Dirac</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah menyimpulkan, dibaca persis dalam pakem cabang Persamaan Diferensial: Cauchy-Euler coba x^m dan koefisien tak tentu kali x^ pangkat s. Unsur istilah yang menyusunnya (menyimpulkan) diurai lebih dulu, sebab kekeliruan pada metode koefisien tak tentu umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: Frobenius: selisih bulat memunculkan suku logaritma. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks menyimpulkan.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada menyimpulkan, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang metode koefisien tak tentu yang memuat menyimpulkan: diketahui dan ditanyakan ditulis lebih dulu, pakem Bessel, Legendre (Rodrigues), Hermite, Laguerre, dan Chebyshev diterapkan pada menyimpulkan baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada menyimpulkan diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada menyimpulkan, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam metode koefisien tak tentu. Ruang subbab sebelumnya ("Memeriksa hasil") dan subbab berikutnya ("Memeriksa kasus resonansi") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Memeriksa hasil" sebagai bekal masuk; tanpa bekal itu, menyimpulkan kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Memeriksa kasus resonansi", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Persamaan Diferensial, pokok ini bertumpu pada pakem Picard-Lindelöf: Lipschitz menjamin keunikan garis fase stabil dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>E. Memeriksa kasus resonansi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu memeriksa kasus resonansi secara tepat dalam rangkaian metode koefisien tak tentu. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai memeriksa kasus resonansi — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok memeriksa kasus resonansi dalam metode koefisien tak tentu</li>
    <li>Kerangka: PDP parabolik-eliptik-hiperbolik, d'Alembert, dan prinsip maksimum; dimensi hitung terkait: Laplace pergeseran e pangkat as, fungsi tangga, dan delta Dirac</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti memeriksa kasus resonansi sebagaimana dirumuskan pakem cabang Persamaan Diferensial: Cauchy-Euler coba x^m dan koefisien tak tentu kali x^ pangkat s. Pembaca dikenalkan pada kosakata pokoknya — memeriksa kasus resonansi — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di metode koefisien tak tentu, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur memeriksa kasus resonansi diringkas oleh pakem cabang berikut: matriks fundamental exp(At) dan Jordan memberi t e lambda t. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi memeriksa kasus resonansi pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus memeriksa kasus resonansi dari awal sampai akhir: rumusan soal, penerapan pakem Frobenius: selisih bulat memunculkan suku logaritma pada memeriksa kasus resonansi, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data memeriksa kasus resonansi yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang memeriksa kasus resonansi dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam metode koefisien tak tentu. Ruang subbab sebelumnya ("Menyimpulkan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Menyimpulkan" sebagai bekal masuk; tanpa bekal itu, memeriksa kasus resonansi kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal metode koefisien tak tentu untuk dipakai pada bab berikutnya, "Pemaksa polinom". Kedudukan subbab ini pada cabang Persamaan Diferensial ditopang oleh pakem Laplace pergeseran e pangkat as, fungsi tangga, dan delta Dirac; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil memeriksa kasus resonansi sebagai bahan mentahnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 3: Pemaksa polinom</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Persamaan Tak Homogen: Resonansi, Frekuensi Kritis, dan Solusi Khusus" (Bidang Matematika, cabang Persamaan Diferensial, kelompok 02. Persamaan Linier Orde Tinggi dan Metode Solusinya). Isi bab bergerak melalui contoh kasus; Memeriksa hasil; Menyimpulkan; Mencatat hasil. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan pemaksa polinom sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Contoh kasus</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan contoh kasus secara tepat dalam rangkaian pemaksa polinom. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok contoh kasus tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok contoh kasus dalam pemaksa polinom</li>
    <li>Kerangka: persamaan eksak turunan parsial M terhadap y = N terhadap x; dimensi hitung terkait: matriks fundamental exp(At) dan Jordan memberi t e lambda t</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah contoh kasus, dibaca persis dalam pakem cabang Persamaan Diferensial: persamaan eksak turunan parsial M terhadap y = N terhadap x. Unsur istilah yang menyusunnya (contoh kasus) diurai lebih dulu, sebab kekeliruan pada pemaksa polinom umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: Poincare-Bendixson bidang dua dan bifurkasi Hopf saddle-node. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks contoh kasus.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada contoh kasus, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang pemaksa polinom yang memuat contoh kasus: diketahui dan ditanyakan ditulis lebih dulu, pakem matriks fundamental exp(At) dan Jordan memberi t e lambda t diterapkan pada contoh kasus baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada contoh kasus diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada contoh kasus, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pemaksa polinom. Ruang subbab berikutnya ("Memeriksa hasil") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, contoh kasus meletakkan bekal bagi seluruh rangkaian pemaksa polinom. Ke depan, hasilnya diteruskan ke "Memeriksa hasil", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Persamaan Diferensial, pokok ini bertumpu pada pakem kriteria Hurwitz bagian real negatif dan Lyapunov V dot negatif dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>B. Memeriksa hasil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu memeriksa hasil secara tepat dalam rangkaian pemaksa polinom. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok memeriksa hasil tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok memeriksa hasil dalam pemaksa polinom</li>
    <li>Kerangka: Bernoulli substitusi v = y^(1-n) dan Riccati solusi khusus; kerangka kerja terkait: matriks fundamental exp(At) dan Jordan memberi t e lambda t</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti memeriksa hasil sebagaimana dirumuskan pakem cabang Persamaan Diferensial: Bernoulli substitusi v = y^(1-n) dan Riccati solusi khusus. Pembaca dikenalkan pada kosakata pokoknya — memeriksa hasil — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di pemaksa polinom, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur memeriksa hasil diringkas oleh pakem cabang berikut: Poincare-Bendixson bidang dua dan bifurkasi Hopf saddle-node. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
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
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pemaksa polinom. Ruang subbab sebelumnya ("Contoh kasus") dan subbab berikutnya ("Menyimpulkan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Contoh kasus" sebagai bekal masuk; tanpa bekal itu, memeriksa hasil kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Menyimpulkan", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Persamaan Diferensial ditopang oleh pakem matriks fundamental exp(At) dan Jordan memberi t e lambda t; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil memeriksa hasil sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>C. Menyimpulkan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menyimpulkan secara tepat dalam rangkaian pemaksa polinom. Pada akhir subbab, pembaca sanggup membedakan menyimpulkan dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam pemaksa polinom.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok menyimpulkan dalam pemaksa polinom</li>
    <li>Kerangka: Picard-Lindelöf: Lipschitz menjamin keunikan garis fase stabil; dimensi hitung terkait: matriks fundamental exp(At) dan Jordan memberi t e lambda t</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: menyimpulkan dipahami mengikuti pakem cabang Persamaan Diferensial — Bessel, Legendre (Rodrigues), Hermite, Laguerre, dan Chebyshev. Istilah penyusunnya — menyimpulkan — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam pemaksa polinom. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada menyimpulkan bertumpu pada pakem cabang ini: Picard-Lindelöf: Lipschitz menjamin keunikan garis fase stabil. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal menyimpulkan dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi pemaksa polinom diambil kasus yang memuat menyimpulkan, lalu menyimpulkan dikerjakan mengikuti pakem Frobenius: selisih bulat memunculkan suku logaritma sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data menyimpulkan dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga menyimpulkan harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini pemaksa polinom dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Memeriksa hasil") dan subbab berikutnya ("Mencatat hasil") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Memeriksa hasil" sebagai bekal masuk; tanpa bekal itu, menyimpulkan kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Mencatat hasil", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Persamaan Diferensial, subbab ini menempati simpul yang menghubungkan pemaksa polinom dengan pakem Bernoulli substitusi v = y^(1-n) dan Riccati solusi khusus; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>D. Mencatat hasil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu mencatat hasil secara tepat dalam rangkaian pemaksa polinom. Pada akhir subbab, pembaca sanggup membedakan mencatat hasil dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam pemaksa polinom.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mencatat hasil dalam pemaksa polinom</li>
    <li>Kerangka: Wronskian dan identitas Abel, variasi parameter, reduksi orde; kerangka kerja terkait: kriteria Hurwitz bagian real negatif dan Lyapunov V dot negatif</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti mencatat hasil sebagaimana dirumuskan pakem cabang Persamaan Diferensial: Wronskian dan identitas Abel, variasi parameter, reduksi orde. Istilah penyusunnya — mencatat hasil — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam pemaksa polinom. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur mencatat hasil diringkas oleh pakem cabang berikut: persamaan eksak turunan parsial M terhadap y = N terhadap x. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi mencatat hasil pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus mencatat hasil dari awal sampai akhir: rumusan soal, penerapan pakem Laplace pergeseran e pangkat as, fungsi tangga, dan delta Dirac pada mencatat hasil, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data mencatat hasil yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang mencatat hasil dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pemaksa polinom. Ruang subbab sebelumnya ("Menyimpulkan") dan subbab berikutnya ("Latihan menebak solusi khusus") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Menyimpulkan" sebagai bekal masuk; tanpa bekal itu, mencatat hasil kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Latihan menebak solusi khusus", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Persamaan Diferensial ditopang oleh pakem Cauchy-Euler coba x^m dan koefisien tak tentu kali x^ pangkat s; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil mencatat hasil sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada mencatat hasil rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam pemaksa polinom. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem persamaan eksak turunan parsial M terhadap y = N terhadap x, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>E. Latihan menebak solusi khusus</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan latihan menebak solusi khusus secara tepat dalam rangkaian pemaksa polinom. Pada akhir subbab, pembaca sanggup membedakan latihan menebak solusi khusus dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam pemaksa polinom.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok latihan menebak solusi khusus dalam pemaksa polinom</li>
    <li>Kerangka: Cauchy-Euler coba x^m dan koefisien tak tentu kali x^ pangkat s; dimensi hitung terkait: kriteria Hurwitz bagian real negatif dan Lyapunov V dot negatif</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah latihan menebak solusi khusus, dibaca persis dalam pakem cabang Persamaan Diferensial: Bernoulli substitusi v = y^(1-n) dan Riccati solusi khusus. Istilah penyusunnya — latihan menebak solusi khusus — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam pemaksa polinom. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: Frobenius: selisih bulat memunculkan suku logaritma. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks latihan menebak solusi khusus.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada latihan menebak solusi khusus, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang pemaksa polinom yang memuat latihan menebak solusi khusus: diketahui dan ditanyakan ditulis lebih dulu, pakem Wronskian dan identitas Abel, variasi parameter, reduksi orde diterapkan pada latihan menebak solusi khusus baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada latihan menebak solusi khusus diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada latihan menebak solusi khusus, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini pemaksa polinom dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Mencatat hasil") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mencatat hasil" sebagai bekal masuk; tanpa bekal itu, latihan menebak solusi khusus kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal pemaksa polinom untuk dipakai pada bab berikutnya, "Pemaksa eksponensial". Pada peta cabang Persamaan Diferensial, pokok ini bertumpu pada pakem Laplace pergeseran e pangkat as, fungsi tangga, dan delta Dirac dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 4: Pemaksa eksponensial</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Persamaan Tak Homogen: Resonansi, Frekuensi Kritis, dan Solusi Khusus" (Bidang Matematika, cabang Persamaan Diferensial, kelompok 02. Persamaan Linier Orde Tinggi dan Metode Solusinya). Isi bab bergerak melalui contoh kasus; Memeriksa hasil; Menyimpulkan; Mencatat hasil. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan pemaksa eksponensial sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Contoh kasus</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan contoh kasus secara tepat dalam rangkaian pemaksa eksponensial. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai contoh kasus — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok contoh kasus dalam pemaksa eksponensial</li>
    <li>Kerangka: Frobenius: selisih bulat memunculkan suku logaritma; dimensi hitung terkait: kriteria Hurwitz bagian real negatif dan Lyapunov V dot negatif</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti contoh kasus sebagaimana dirumuskan pakem cabang Persamaan Diferensial: Bessel, Legendre (Rodrigues), Hermite, Laguerre, dan Chebyshev. Pembaca dikenalkan pada kosakata pokoknya — contoh kasus — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di pemaksa eksponensial, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur contoh kasus diringkas oleh pakem cabang berikut: kriteria Hurwitz bagian real negatif dan Lyapunov V dot negatif. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi contoh kasus pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus contoh kasus dari awal sampai akhir: rumusan soal, penerapan pakem Frobenius: selisih bulat memunculkan suku logaritma pada contoh kasus, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data contoh kasus yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang contoh kasus dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini pemaksa eksponensial dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Memeriksa hasil") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, contoh kasus meletakkan bekal bagi seluruh rangkaian pemaksa eksponensial. Ke depan, hasilnya diteruskan ke "Memeriksa hasil", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Persamaan Diferensial ditopang oleh pakem Bernoulli substitusi v = y^(1-n) dan Riccati solusi khusus; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil contoh kasus sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>B. Memeriksa hasil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu memeriksa hasil secara tepat dalam rangkaian pemaksa eksponensial. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai memeriksa hasil — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok memeriksa hasil dalam pemaksa eksponensial</li>
    <li>Kerangka: Bessel, Legendre (Rodrigues), Hermite, Laguerre, dan Chebyshev; kerangka kerja terkait: Poincare-Bendixson bidang dua dan bifurkasi Hopf saddle-node</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti memeriksa hasil sebagaimana dirumuskan pakem cabang Persamaan Diferensial: Laplace pergeseran e pangkat as, fungsi tangga, dan delta Dirac. Istilah penyusunnya — memeriksa hasil — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam pemaksa eksponensial. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur memeriksa hasil diringkas oleh pakem cabang berikut: Bernoulli substitusi v = y^(1-n) dan Riccati solusi khusus. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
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
  <p>Di sini pemaksa eksponensial dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Contoh kasus") dan subbab berikutnya ("Menyimpulkan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Contoh kasus" sebagai bekal masuk; tanpa bekal itu, memeriksa hasil kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Menyimpulkan", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Persamaan Diferensial ditopang oleh pakem Bessel, Legendre (Rodrigues), Hermite, Laguerre, dan Chebyshev; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil memeriksa hasil sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada memeriksa hasil rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam pemaksa eksponensial. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem Bernoulli substitusi v = y^(1-n) dan Riccati solusi khusus, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>C. Menyimpulkan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menyimpulkan secara tepat dalam rangkaian pemaksa eksponensial. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil menyimpulkan dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok menyimpulkan dalam pemaksa eksponensial</li>
    <li>Kerangka: Laplace pergeseran e pangkat as, fungsi tangga, dan delta Dirac; dimensi hitung terkait: Poincare-Bendixson bidang dua dan bifurkasi Hopf saddle-node</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti menyimpulkan sebagaimana dirumuskan pakem cabang Persamaan Diferensial: kriteria Hurwitz bagian real negatif dan Lyapunov V dot negatif. Unsur istilah yang menyusunnya (menyimpulkan) diurai lebih dulu, sebab kekeliruan pada pemaksa eksponensial umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur menyimpulkan diringkas oleh pakem cabang berikut: Wronskian dan identitas Abel, variasi parameter, reduksi orde. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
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
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pemaksa eksponensial. Ruang subbab sebelumnya ("Memeriksa hasil") dan subbab berikutnya ("Mencatat hasil") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Memeriksa hasil" sebagai bekal masuk; tanpa bekal itu, menyimpulkan kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Mencatat hasil", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Persamaan Diferensial ditopang oleh pakem Poincare-Bendixson bidang dua dan bifurkasi Hopf saddle-node; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil menyimpulkan sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>D. Mencatat hasil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu mencatat hasil secara tepat dalam rangkaian pemaksa eksponensial. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil mencatat hasil dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mencatat hasil dalam pemaksa eksponensial</li>
    <li>Kerangka: matriks fundamental exp(At) dan Jordan memberi t e lambda t; kerangka kerja terkait: Poincare-Bendixson bidang dua dan bifurkasi Hopf saddle-node</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti mencatat hasil sebagaimana dirumuskan pakem cabang Persamaan Diferensial: Bessel, Legendre (Rodrigues), Hermite, Laguerre, dan Chebyshev. Pembaca dikenalkan pada kosakata pokoknya — mencatat hasil — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di pemaksa eksponensial, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur mencatat hasil diringkas oleh pakem cabang berikut: Poincare-Bendixson bidang dua dan bifurkasi Hopf saddle-node. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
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
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pemaksa eksponensial. Ruang subbab sebelumnya ("Menyimpulkan") dan subbab berikutnya ("Latihan menebak solusi khusus") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Menyimpulkan" sebagai bekal masuk; tanpa bekal itu, mencatat hasil kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Latihan menebak solusi khusus", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Persamaan Diferensial ditopang oleh pakem PDP parabolik-eliptik-hiperbolik, d'Alembert, dan prinsip maksimum; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil mencatat hasil sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>E. Latihan menebak solusi khusus</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan latihan menebak solusi khusus secara tepat dalam rangkaian pemaksa eksponensial. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil latihan menebak solusi khusus dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok latihan menebak solusi khusus dalam pemaksa eksponensial</li>
    <li>Kerangka: kriteria Hurwitz bagian real negatif dan Lyapunov V dot negatif; dimensi hitung terkait: PDP parabolik-eliptik-hiperbolik, d'Alembert, dan prinsip maksimum</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah latihan menebak solusi khusus, dibaca persis dalam pakem cabang Persamaan Diferensial: Bernoulli substitusi v = y^(1-n) dan Riccati solusi khusus. Istilah penyusunnya — latihan menebak solusi khusus — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam pemaksa eksponensial. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: PDP parabolik-eliptik-hiperbolik, d'Alembert, dan prinsip maksimum. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks latihan menebak solusi khusus.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada latihan menebak solusi khusus, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang pemaksa eksponensial yang memuat latihan menebak solusi khusus: diketahui dan ditanyakan ditulis lebih dulu, pakem Picard-Lindelöf: Lipschitz menjamin keunikan garis fase stabil diterapkan pada latihan menebak solusi khusus baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada latihan menebak solusi khusus diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada latihan menebak solusi khusus, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pemaksa eksponensial. Ruang subbab sebelumnya ("Mencatat hasil") dan subbab berikutnya ("Memeriksa kasus resonansi") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mencatat hasil" sebagai bekal masuk; tanpa bekal itu, latihan menebak solusi khusus kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Memeriksa kasus resonansi", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Persamaan Diferensial, pokok ini bertumpu pada pakem Bessel, Legendre (Rodrigues), Hermite, Laguerre, dan Chebyshev dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>F. Memeriksa kasus resonansi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu memeriksa kasus resonansi secara tepat dalam rangkaian pemaksa eksponensial. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok memeriksa kasus resonansi tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok memeriksa kasus resonansi dalam pemaksa eksponensial</li>
    <li>Kerangka: Poincare-Bendixson bidang dua dan bifurkasi Hopf saddle-node; kerangka kerja terkait: PDP parabolik-eliptik-hiperbolik, d'Alembert, dan prinsip maksimum</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: memeriksa kasus resonansi dipahami mengikuti pakem cabang Persamaan Diferensial — matriks fundamental exp(At) dan Jordan memberi t e lambda t. Istilah penyusunnya — memeriksa kasus resonansi — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam pemaksa eksponensial. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada memeriksa kasus resonansi bertumpu pada pakem cabang ini: Cauchy-Euler coba x^m dan koefisien tak tentu kali x^ pangkat s. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal memeriksa kasus resonansi dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi pemaksa eksponensial diambil kasus yang memuat memeriksa kasus resonansi, lalu memeriksa kasus resonansi dikerjakan mengikuti pakem kriteria Hurwitz bagian real negatif dan Lyapunov V dot negatif sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data memeriksa kasus resonansi dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga memeriksa kasus resonansi harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pemaksa eksponensial. Ruang subbab sebelumnya ("Latihan menebak solusi khusus") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Latihan menebak solusi khusus" sebagai bekal masuk; tanpa bekal itu, memeriksa kasus resonansi kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal pemaksa eksponensial untuk dipakai pada bab berikutnya, "Pemaksa sinus dan kosinus". Dalam susunan cabang Persamaan Diferensial, subbab ini menempati simpul yang menghubungkan pemaksa eksponensial dengan pakem Frobenius: selisih bulat memunculkan suku logaritma; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada memeriksa kasus resonansi, kekeliruan khas pembaca adalah tertukar antara memeriksa kasus resonansi dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 5: Pemaksa sinus dan kosinus</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Persamaan Tak Homogen: Resonansi, Frekuensi Kritis, dan Solusi Khusus" (Bidang Matematika, cabang Persamaan Diferensial, kelompok 02. Persamaan Linier Orde Tinggi dan Metode Solusinya). Isi bab bergerak melalui contoh kasus; Memeriksa hasil; Menyimpulkan; Mencatat hasil. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan pemaksa sinus dan kosinus sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Contoh kasus</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan contoh kasus secara tepat dalam rangkaian pemaksa sinus dan kosinus. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil contoh kasus dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok contoh kasus dalam pemaksa sinus dan kosinus</li>
    <li>Kerangka: PDP parabolik-eliptik-hiperbolik, d'Alembert, dan prinsip maksimum; dimensi hitung terkait: PDP parabolik-eliptik-hiperbolik, d'Alembert, dan prinsip maksimum</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah contoh kasus, dibaca persis dalam pakem cabang Persamaan Diferensial: matriks fundamental exp(At) dan Jordan memberi t e lambda t. Istilah penyusunnya — contoh kasus — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam pemaksa sinus dan kosinus. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: Wronskian dan identitas Abel, variasi parameter, reduksi orde. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks contoh kasus.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada contoh kasus, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang pemaksa sinus dan kosinus yang memuat contoh kasus: diketahui dan ditanyakan ditulis lebih dulu, pakem Bernoulli substitusi v = y^(1-n) dan Riccati solusi khusus diterapkan pada contoh kasus baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada contoh kasus diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada contoh kasus, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini pemaksa sinus dan kosinus dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Memeriksa hasil") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, contoh kasus meletakkan bekal bagi seluruh rangkaian pemaksa sinus dan kosinus. Ke depan, hasilnya diteruskan ke "Memeriksa hasil", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Persamaan Diferensial, pokok ini bertumpu pada pakem Frobenius: selisih bulat memunculkan suku logaritma dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>B. Memeriksa hasil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu memeriksa hasil secara tepat dalam rangkaian pemaksa sinus dan kosinus. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai memeriksa hasil — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok memeriksa hasil dalam pemaksa sinus dan kosinus</li>
    <li>Kerangka: persamaan eksak turunan parsial M terhadap y = N terhadap x; kerangka kerja terkait: persamaan eksak turunan parsial M terhadap y = N terhadap x</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah memeriksa hasil, dibaca persis dalam pakem cabang Persamaan Diferensial: Frobenius: selisih bulat memunculkan suku logaritma. Unsur istilah yang menyusunnya (memeriksa hasil) diurai lebih dulu, sebab kekeliruan pada pemaksa sinus dan kosinus umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: Poincare-Bendixson bidang dua dan bifurkasi Hopf saddle-node. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks memeriksa hasil.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada memeriksa hasil, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang pemaksa sinus dan kosinus yang memuat memeriksa hasil: diketahui dan ditanyakan ditulis lebih dulu, pakem persamaan eksak turunan parsial M terhadap y = N terhadap x diterapkan pada memeriksa hasil baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada memeriksa hasil diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada memeriksa hasil, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pemaksa sinus dan kosinus. Ruang subbab sebelumnya ("Contoh kasus") dan subbab berikutnya ("Menyimpulkan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Contoh kasus" sebagai bekal masuk; tanpa bekal itu, memeriksa hasil kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Menyimpulkan", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Persamaan Diferensial, pokok ini bertumpu pada pakem Cauchy-Euler coba x^m dan koefisien tak tentu kali x^ pangkat s dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>C. Menyimpulkan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menyimpulkan secara tepat dalam rangkaian pemaksa sinus dan kosinus. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil menyimpulkan dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok menyimpulkan dalam pemaksa sinus dan kosinus</li>
    <li>Kerangka: Bernoulli substitusi v = y^(1-n) dan Riccati solusi khusus; dimensi hitung terkait: persamaan eksak turunan parsial M terhadap y = N terhadap x</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah menyimpulkan, dibaca persis dalam pakem cabang Persamaan Diferensial: matriks fundamental exp(At) dan Jordan memberi t e lambda t. Unsur istilah yang menyusunnya (menyimpulkan) diurai lebih dulu, sebab kekeliruan pada pemaksa sinus dan kosinus umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: Laplace pergeseran e pangkat as, fungsi tangga, dan delta Dirac. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks menyimpulkan.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada menyimpulkan, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang pemaksa sinus dan kosinus yang memuat menyimpulkan: diketahui dan ditanyakan ditulis lebih dulu, pakem Bernoulli substitusi v = y^(1-n) dan Riccati solusi khusus diterapkan pada menyimpulkan baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada menyimpulkan diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada menyimpulkan, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini pemaksa sinus dan kosinus dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Memeriksa hasil") dan subbab berikutnya ("Mencatat hasil") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Memeriksa hasil" sebagai bekal masuk; tanpa bekal itu, menyimpulkan kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Mencatat hasil", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Persamaan Diferensial, pokok ini bertumpu pada pakem persamaan eksak turunan parsial M terhadap y = N terhadap x dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>D. Mencatat hasil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu mencatat hasil secara tepat dalam rangkaian pemaksa sinus dan kosinus. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok mencatat hasil tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mencatat hasil dalam pemaksa sinus dan kosinus</li>
    <li>Kerangka: Picard-Lindelöf: Lipschitz menjamin keunikan garis fase stabil; kerangka kerja terkait: persamaan eksak turunan parsial M terhadap y = N terhadap x</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: mencatat hasil dipahami mengikuti pakem cabang Persamaan Diferensial — Laplace pergeseran e pangkat as, fungsi tangga, dan delta Dirac. Istilah penyusunnya — mencatat hasil — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam pemaksa sinus dan kosinus. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada mencatat hasil bertumpu pada pakem cabang ini: Cauchy-Euler coba x^m dan koefisien tak tentu kali x^ pangkat s. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal mencatat hasil dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi pemaksa sinus dan kosinus diambil kasus yang memuat mencatat hasil, lalu mencatat hasil dikerjakan mengikuti pakem persamaan eksak turunan parsial M terhadap y = N terhadap x sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data mencatat hasil dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga mencatat hasil harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pemaksa sinus dan kosinus. Ruang subbab sebelumnya ("Menyimpulkan") dan subbab berikutnya ("Memeriksa kasus resonansi") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Menyimpulkan" sebagai bekal masuk; tanpa bekal itu, mencatat hasil kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Memeriksa kasus resonansi", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Persamaan Diferensial, subbab ini menempati simpul yang menghubungkan pemaksa sinus dan kosinus dengan pakem Bessel, Legendre (Rodrigues), Hermite, Laguerre, dan Chebyshev; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada mencatat hasil, kekeliruan khas pembaca adalah tertukar antara mencatat hasil dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>E. Memeriksa kasus resonansi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu memeriksa kasus resonansi secara tepat dalam rangkaian pemaksa sinus dan kosinus. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil memeriksa kasus resonansi dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok memeriksa kasus resonansi dalam pemaksa sinus dan kosinus</li>
    <li>Kerangka: Wronskian dan identitas Abel, variasi parameter, reduksi orde; dimensi hitung terkait: Bernoulli substitusi v = y^(1-n) dan Riccati solusi khusus</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: memeriksa kasus resonansi dipahami mengikuti pakem cabang Persamaan Diferensial — kriteria Hurwitz bagian real negatif dan Lyapunov V dot negatif. Pembaca dikenalkan pada kosakata pokoknya — memeriksa kasus resonansi — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di pemaksa sinus dan kosinus, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada memeriksa kasus resonansi bertumpu pada pakem cabang ini: Bernoulli substitusi v = y^(1-n) dan Riccati solusi khusus. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal memeriksa kasus resonansi dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi pemaksa sinus dan kosinus diambil kasus yang memuat memeriksa kasus resonansi, lalu memeriksa kasus resonansi dikerjakan mengikuti pakem Frobenius: selisih bulat memunculkan suku logaritma sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data memeriksa kasus resonansi dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga memeriksa kasus resonansi harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pemaksa sinus dan kosinus. Ruang subbab sebelumnya ("Mencatat hasil") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mencatat hasil" sebagai bekal masuk; tanpa bekal itu, memeriksa kasus resonansi kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal pemaksa sinus dan kosinus untuk dipakai pada bab berikutnya, "Pemaksa gabungan". Dalam susunan cabang Persamaan Diferensial, subbab ini menempati simpul yang menghubungkan pemaksa sinus dan kosinus dengan pakem Laplace pergeseran e pangkat as, fungsi tangga, dan delta Dirac; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada memeriksa kasus resonansi, kekeliruan khas pembaca adalah tertukar antara memeriksa kasus resonansi dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 6: Pemaksa gabungan</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Persamaan Tak Homogen: Resonansi, Frekuensi Kritis, dan Solusi Khusus" (Bidang Matematika, cabang Persamaan Diferensial, kelompok 02. Persamaan Linier Orde Tinggi dan Metode Solusinya). Isi bab bergerak melalui contoh kasus; Memeriksa hasil; Menyimpulkan; Mencatat hasil. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan pemaksa gabungan sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Contoh kasus</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan contoh kasus secara tepat dalam rangkaian pemaksa gabungan. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil contoh kasus dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok contoh kasus dalam pemaksa gabungan</li>
    <li>Kerangka: Cauchy-Euler coba x^m dan koefisien tak tentu kali x^ pangkat s; dimensi hitung terkait: Bernoulli substitusi v = y^(1-n) dan Riccati solusi khusus</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti contoh kasus sebagaimana dirumuskan pakem cabang Persamaan Diferensial: Poincare-Bendixson bidang dua dan bifurkasi Hopf saddle-node. Pembaca dikenalkan pada kosakata pokoknya — contoh kasus — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di pemaksa gabungan, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur contoh kasus diringkas oleh pakem cabang berikut: matriks fundamental exp(At) dan Jordan memberi t e lambda t. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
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
  <p>Di sini pemaksa gabungan dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Memeriksa hasil") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, contoh kasus meletakkan bekal bagi seluruh rangkaian pemaksa gabungan. Ke depan, hasilnya diteruskan ke "Memeriksa hasil", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Persamaan Diferensial ditopang oleh pakem Frobenius: selisih bulat memunculkan suku logaritma; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil contoh kasus sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>B. Memeriksa hasil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu memeriksa hasil secara tepat dalam rangkaian pemaksa gabungan. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok memeriksa hasil tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok memeriksa hasil dalam pemaksa gabungan</li>
    <li>Kerangka: Frobenius: selisih bulat memunculkan suku logaritma; kerangka kerja terkait: Bernoulli substitusi v = y^(1-n) dan Riccati solusi khusus</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah memeriksa hasil, dibaca persis dalam pakem cabang Persamaan Diferensial: Frobenius: selisih bulat memunculkan suku logaritma. Unsur istilah yang menyusunnya (memeriksa hasil) diurai lebih dulu, sebab kekeliruan pada pemaksa gabungan umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: Poincare-Bendixson bidang dua dan bifurkasi Hopf saddle-node. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks memeriksa hasil.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada memeriksa hasil, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang pemaksa gabungan yang memuat memeriksa hasil: diketahui dan ditanyakan ditulis lebih dulu, pakem Picard-Lindelöf: Lipschitz menjamin keunikan garis fase stabil diterapkan pada memeriksa hasil baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada memeriksa hasil diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada memeriksa hasil, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pemaksa gabungan. Ruang subbab sebelumnya ("Contoh kasus") dan subbab berikutnya ("Menyimpulkan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Contoh kasus" sebagai bekal masuk; tanpa bekal itu, memeriksa hasil kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Menyimpulkan", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Persamaan Diferensial, pokok ini bertumpu pada pakem persamaan eksak turunan parsial M terhadap y = N terhadap x dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>C. Menyimpulkan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menyimpulkan secara tepat dalam rangkaian pemaksa gabungan. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok menyimpulkan tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok menyimpulkan dalam pemaksa gabungan</li>
    <li>Kerangka: Bessel, Legendre (Rodrigues), Hermite, Laguerre, dan Chebyshev; dimensi hitung terkait: Picard-Lindelöf: Lipschitz menjamin keunikan garis fase stabil</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: menyimpulkan dipahami mengikuti pakem cabang Persamaan Diferensial — Bernoulli substitusi v = y^(1-n) dan Riccati solusi khusus. Istilah penyusunnya — menyimpulkan — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam pemaksa gabungan. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada menyimpulkan bertumpu pada pakem cabang ini: Poincare-Bendixson bidang dua dan bifurkasi Hopf saddle-node. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal menyimpulkan dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi pemaksa gabungan diambil kasus yang memuat menyimpulkan, lalu menyimpulkan dikerjakan mengikuti pakem kriteria Hurwitz bagian real negatif dan Lyapunov V dot negatif sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data menyimpulkan dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga menyimpulkan harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini pemaksa gabungan dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Memeriksa hasil") dan subbab berikutnya ("Mencatat hasil") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Memeriksa hasil" sebagai bekal masuk; tanpa bekal itu, menyimpulkan kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Mencatat hasil", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Persamaan Diferensial, subbab ini menempati simpul yang menghubungkan pemaksa gabungan dengan pakem matriks fundamental exp(At) dan Jordan memberi t e lambda t; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>D. Mencatat hasil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu mencatat hasil secara tepat dalam rangkaian pemaksa gabungan. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok mencatat hasil tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mencatat hasil dalam pemaksa gabungan</li>
    <li>Kerangka: Laplace pergeseran e pangkat as, fungsi tangga, dan delta Dirac; kerangka kerja terkait: Picard-Lindelöf: Lipschitz menjamin keunikan garis fase stabil</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti mencatat hasil sebagaimana dirumuskan pakem cabang Persamaan Diferensial: matriks fundamental exp(At) dan Jordan memberi t e lambda t. Pembaca dikenalkan pada kosakata pokoknya — mencatat hasil — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di pemaksa gabungan, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur mencatat hasil diringkas oleh pakem cabang berikut: Frobenius: selisih bulat memunculkan suku logaritma. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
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
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pemaksa gabungan. Ruang subbab sebelumnya ("Menyimpulkan") dan subbab berikutnya ("Latihan menebak solusi khusus") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Menyimpulkan" sebagai bekal masuk; tanpa bekal itu, mencatat hasil kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Latihan menebak solusi khusus", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Persamaan Diferensial ditopang oleh pakem Cauchy-Euler coba x^m dan koefisien tak tentu kali x^ pangkat s; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil mencatat hasil sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>E. Latihan menebak solusi khusus</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan latihan menebak solusi khusus secara tepat dalam rangkaian pemaksa gabungan. Pada akhir subbab, pembaca sanggup membedakan latihan menebak solusi khusus dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam pemaksa gabungan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok latihan menebak solusi khusus dalam pemaksa gabungan</li>
    <li>Kerangka: matriks fundamental exp(At) dan Jordan memberi t e lambda t; dimensi hitung terkait: Picard-Lindelöf: Lipschitz menjamin keunikan garis fase stabil</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah latihan menebak solusi khusus, dibaca persis dalam pakem cabang Persamaan Diferensial: Bernoulli substitusi v = y^(1-n) dan Riccati solusi khusus. Unsur istilah yang menyusunnya (latihan menebak solusi khusus) diurai lebih dulu, sebab kekeliruan pada pemaksa gabungan umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: Cauchy-Euler coba x^m dan koefisien tak tentu kali x^ pangkat s. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks latihan menebak solusi khusus.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada latihan menebak solusi khusus, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang pemaksa gabungan yang memuat latihan menebak solusi khusus: diketahui dan ditanyakan ditulis lebih dulu, pakem Poincare-Bendixson bidang dua dan bifurkasi Hopf saddle-node diterapkan pada latihan menebak solusi khusus baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada latihan menebak solusi khusus diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada latihan menebak solusi khusus, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pemaksa gabungan. Ruang subbab sebelumnya ("Mencatat hasil") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mencatat hasil" sebagai bekal masuk; tanpa bekal itu, latihan menebak solusi khusus kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal pemaksa gabungan untuk dipakai pada bab berikutnya, "Resonansi saat pemaksa sejenis homogen". Pada peta cabang Persamaan Diferensial, pokok ini bertumpu pada pakem Picard-Lindelöf: Lipschitz menjamin keunikan garis fase stabil dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada latihan menebak solusi khusus ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (Cauchy-Euler coba x^m dan koefisien tak tentu kali x^ pangkat s); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

</details>

<details>
<summary><h2>Bab 7: Resonansi saat pemaksa sejenis homogen</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Persamaan Tak Homogen: Resonansi, Frekuensi Kritis, dan Solusi Khusus" (Bidang Matematika, cabang Persamaan Diferensial, kelompok 02. Persamaan Linier Orde Tinggi dan Metode Solusinya). Isi bab bergerak melalui mengalikan dengan peubah bebas; Contoh kasus; Memeriksa hasil; Menyimpulkan. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan resonansi saat pemaksa sejenis homogen sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Mengalikan dengan peubah bebas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu mengalikan dengan peubah bebas secara tepat dalam rangkaian resonansi saat pemaksa sejenis homogen. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil mengalikan dengan peubah bebas dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mengalikan dengan peubah bebas dalam resonansi saat pemaksa sejenis homogen</li>
    <li>Kerangka: kriteria Hurwitz bagian real negatif dan Lyapunov V dot negatif; dimensi hitung terkait: Wronskian dan identitas Abel, variasi parameter, reduksi orde</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti mengalikan dengan peubah bebas sebagaimana dirumuskan pakem cabang Persamaan Diferensial: Cauchy-Euler coba x^m dan koefisien tak tentu kali x^ pangkat s. Istilah penyusunnya — mengalikan dengan peubah bebas — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam resonansi saat pemaksa sejenis homogen. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur mengalikan dengan peubah bebas diringkas oleh pakem cabang berikut: persamaan eksak turunan parsial M terhadap y = N terhadap x. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi mengalikan dengan peubah bebas pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus mengalikan dengan peubah bebas dari awal sampai akhir: rumusan soal, penerapan pakem Frobenius: selisih bulat memunculkan suku logaritma pada mengalikan dengan peubah bebas, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data mengalikan dengan peubah bebas yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang mengalikan dengan peubah bebas dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam resonansi saat pemaksa sejenis homogen. Ruang subbab berikutnya ("Contoh kasus") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, mengalikan dengan peubah bebas meletakkan bekal bagi seluruh rangkaian resonansi saat pemaksa sejenis homogen. Ke depan, hasilnya diteruskan ke "Contoh kasus", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Persamaan Diferensial ditopang oleh pakem matriks fundamental exp(At) dan Jordan memberi t e lambda t; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil mengalikan dengan peubah bebas sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada mengalikan dengan peubah bebas rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam resonansi saat pemaksa sejenis homogen. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem persamaan eksak turunan parsial M terhadap y = N terhadap x, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>B. Contoh kasus</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan contoh kasus secara tepat dalam rangkaian resonansi saat pemaksa sejenis homogen. Pada akhir subbab, pembaca sanggup membedakan contoh kasus dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam resonansi saat pemaksa sejenis homogen.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok contoh kasus dalam resonansi saat pemaksa sejenis homogen</li>
    <li>Kerangka: Poincare-Bendixson bidang dua dan bifurkasi Hopf saddle-node; kerangka kerja terkait: Wronskian dan identitas Abel, variasi parameter, reduksi orde</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah contoh kasus, dibaca persis dalam pakem cabang Persamaan Diferensial: PDP parabolik-eliptik-hiperbolik, d'Alembert, dan prinsip maksimum. Istilah penyusunnya — contoh kasus — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam resonansi saat pemaksa sejenis homogen. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: Laplace pergeseran e pangkat as, fungsi tangga, dan delta Dirac. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks contoh kasus.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada contoh kasus, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang resonansi saat pemaksa sejenis homogen yang memuat contoh kasus: diketahui dan ditanyakan ditulis lebih dulu, pakem Bernoulli substitusi v = y^(1-n) dan Riccati solusi khusus diterapkan pada contoh kasus baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada contoh kasus diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada contoh kasus, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam resonansi saat pemaksa sejenis homogen. Ruang subbab sebelumnya ("Mengalikan dengan peubah bebas") dan subbab berikutnya ("Memeriksa hasil") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mengalikan dengan peubah bebas" sebagai bekal masuk; tanpa bekal itu, contoh kasus kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Memeriksa hasil", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Persamaan Diferensial, pokok ini bertumpu pada pakem Wronskian dan identitas Abel, variasi parameter, reduksi orde dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>C. Memeriksa hasil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu memeriksa hasil secara tepat dalam rangkaian resonansi saat pemaksa sejenis homogen. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai memeriksa hasil — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok memeriksa hasil dalam resonansi saat pemaksa sejenis homogen</li>
    <li>Kerangka: PDP parabolik-eliptik-hiperbolik, d'Alembert, dan prinsip maksimum; dimensi hitung terkait: Wronskian dan identitas Abel, variasi parameter, reduksi orde</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: memeriksa hasil dipahami mengikuti pakem cabang Persamaan Diferensial — Bernoulli substitusi v = y^(1-n) dan Riccati solusi khusus. Unsur istilah yang menyusunnya (memeriksa hasil) diurai lebih dulu, sebab kekeliruan pada resonansi saat pemaksa sejenis homogen umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada memeriksa hasil bertumpu pada pakem cabang ini: PDP parabolik-eliptik-hiperbolik, d'Alembert, dan prinsip maksimum. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal memeriksa hasil dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi resonansi saat pemaksa sejenis homogen diambil kasus yang memuat memeriksa hasil, lalu memeriksa hasil dikerjakan mengikuti pakem kriteria Hurwitz bagian real negatif dan Lyapunov V dot negatif sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data memeriksa hasil dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga memeriksa hasil harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini resonansi saat pemaksa sejenis homogen dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Contoh kasus") dan subbab berikutnya ("Menyimpulkan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Contoh kasus" sebagai bekal masuk; tanpa bekal itu, memeriksa hasil kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Menyimpulkan", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Persamaan Diferensial, subbab ini menempati simpul yang menghubungkan resonansi saat pemaksa sejenis homogen dengan pakem Bessel, Legendre (Rodrigues), Hermite, Laguerre, dan Chebyshev; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>D. Menyimpulkan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menyimpulkan secara tepat dalam rangkaian resonansi saat pemaksa sejenis homogen. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil menyimpulkan dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok menyimpulkan dalam resonansi saat pemaksa sejenis homogen</li>
    <li>Kerangka: persamaan eksak turunan parsial M terhadap y = N terhadap x; kerangka kerja terkait: Cauchy-Euler coba x^m dan koefisien tak tentu kali x^ pangkat s</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti menyimpulkan sebagaimana dirumuskan pakem cabang Persamaan Diferensial: Bessel, Legendre (Rodrigues), Hermite, Laguerre, dan Chebyshev. Pembaca dikenalkan pada kosakata pokoknya — menyimpulkan — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di resonansi saat pemaksa sejenis homogen, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur menyimpulkan diringkas oleh pakem cabang berikut: Wronskian dan identitas Abel, variasi parameter, reduksi orde. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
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
  <p>Subbab ini hanya membahas pokok pada judulnya dalam resonansi saat pemaksa sejenis homogen. Ruang subbab sebelumnya ("Memeriksa hasil") dan subbab berikutnya ("Latihan menebak solusi khusus") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Memeriksa hasil" sebagai bekal masuk; tanpa bekal itu, menyimpulkan kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Latihan menebak solusi khusus", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Persamaan Diferensial ditopang oleh pakem Poincare-Bendixson bidang dua dan bifurkasi Hopf saddle-node; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil menyimpulkan sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>E. Latihan menebak solusi khusus</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan latihan menebak solusi khusus secara tepat dalam rangkaian resonansi saat pemaksa sejenis homogen. Pada akhir subbab, pembaca sanggup membedakan latihan menebak solusi khusus dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam resonansi saat pemaksa sejenis homogen.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok latihan menebak solusi khusus dalam resonansi saat pemaksa sejenis homogen</li>
    <li>Kerangka: Bernoulli substitusi v = y^(1-n) dan Riccati solusi khusus; dimensi hitung terkait: Cauchy-Euler coba x^m dan koefisien tak tentu kali x^ pangkat s</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: latihan menebak solusi khusus dipahami mengikuti pakem cabang Persamaan Diferensial — Bernoulli substitusi v = y^(1-n) dan Riccati solusi khusus. Unsur istilah yang menyusunnya (latihan menebak solusi khusus) diurai lebih dulu, sebab kekeliruan pada resonansi saat pemaksa sejenis homogen umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada latihan menebak solusi khusus bertumpu pada pakem cabang ini: matriks fundamental exp(At) dan Jordan memberi t e lambda t. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal latihan menebak solusi khusus dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi resonansi saat pemaksa sejenis homogen diambil kasus yang memuat latihan menebak solusi khusus, lalu latihan menebak solusi khusus dikerjakan mengikuti pakem Wronskian dan identitas Abel, variasi parameter, reduksi orde sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data latihan menebak solusi khusus dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga latihan menebak solusi khusus harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini resonansi saat pemaksa sejenis homogen dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Menyimpulkan") dan subbab berikutnya ("Memeriksa kasus resonansi") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Menyimpulkan" sebagai bekal masuk; tanpa bekal itu, latihan menebak solusi khusus kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Memeriksa kasus resonansi", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Persamaan Diferensial, subbab ini menempati simpul yang menghubungkan resonansi saat pemaksa sejenis homogen dengan pakem PDP parabolik-eliptik-hiperbolik, d'Alembert, dan prinsip maksimum; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>F. Memeriksa kasus resonansi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu memeriksa kasus resonansi secara tepat dalam rangkaian resonansi saat pemaksa sejenis homogen. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok memeriksa kasus resonansi tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok memeriksa kasus resonansi dalam resonansi saat pemaksa sejenis homogen</li>
    <li>Kerangka: Picard-Lindelöf: Lipschitz menjamin keunikan garis fase stabil; kerangka kerja terkait: Cauchy-Euler coba x^m dan koefisien tak tentu kali x^ pangkat s</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti memeriksa kasus resonansi sebagaimana dirumuskan pakem cabang Persamaan Diferensial: Cauchy-Euler coba x^m dan koefisien tak tentu kali x^ pangkat s. Unsur istilah yang menyusunnya (memeriksa kasus resonansi) diurai lebih dulu, sebab kekeliruan pada resonansi saat pemaksa sejenis homogen umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur memeriksa kasus resonansi diringkas oleh pakem cabang berikut: kriteria Hurwitz bagian real negatif dan Lyapunov V dot negatif. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi memeriksa kasus resonansi pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus memeriksa kasus resonansi dari awal sampai akhir: rumusan soal, penerapan pakem Frobenius: selisih bulat memunculkan suku logaritma pada memeriksa kasus resonansi, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data memeriksa kasus resonansi yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang memeriksa kasus resonansi dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam resonansi saat pemaksa sejenis homogen. Ruang subbab sebelumnya ("Latihan menebak solusi khusus") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Latihan menebak solusi khusus" sebagai bekal masuk; tanpa bekal itu, memeriksa kasus resonansi kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal resonansi saat pemaksa sejenis homogen untuk dipakai pada bab berikutnya, "Resonansi orde tinggi". Kedudukan subbab ini pada cabang Persamaan Diferensial ditopang oleh pakem Poincare-Bendixson bidang dua dan bifurkasi Hopf saddle-node; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil memeriksa kasus resonansi sebagai bahan mentahnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 8: Resonansi orde tinggi</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Persamaan Tak Homogen: Resonansi, Frekuensi Kritis, dan Solusi Khusus" (Bidang Matematika, cabang Persamaan Diferensial, kelompok 02. Persamaan Linier Orde Tinggi dan Metode Solusinya). Isi bab bergerak melalui contoh kasus; Memeriksa hasil; Menyimpulkan; Mencatat hasil. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan resonansi orde tinggi sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Contoh kasus</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan contoh kasus secara tepat dalam rangkaian resonansi orde tinggi. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok contoh kasus tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok contoh kasus dalam resonansi orde tinggi</li>
    <li>Kerangka: Wronskian dan identitas Abel, variasi parameter, reduksi orde; dimensi hitung terkait: Frobenius: selisih bulat memunculkan suku logaritma</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah contoh kasus, dibaca persis dalam pakem cabang Persamaan Diferensial: Wronskian dan identitas Abel, variasi parameter, reduksi orde. Pembaca dikenalkan pada kosakata pokoknya — contoh kasus — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di resonansi orde tinggi, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: persamaan eksak turunan parsial M terhadap y = N terhadap x. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks contoh kasus.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada contoh kasus, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang resonansi orde tinggi yang memuat contoh kasus: diketahui dan ditanyakan ditulis lebih dulu, pakem matriks fundamental exp(At) dan Jordan memberi t e lambda t diterapkan pada contoh kasus baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada contoh kasus diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada contoh kasus, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam resonansi orde tinggi. Ruang subbab berikutnya ("Memeriksa hasil") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, contoh kasus meletakkan bekal bagi seluruh rangkaian resonansi orde tinggi. Ke depan, hasilnya diteruskan ke "Memeriksa hasil", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Persamaan Diferensial, pokok ini bertumpu pada pakem Frobenius: selisih bulat memunculkan suku logaritma dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada contoh kasus ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (persamaan eksak turunan parsial M terhadap y = N terhadap x); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>B. Memeriksa hasil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu memeriksa hasil secara tepat dalam rangkaian resonansi orde tinggi. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai memeriksa hasil — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok memeriksa hasil dalam resonansi orde tinggi</li>
    <li>Kerangka: Cauchy-Euler coba x^m dan koefisien tak tentu kali x^ pangkat s; kerangka kerja terkait: Frobenius: selisih bulat memunculkan suku logaritma</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: memeriksa hasil dipahami mengikuti pakem cabang Persamaan Diferensial — Wronskian dan identitas Abel, variasi parameter, reduksi orde. Unsur istilah yang menyusunnya (memeriksa hasil) diurai lebih dulu, sebab kekeliruan pada resonansi orde tinggi umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada memeriksa hasil bertumpu pada pakem cabang ini: Bessel, Legendre (Rodrigues), Hermite, Laguerre, dan Chebyshev. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal memeriksa hasil dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi resonansi orde tinggi diambil kasus yang memuat memeriksa hasil, lalu memeriksa hasil dikerjakan mengikuti pakem Cauchy-Euler coba x^m dan koefisien tak tentu kali x^ pangkat s sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data memeriksa hasil dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga memeriksa hasil harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini resonansi orde tinggi dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Contoh kasus") dan subbab berikutnya ("Menyimpulkan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Contoh kasus" sebagai bekal masuk; tanpa bekal itu, memeriksa hasil kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Menyimpulkan", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Persamaan Diferensial, subbab ini menempati simpul yang menghubungkan resonansi orde tinggi dengan pakem matriks fundamental exp(At) dan Jordan memberi t e lambda t; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>C. Menyimpulkan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menyimpulkan secara tepat dalam rangkaian resonansi orde tinggi. Pada akhir subbab, pembaca sanggup membedakan menyimpulkan dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam resonansi orde tinggi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok menyimpulkan dalam resonansi orde tinggi</li>
    <li>Kerangka: Frobenius: selisih bulat memunculkan suku logaritma; dimensi hitung terkait: Frobenius: selisih bulat memunculkan suku logaritma</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah menyimpulkan, dibaca persis dalam pakem cabang Persamaan Diferensial: Wronskian dan identitas Abel, variasi parameter, reduksi orde. Pembaca dikenalkan pada kosakata pokoknya — menyimpulkan — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di resonansi orde tinggi, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: Bessel, Legendre (Rodrigues), Hermite, Laguerre, dan Chebyshev. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks menyimpulkan.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada menyimpulkan, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang resonansi orde tinggi yang memuat menyimpulkan: diketahui dan ditanyakan ditulis lebih dulu, pakem matriks fundamental exp(At) dan Jordan memberi t e lambda t diterapkan pada menyimpulkan baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada menyimpulkan diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada menyimpulkan, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam resonansi orde tinggi. Ruang subbab sebelumnya ("Memeriksa hasil") dan subbab berikutnya ("Mencatat hasil") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Memeriksa hasil" sebagai bekal masuk; tanpa bekal itu, menyimpulkan kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Mencatat hasil", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Persamaan Diferensial, pokok ini bertumpu pada pakem Bernoulli substitusi v = y^(1-n) dan Riccati solusi khusus dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>D. Mencatat hasil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu mencatat hasil secara tepat dalam rangkaian resonansi orde tinggi. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok mencatat hasil tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mencatat hasil dalam resonansi orde tinggi</li>
    <li>Kerangka: Bessel, Legendre (Rodrigues), Hermite, Laguerre, dan Chebyshev; kerangka kerja terkait: Bessel, Legendre (Rodrigues), Hermite, Laguerre, dan Chebyshev</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti mencatat hasil sebagaimana dirumuskan pakem cabang Persamaan Diferensial: Wronskian dan identitas Abel, variasi parameter, reduksi orde. Unsur istilah yang menyusunnya (mencatat hasil) diurai lebih dulu, sebab kekeliruan pada resonansi orde tinggi umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur mencatat hasil diringkas oleh pakem cabang berikut: persamaan eksak turunan parsial M terhadap y = N terhadap x. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi mencatat hasil pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus mencatat hasil dari awal sampai akhir: rumusan soal, penerapan pakem Frobenius: selisih bulat memunculkan suku logaritma pada mencatat hasil, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data mencatat hasil yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang mencatat hasil dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini resonansi orde tinggi dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Menyimpulkan") dan subbab berikutnya ("Memeriksa kasus resonansi") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Menyimpulkan" sebagai bekal masuk; tanpa bekal itu, mencatat hasil kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Memeriksa kasus resonansi", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Persamaan Diferensial ditopang oleh pakem Bessel, Legendre (Rodrigues), Hermite, Laguerre, dan Chebyshev; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil mencatat hasil sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada mencatat hasil rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam resonansi orde tinggi. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem persamaan eksak turunan parsial M terhadap y = N terhadap x, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>E. Memeriksa kasus resonansi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu memeriksa kasus resonansi secara tepat dalam rangkaian resonansi orde tinggi. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai memeriksa kasus resonansi — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok memeriksa kasus resonansi dalam resonansi orde tinggi</li>
    <li>Kerangka: Laplace pergeseran e pangkat as, fungsi tangga, dan delta Dirac; dimensi hitung terkait: Bessel, Legendre (Rodrigues), Hermite, Laguerre, dan Chebyshev</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah memeriksa kasus resonansi, dibaca persis dalam pakem cabang Persamaan Diferensial: Wronskian dan identitas Abel, variasi parameter, reduksi orde. Unsur istilah yang menyusunnya (memeriksa kasus resonansi) diurai lebih dulu, sebab kekeliruan pada resonansi orde tinggi umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: Frobenius: selisih bulat memunculkan suku logaritma. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks memeriksa kasus resonansi.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada memeriksa kasus resonansi, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang resonansi orde tinggi yang memuat memeriksa kasus resonansi: diketahui dan ditanyakan ditulis lebih dulu, pakem Bernoulli substitusi v = y^(1-n) dan Riccati solusi khusus diterapkan pada memeriksa kasus resonansi baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada memeriksa kasus resonansi diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada memeriksa kasus resonansi, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam resonansi orde tinggi. Ruang subbab sebelumnya ("Mencatat hasil") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mencatat hasil" sebagai bekal masuk; tanpa bekal itu, memeriksa kasus resonansi kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal resonansi orde tinggi untuk dipakai pada bab berikutnya, "Frekuensi kritis". Pada peta cabang Persamaan Diferensial, pokok ini bertumpu pada pakem Laplace pergeseran e pangkat as, fungsi tangga, dan delta Dirac dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 9: Frekuensi kritis</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Persamaan Tak Homogen: Resonansi, Frekuensi Kritis, dan Solusi Khusus" (Bidang Matematika, cabang Persamaan Diferensial, kelompok 02. Persamaan Linier Orde Tinggi dan Metode Solusinya). Isi bab bergerak melalui amplitudo membesar; Contoh kasus; Memeriksa hasil; Menyimpulkan. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan frekuensi kritis sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Amplitudo membesar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan amplitudo membesar secara tepat dalam rangkaian frekuensi kritis. Pada akhir subbab, pembaca sanggup membedakan amplitudo membesar dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam frekuensi kritis.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok amplitudo membesar dalam frekuensi kritis</li>
    <li>Kerangka: matriks fundamental exp(At) dan Jordan memberi t e lambda t; dimensi hitung terkait: Bessel, Legendre (Rodrigues), Hermite, Laguerre, dan Chebyshev</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah amplitudo membesar, dibaca persis dalam pakem cabang Persamaan Diferensial: PDP parabolik-eliptik-hiperbolik, d'Alembert, dan prinsip maksimum. Unsur istilah yang menyusunnya (amplitudo membesar) diurai lebih dulu, sebab kekeliruan pada frekuensi kritis umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: kriteria Hurwitz bagian real negatif dan Lyapunov V dot negatif. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks amplitudo membesar.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada amplitudo membesar, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang frekuensi kritis yang memuat amplitudo membesar: diketahui dan ditanyakan ditulis lebih dulu, pakem Bessel, Legendre (Rodrigues), Hermite, Laguerre, dan Chebyshev diterapkan pada amplitudo membesar baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada amplitudo membesar diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada amplitudo membesar, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini frekuensi kritis dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Contoh kasus") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, amplitudo membesar meletakkan bekal bagi seluruh rangkaian frekuensi kritis. Ke depan, hasilnya diteruskan ke "Contoh kasus", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Persamaan Diferensial, pokok ini bertumpu pada pakem Picard-Lindelöf: Lipschitz menjamin keunikan garis fase stabil dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>B. Contoh kasus</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan contoh kasus secara tepat dalam rangkaian frekuensi kritis. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok contoh kasus tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok contoh kasus dalam frekuensi kritis</li>
    <li>Kerangka: kriteria Hurwitz bagian real negatif dan Lyapunov V dot negatif; kerangka kerja terkait: Laplace pergeseran e pangkat as, fungsi tangga, dan delta Dirac</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: contoh kasus dipahami mengikuti pakem cabang Persamaan Diferensial — persamaan eksak turunan parsial M terhadap y = N terhadap x. Istilah penyusunnya — contoh kasus — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam frekuensi kritis. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada contoh kasus bertumpu pada pakem cabang ini: Bernoulli substitusi v = y^(1-n) dan Riccati solusi khusus. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal contoh kasus dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi frekuensi kritis diambil kasus yang memuat contoh kasus, lalu contoh kasus dikerjakan mengikuti pakem kriteria Hurwitz bagian real negatif dan Lyapunov V dot negatif sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data contoh kasus dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga contoh kasus harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini frekuensi kritis dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Amplitudo membesar") dan subbab berikutnya ("Memeriksa hasil") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Amplitudo membesar" sebagai bekal masuk; tanpa bekal itu, contoh kasus kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Memeriksa hasil", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Persamaan Diferensial, subbab ini menempati simpul yang menghubungkan frekuensi kritis dengan pakem PDP parabolik-eliptik-hiperbolik, d'Alembert, dan prinsip maksimum; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada contoh kasus, kekeliruan khas pembaca adalah tertukar antara contoh kasus dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>C. Memeriksa hasil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu memeriksa hasil secara tepat dalam rangkaian frekuensi kritis. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil memeriksa hasil dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok memeriksa hasil dalam frekuensi kritis</li>
    <li>Kerangka: Poincare-Bendixson bidang dua dan bifurkasi Hopf saddle-node; dimensi hitung terkait: Laplace pergeseran e pangkat as, fungsi tangga, dan delta Dirac</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah memeriksa hasil, dibaca persis dalam pakem cabang Persamaan Diferensial: Wronskian dan identitas Abel, variasi parameter, reduksi orde. Istilah penyusunnya — memeriksa hasil — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam frekuensi kritis. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: Laplace pergeseran e pangkat as, fungsi tangga, dan delta Dirac. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks memeriksa hasil.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada memeriksa hasil, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang frekuensi kritis yang memuat memeriksa hasil: diketahui dan ditanyakan ditulis lebih dulu, pakem Bessel, Legendre (Rodrigues), Hermite, Laguerre, dan Chebyshev diterapkan pada memeriksa hasil baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada memeriksa hasil diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada memeriksa hasil, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam frekuensi kritis. Ruang subbab sebelumnya ("Contoh kasus") dan subbab berikutnya ("Menyimpulkan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Contoh kasus" sebagai bekal masuk; tanpa bekal itu, memeriksa hasil kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Menyimpulkan", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Persamaan Diferensial, pokok ini bertumpu pada pakem matriks fundamental exp(At) dan Jordan memberi t e lambda t dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>D. Menyimpulkan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menyimpulkan secara tepat dalam rangkaian frekuensi kritis. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai menyimpulkan — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok menyimpulkan dalam frekuensi kritis</li>
    <li>Kerangka: PDP parabolik-eliptik-hiperbolik, d'Alembert, dan prinsip maksimum; kerangka kerja terkait: Laplace pergeseran e pangkat as, fungsi tangga, dan delta Dirac</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah menyimpulkan, dibaca persis dalam pakem cabang Persamaan Diferensial: Frobenius: selisih bulat memunculkan suku logaritma. Pembaca dikenalkan pada kosakata pokoknya — menyimpulkan — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di frekuensi kritis, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: Poincare-Bendixson bidang dua dan bifurkasi Hopf saddle-node. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks menyimpulkan.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada menyimpulkan, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang frekuensi kritis yang memuat menyimpulkan: diketahui dan ditanyakan ditulis lebih dulu, pakem Laplace pergeseran e pangkat as, fungsi tangga, dan delta Dirac diterapkan pada menyimpulkan baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada menyimpulkan diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada menyimpulkan, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam frekuensi kritis. Ruang subbab sebelumnya ("Memeriksa hasil") dan subbab berikutnya ("Mencatat hasil") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Memeriksa hasil" sebagai bekal masuk; tanpa bekal itu, menyimpulkan kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Mencatat hasil", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Persamaan Diferensial, pokok ini bertumpu pada pakem Bessel, Legendre (Rodrigues), Hermite, Laguerre, dan Chebyshev dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>E. Mencatat hasil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu mencatat hasil secara tepat dalam rangkaian frekuensi kritis. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil mencatat hasil dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mencatat hasil dalam frekuensi kritis</li>
    <li>Kerangka: persamaan eksak turunan parsial M terhadap y = N terhadap x; dimensi hitung terkait: matriks fundamental exp(At) dan Jordan memberi t e lambda t</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: mencatat hasil dipahami mengikuti pakem cabang Persamaan Diferensial — Cauchy-Euler coba x^m dan koefisien tak tentu kali x^ pangkat s. Istilah penyusunnya — mencatat hasil — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam frekuensi kritis. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada mencatat hasil bertumpu pada pakem cabang ini: kriteria Hurwitz bagian real negatif dan Lyapunov V dot negatif. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal mencatat hasil dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi frekuensi kritis diambil kasus yang memuat mencatat hasil, lalu mencatat hasil dikerjakan mengikuti pakem persamaan eksak turunan parsial M terhadap y = N terhadap x sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data mencatat hasil dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga mencatat hasil harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini frekuensi kritis dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Menyimpulkan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Menyimpulkan" sebagai bekal masuk; tanpa bekal itu, mencatat hasil kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal frekuensi kritis untuk dipakai pada bab berikutnya, "Pemaksa berperiode umum". Dalam susunan cabang Persamaan Diferensial, subbab ini menempati simpul yang menghubungkan frekuensi kritis dengan pakem PDP parabolik-eliptik-hiperbolik, d'Alembert, dan prinsip maksimum; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 10: Pemaksa berperiode umum</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Persamaan Tak Homogen: Resonansi, Frekuensi Kritis, dan Solusi Khusus" (Bidang Matematika, cabang Persamaan Diferensial, kelompok 02. Persamaan Linier Orde Tinggi dan Metode Solusinya). Isi bab bergerak melalui contoh kasus; Memeriksa hasil; Menyimpulkan; Mencatat hasil. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan pemaksa berperiode umum sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Contoh kasus</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan contoh kasus secara tepat dalam rangkaian pemaksa berperiode umum. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok contoh kasus tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok contoh kasus dalam pemaksa berperiode umum</li>
    <li>Kerangka: Bernoulli substitusi v = y^(1-n) dan Riccati solusi khusus; dimensi hitung terkait: matriks fundamental exp(At) dan Jordan memberi t e lambda t</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: contoh kasus dipahami mengikuti pakem cabang Persamaan Diferensial — Cauchy-Euler coba x^m dan koefisien tak tentu kali x^ pangkat s. Istilah penyusunnya — contoh kasus — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam pemaksa berperiode umum. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada contoh kasus bertumpu pada pakem cabang ini: Poincare-Bendixson bidang dua dan bifurkasi Hopf saddle-node. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal contoh kasus dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi pemaksa berperiode umum diambil kasus yang memuat contoh kasus, lalu contoh kasus dikerjakan mengikuti pakem matriks fundamental exp(At) dan Jordan memberi t e lambda t sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data contoh kasus dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga contoh kasus harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pemaksa berperiode umum. Ruang subbab berikutnya ("Memeriksa hasil") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, contoh kasus meletakkan bekal bagi seluruh rangkaian pemaksa berperiode umum. Ke depan, hasilnya diteruskan ke "Memeriksa hasil", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Persamaan Diferensial, subbab ini menempati simpul yang menghubungkan pemaksa berperiode umum dengan pakem Laplace pergeseran e pangkat as, fungsi tangga, dan delta Dirac; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>B. Memeriksa hasil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu memeriksa hasil secara tepat dalam rangkaian pemaksa berperiode umum. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil memeriksa hasil dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok memeriksa hasil dalam pemaksa berperiode umum</li>
    <li>Kerangka: Picard-Lindelöf: Lipschitz menjamin keunikan garis fase stabil; kerangka kerja terkait: matriks fundamental exp(At) dan Jordan memberi t e lambda t</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah memeriksa hasil, dibaca persis dalam pakem cabang Persamaan Diferensial: PDP parabolik-eliptik-hiperbolik, d'Alembert, dan prinsip maksimum. Unsur istilah yang menyusunnya (memeriksa hasil) diurai lebih dulu, sebab kekeliruan pada pemaksa berperiode umum umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: Laplace pergeseran e pangkat as, fungsi tangga, dan delta Dirac. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks memeriksa hasil.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada memeriksa hasil, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang pemaksa berperiode umum yang memuat memeriksa hasil: diketahui dan ditanyakan ditulis lebih dulu, pakem Wronskian dan identitas Abel, variasi parameter, reduksi orde diterapkan pada memeriksa hasil baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada memeriksa hasil diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada memeriksa hasil, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pemaksa berperiode umum. Ruang subbab sebelumnya ("Contoh kasus") dan subbab berikutnya ("Menyimpulkan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Contoh kasus" sebagai bekal masuk; tanpa bekal itu, memeriksa hasil kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Menyimpulkan", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Persamaan Diferensial, pokok ini bertumpu pada pakem kriteria Hurwitz bagian real negatif dan Lyapunov V dot negatif dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>C. Menyimpulkan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menyimpulkan secara tepat dalam rangkaian pemaksa berperiode umum. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil menyimpulkan dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok menyimpulkan dalam pemaksa berperiode umum</li>
    <li>Kerangka: Wronskian dan identitas Abel, variasi parameter, reduksi orde; dimensi hitung terkait: kriteria Hurwitz bagian real negatif dan Lyapunov V dot negatif</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: menyimpulkan dipahami mengikuti pakem cabang Persamaan Diferensial — persamaan eksak turunan parsial M terhadap y = N terhadap x. Pembaca dikenalkan pada kosakata pokoknya — menyimpulkan — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di pemaksa berperiode umum, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada menyimpulkan bertumpu pada pakem cabang ini: Poincare-Bendixson bidang dua dan bifurkasi Hopf saddle-node. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal menyimpulkan dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi pemaksa berperiode umum diambil kasus yang memuat menyimpulkan, lalu menyimpulkan dikerjakan mengikuti pakem Frobenius: selisih bulat memunculkan suku logaritma sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data menyimpulkan dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga menyimpulkan harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pemaksa berperiode umum. Ruang subbab sebelumnya ("Memeriksa hasil") dan subbab berikutnya ("Mencatat hasil") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Memeriksa hasil" sebagai bekal masuk; tanpa bekal itu, menyimpulkan kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Mencatat hasil", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Persamaan Diferensial, subbab ini menempati simpul yang menghubungkan pemaksa berperiode umum dengan pakem Cauchy-Euler coba x^m dan koefisien tak tentu kali x^ pangkat s; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>D. Mencatat hasil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu mencatat hasil secara tepat dalam rangkaian pemaksa berperiode umum. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok mencatat hasil tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mencatat hasil dalam pemaksa berperiode umum</li>
    <li>Kerangka: Cauchy-Euler coba x^m dan koefisien tak tentu kali x^ pangkat s; kerangka kerja terkait: kriteria Hurwitz bagian real negatif dan Lyapunov V dot negatif</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah mencatat hasil, dibaca persis dalam pakem cabang Persamaan Diferensial: Bessel, Legendre (Rodrigues), Hermite, Laguerre, dan Chebyshev. Unsur istilah yang menyusunnya (mencatat hasil) diurai lebih dulu, sebab kekeliruan pada pemaksa berperiode umum umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: Poincare-Bendixson bidang dua dan bifurkasi Hopf saddle-node. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks mencatat hasil.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada mencatat hasil, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang pemaksa berperiode umum yang memuat mencatat hasil: diketahui dan ditanyakan ditulis lebih dulu, pakem Wronskian dan identitas Abel, variasi parameter, reduksi orde diterapkan pada mencatat hasil baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada mencatat hasil diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada mencatat hasil, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini pemaksa berperiode umum dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Menyimpulkan") dan subbab berikutnya ("Latihan menebak solusi khusus") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Menyimpulkan" sebagai bekal masuk; tanpa bekal itu, mencatat hasil kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Latihan menebak solusi khusus", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Persamaan Diferensial, pokok ini bertumpu pada pakem matriks fundamental exp(At) dan Jordan memberi t e lambda t dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>E. Latihan menebak solusi khusus</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan latihan menebak solusi khusus secara tepat dalam rangkaian pemaksa berperiode umum. Pada akhir subbab, pembaca sanggup membedakan latihan menebak solusi khusus dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam pemaksa berperiode umum.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok latihan menebak solusi khusus dalam pemaksa berperiode umum</li>
    <li>Kerangka: Frobenius: selisih bulat memunculkan suku logaritma; dimensi hitung terkait: kriteria Hurwitz bagian real negatif dan Lyapunov V dot negatif</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah latihan menebak solusi khusus, dibaca persis dalam pakem cabang Persamaan Diferensial: Bernoulli substitusi v = y^(1-n) dan Riccati solusi khusus. Istilah penyusunnya — latihan menebak solusi khusus — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam pemaksa berperiode umum. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: Poincare-Bendixson bidang dua dan bifurkasi Hopf saddle-node. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks latihan menebak solusi khusus.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada latihan menebak solusi khusus, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang pemaksa berperiode umum yang memuat latihan menebak solusi khusus: diketahui dan ditanyakan ditulis lebih dulu, pakem Wronskian dan identitas Abel, variasi parameter, reduksi orde diterapkan pada latihan menebak solusi khusus baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada latihan menebak solusi khusus diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada latihan menebak solusi khusus, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini pemaksa berperiode umum dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Mencatat hasil") dan subbab berikutnya ("Memeriksa kasus resonansi") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mencatat hasil" sebagai bekal masuk; tanpa bekal itu, latihan menebak solusi khusus kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Memeriksa kasus resonansi", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Persamaan Diferensial, pokok ini bertumpu pada pakem Picard-Lindelöf: Lipschitz menjamin keunikan garis fase stabil dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>F. Memeriksa kasus resonansi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu memeriksa kasus resonansi secara tepat dalam rangkaian pemaksa berperiode umum. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil memeriksa kasus resonansi dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok memeriksa kasus resonansi dalam pemaksa berperiode umum</li>
    <li>Kerangka: Bessel, Legendre (Rodrigues), Hermite, Laguerre, dan Chebyshev; kerangka kerja terkait: Poincare-Bendixson bidang dua dan bifurkasi Hopf saddle-node</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: memeriksa kasus resonansi dipahami mengikuti pakem cabang Persamaan Diferensial — PDP parabolik-eliptik-hiperbolik, d'Alembert, dan prinsip maksimum. Unsur istilah yang menyusunnya (memeriksa kasus resonansi) diurai lebih dulu, sebab kekeliruan pada pemaksa berperiode umum umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada memeriksa kasus resonansi bertumpu pada pakem cabang ini: Picard-Lindelöf: Lipschitz menjamin keunikan garis fase stabil. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal memeriksa kasus resonansi dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi pemaksa berperiode umum diambil kasus yang memuat memeriksa kasus resonansi, lalu memeriksa kasus resonansi dikerjakan mengikuti pakem Poincare-Bendixson bidang dua dan bifurkasi Hopf saddle-node sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data memeriksa kasus resonansi dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga memeriksa kasus resonansi harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini pemaksa berperiode umum dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Latihan menebak solusi khusus") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Latihan menebak solusi khusus" sebagai bekal masuk; tanpa bekal itu, memeriksa kasus resonansi kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal pemaksa berperiode umum untuk dipakai pada bab berikutnya, "Tabel tebakan solusi khusus". Dalam susunan cabang Persamaan Diferensial, subbab ini menempati simpul yang menghubungkan pemaksa berperiode umum dengan pakem kriteria Hurwitz bagian real negatif dan Lyapunov V dot negatif; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 11: Tabel tebakan solusi khusus</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Persamaan Tak Homogen: Resonansi, Frekuensi Kritis, dan Solusi Khusus" (Bidang Matematika, cabang Persamaan Diferensial, kelompok 02. Persamaan Linier Orde Tinggi dan Metode Solusinya). Isi bab bergerak melalui kolom bentuk pemaksa; Kolom tebakan; Contoh pengisian; Memeriksa hasil. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan tabel tebakan solusi khusus sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Kolom bentuk pemaksa</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan kolom bentuk pemaksa secara tepat dalam rangkaian tabel tebakan solusi khusus. Pada akhir subbab, pembaca sanggup membedakan kolom bentuk pemaksa dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam tabel tebakan solusi khusus.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok kolom bentuk pemaksa dalam tabel tebakan solusi khusus</li>
    <li>Kerangka: Laplace pergeseran e pangkat as, fungsi tangga, dan delta Dirac; dimensi hitung terkait: Poincare-Bendixson bidang dua dan bifurkasi Hopf saddle-node</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: kolom bentuk pemaksa dipahami mengikuti pakem cabang Persamaan Diferensial — Bernoulli substitusi v = y^(1-n) dan Riccati solusi khusus. Unsur istilah yang menyusunnya (kolom bentuk pemaksa) diurai lebih dulu, sebab kekeliruan pada tabel tebakan solusi khusus umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada kolom bentuk pemaksa bertumpu pada pakem cabang ini: Frobenius: selisih bulat memunculkan suku logaritma. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal kolom bentuk pemaksa dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi tabel tebakan solusi khusus diambil kasus yang memuat kolom bentuk pemaksa, lalu kolom bentuk pemaksa dikerjakan mengikuti pakem Poincare-Bendixson bidang dua dan bifurkasi Hopf saddle-node sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data kolom bentuk pemaksa dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga kolom bentuk pemaksa harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam tabel tebakan solusi khusus. Ruang subbab berikutnya ("Kolom tebakan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, kolom bentuk pemaksa meletakkan bekal bagi seluruh rangkaian tabel tebakan solusi khusus. Ke depan, hasilnya diteruskan ke "Kolom tebakan", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Persamaan Diferensial, subbab ini menempati simpul yang menghubungkan tabel tebakan solusi khusus dengan pakem kriteria Hurwitz bagian real negatif dan Lyapunov V dot negatif; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>B. Kolom tebakan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan kolom tebakan secara tepat dalam rangkaian tabel tebakan solusi khusus. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil kolom tebakan dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok kolom tebakan dalam tabel tebakan solusi khusus</li>
    <li>Kerangka: matriks fundamental exp(At) dan Jordan memberi t e lambda t; kerangka kerja terkait: Poincare-Bendixson bidang dua dan bifurkasi Hopf saddle-node</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah kolom tebakan, dibaca persis dalam pakem cabang Persamaan Diferensial: Bernoulli substitusi v = y^(1-n) dan Riccati solusi khusus. Unsur istilah yang menyusunnya (kolom tebakan) diurai lebih dulu, sebab kekeliruan pada tabel tebakan solusi khusus umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: persamaan eksak turunan parsial M terhadap y = N terhadap x. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks kolom tebakan.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada kolom tebakan, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang tabel tebakan solusi khusus yang memuat kolom tebakan: diketahui dan ditanyakan ditulis lebih dulu, pakem Frobenius: selisih bulat memunculkan suku logaritma diterapkan pada kolom tebakan baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada kolom tebakan diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada kolom tebakan, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam tabel tebakan solusi khusus. Ruang subbab sebelumnya ("Kolom bentuk pemaksa") dan subbab berikutnya ("Contoh pengisian") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Kolom bentuk pemaksa" sebagai bekal masuk; tanpa bekal itu, kolom tebakan kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Contoh pengisian", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Persamaan Diferensial, pokok ini bertumpu pada pakem Bessel, Legendre (Rodrigues), Hermite, Laguerre, dan Chebyshev dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada kolom tebakan ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (persamaan eksak turunan parsial M terhadap y = N terhadap x); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>C. Contoh pengisian</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan contoh pengisian secara tepat dalam rangkaian tabel tebakan solusi khusus. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok contoh pengisian tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok contoh pengisian dalam tabel tebakan solusi khusus</li>
    <li>Kerangka: kriteria Hurwitz bagian real negatif dan Lyapunov V dot negatif; dimensi hitung terkait: PDP parabolik-eliptik-hiperbolik, d'Alembert, dan prinsip maksimum</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah contoh pengisian, dibaca persis dalam pakem cabang Persamaan Diferensial: Bernoulli substitusi v = y^(1-n) dan Riccati solusi khusus. Pembaca dikenalkan pada kosakata pokoknya — contoh pengisian — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di tabel tebakan solusi khusus, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: Picard-Lindelöf: Lipschitz menjamin keunikan garis fase stabil. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks contoh pengisian.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada contoh pengisian, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang tabel tebakan solusi khusus yang memuat contoh pengisian: diketahui dan ditanyakan ditulis lebih dulu, pakem Wronskian dan identitas Abel, variasi parameter, reduksi orde diterapkan pada contoh pengisian baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada contoh pengisian diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada contoh pengisian, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam tabel tebakan solusi khusus. Ruang subbab sebelumnya ("Kolom tebakan") dan subbab berikutnya ("Memeriksa hasil") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Kolom tebakan" sebagai bekal masuk; tanpa bekal itu, contoh pengisian kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Memeriksa hasil", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Persamaan Diferensial, pokok ini bertumpu pada pakem Laplace pergeseran e pangkat as, fungsi tangga, dan delta Dirac dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>D. Memeriksa hasil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu memeriksa hasil secara tepat dalam rangkaian tabel tebakan solusi khusus. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai memeriksa hasil — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok memeriksa hasil dalam tabel tebakan solusi khusus</li>
    <li>Kerangka: Poincare-Bendixson bidang dua dan bifurkasi Hopf saddle-node; kerangka kerja terkait: PDP parabolik-eliptik-hiperbolik, d'Alembert, dan prinsip maksimum</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah memeriksa hasil, dibaca persis dalam pakem cabang Persamaan Diferensial: Bernoulli substitusi v = y^(1-n) dan Riccati solusi khusus. Unsur istilah yang menyusunnya (memeriksa hasil) diurai lebih dulu, sebab kekeliruan pada tabel tebakan solusi khusus umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: Poincare-Bendixson bidang dua dan bifurkasi Hopf saddle-node. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks memeriksa hasil.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada memeriksa hasil, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang tabel tebakan solusi khusus yang memuat memeriksa hasil: diketahui dan ditanyakan ditulis lebih dulu, pakem Cauchy-Euler coba x^m dan koefisien tak tentu kali x^ pangkat s diterapkan pada memeriksa hasil baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada memeriksa hasil diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada memeriksa hasil, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini tabel tebakan solusi khusus dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Contoh pengisian") dan subbab berikutnya ("Memeriksa kasus resonansi") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Contoh pengisian" sebagai bekal masuk; tanpa bekal itu, memeriksa hasil kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Memeriksa kasus resonansi", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Persamaan Diferensial, pokok ini bertumpu pada pakem Laplace pergeseran e pangkat as, fungsi tangga, dan delta Dirac dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>E. Memeriksa kasus resonansi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu memeriksa kasus resonansi secara tepat dalam rangkaian tabel tebakan solusi khusus. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil memeriksa kasus resonansi dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok memeriksa kasus resonansi dalam tabel tebakan solusi khusus</li>
    <li>Kerangka: PDP parabolik-eliptik-hiperbolik, d'Alembert, dan prinsip maksimum; dimensi hitung terkait: PDP parabolik-eliptik-hiperbolik, d'Alembert, dan prinsip maksimum</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah memeriksa kasus resonansi, dibaca persis dalam pakem cabang Persamaan Diferensial: Bernoulli substitusi v = y^(1-n) dan Riccati solusi khusus. Pembaca dikenalkan pada kosakata pokoknya — memeriksa kasus resonansi — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di tabel tebakan solusi khusus, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: Wronskian dan identitas Abel, variasi parameter, reduksi orde. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks memeriksa kasus resonansi.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada memeriksa kasus resonansi, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang tabel tebakan solusi khusus yang memuat memeriksa kasus resonansi: diketahui dan ditanyakan ditulis lebih dulu, pakem Cauchy-Euler coba x^m dan koefisien tak tentu kali x^ pangkat s diterapkan pada memeriksa kasus resonansi baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada memeriksa kasus resonansi diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada memeriksa kasus resonansi, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini tabel tebakan solusi khusus dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Memeriksa hasil") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Memeriksa hasil" sebagai bekal masuk; tanpa bekal itu, memeriksa kasus resonansi kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal tabel tebakan solusi khusus untuk dipakai pada bab berikutnya, "Kesalahan umum koefisien tak tentu". Pada peta cabang Persamaan Diferensial, pokok ini bertumpu pada pakem persamaan eksak turunan parsial M terhadap y = N terhadap x dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 12: Kesalahan umum koefisien tak tentu</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Persamaan Tak Homogen: Resonansi, Frekuensi Kritis, dan Solusi Khusus" (Bidang Matematika, cabang Persamaan Diferensial, kelompok 02. Persamaan Linier Orde Tinggi dan Metode Solusinya). Isi bab bergerak melalui lupa mengalikan saat resonansi; Salah memilih bentuk tebakan; Lupa menambahkan solusi homogen; Cara memperbaiki. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan kesalahan umum koefisien tak tentu sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Lupa mengalikan saat resonansi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan lupa mengalikan saat resonansi secara tepat dalam rangkaian kesalahan umum koefisien tak tentu. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai lupa mengalikan saat resonansi — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok lupa mengalikan saat resonansi dalam kesalahan umum koefisien tak tentu</li>
    <li>Kerangka: persamaan eksak turunan parsial M terhadap y = N terhadap x; dimensi hitung terkait: persamaan eksak turunan parsial M terhadap y = N terhadap x</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: lupa mengalikan saat resonansi dipahami mengikuti pakem cabang Persamaan Diferensial — Cauchy-Euler coba x^m dan koefisien tak tentu kali x^ pangkat s. Istilah penyusunnya — lupa mengalikan saat resonansi — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam kesalahan umum koefisien tak tentu. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada lupa mengalikan saat resonansi bertumpu pada pakem cabang ini: matriks fundamental exp(At) dan Jordan memberi t e lambda t. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal lupa mengalikan saat resonansi dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi kesalahan umum koefisien tak tentu diambil kasus yang memuat lupa mengalikan saat resonansi, lalu lupa mengalikan saat resonansi dikerjakan mengikuti pakem Laplace pergeseran e pangkat as, fungsi tangga, dan delta Dirac sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data lupa mengalikan saat resonansi dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga lupa mengalikan saat resonansi harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam kesalahan umum koefisien tak tentu. Ruang subbab berikutnya ("Salah memilih bentuk tebakan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, lupa mengalikan saat resonansi meletakkan bekal bagi seluruh rangkaian kesalahan umum koefisien tak tentu. Ke depan, hasilnya diteruskan ke "Salah memilih bentuk tebakan", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Persamaan Diferensial, subbab ini menempati simpul yang menghubungkan kesalahan umum koefisien tak tentu dengan pakem Picard-Lindelöf: Lipschitz menjamin keunikan garis fase stabil; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada lupa mengalikan saat resonansi, kekeliruan khas pembaca adalah tertukar antara lupa mengalikan saat resonansi dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>B. Salah memilih bentuk tebakan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan salah memilih bentuk tebakan secara tepat dalam rangkaian kesalahan umum koefisien tak tentu. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok salah memilih bentuk tebakan tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah memilih bentuk tebakan dalam kesalahan umum koefisien tak tentu</li>
    <li>Kerangka: Bernoulli substitusi v = y^(1-n) dan Riccati solusi khusus; kerangka kerja terkait: persamaan eksak turunan parsial M terhadap y = N terhadap x</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti salah memilih bentuk tebakan sebagaimana dirumuskan pakem cabang Persamaan Diferensial: Cauchy-Euler coba x^m dan koefisien tak tentu kali x^ pangkat s. Pembaca dikenalkan pada kosakata pokoknya — salah memilih bentuk tebakan — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di kesalahan umum koefisien tak tentu, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur salah memilih bentuk tebakan diringkas oleh pakem cabang berikut: kriteria Hurwitz bagian real negatif dan Lyapunov V dot negatif. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi salah memilih bentuk tebakan pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus salah memilih bentuk tebakan dari awal sampai akhir: rumusan soal, penerapan pakem Laplace pergeseran e pangkat as, fungsi tangga, dan delta Dirac pada salah memilih bentuk tebakan, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data salah memilih bentuk tebakan yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang salah memilih bentuk tebakan dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini kesalahan umum koefisien tak tentu dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Lupa mengalikan saat resonansi") dan subbab berikutnya ("Lupa menambahkan solusi homogen") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Lupa mengalikan saat resonansi" sebagai bekal masuk; tanpa bekal itu, salah memilih bentuk tebakan kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Lupa menambahkan solusi homogen", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Persamaan Diferensial ditopang oleh pakem Bernoulli substitusi v = y^(1-n) dan Riccati solusi khusus; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil salah memilih bentuk tebakan sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>C. Lupa menambahkan solusi homogen</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan lupa menambahkan solusi homogen secara tepat dalam rangkaian kesalahan umum koefisien tak tentu. Pada akhir subbab, pembaca sanggup membedakan lupa menambahkan solusi homogen dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam kesalahan umum koefisien tak tentu.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok lupa menambahkan solusi homogen dalam kesalahan umum koefisien tak tentu</li>
    <li>Kerangka: Picard-Lindelöf: Lipschitz menjamin keunikan garis fase stabil; dimensi hitung terkait: persamaan eksak turunan parsial M terhadap y = N terhadap x</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah lupa menambahkan solusi homogen, dibaca persis dalam pakem cabang Persamaan Diferensial: Cauchy-Euler coba x^m dan koefisien tak tentu kali x^ pangkat s. Unsur istilah yang menyusunnya (lupa menambahkan solusi homogen) diurai lebih dulu, sebab kekeliruan pada kesalahan umum koefisien tak tentu umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: Bernoulli substitusi v = y^(1-n) dan Riccati solusi khusus. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks lupa menambahkan solusi homogen.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada lupa menambahkan solusi homogen, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang kesalahan umum koefisien tak tentu yang memuat lupa menambahkan solusi homogen: diketahui dan ditanyakan ditulis lebih dulu, pakem kriteria Hurwitz bagian real negatif dan Lyapunov V dot negatif diterapkan pada lupa menambahkan solusi homogen baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada lupa menambahkan solusi homogen diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada lupa menambahkan solusi homogen, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam kesalahan umum koefisien tak tentu. Ruang subbab sebelumnya ("Salah memilih bentuk tebakan") dan subbab berikutnya ("Cara memperbaiki") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah memilih bentuk tebakan" sebagai bekal masuk; tanpa bekal itu, lupa menambahkan solusi homogen kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Cara memperbaiki", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Persamaan Diferensial, pokok ini bertumpu pada pakem Bessel, Legendre (Rodrigues), Hermite, Laguerre, dan Chebyshev dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada lupa menambahkan solusi homogen ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (Bernoulli substitusi v = y^(1-n) dan Riccati solusi khusus); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>D. Cara memperbaiki</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan cara memperbaiki secara tepat dalam rangkaian kesalahan umum koefisien tak tentu. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil cara memperbaiki dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok cara memperbaiki dalam kesalahan umum koefisien tak tentu</li>
    <li>Kerangka: Wronskian dan identitas Abel, variasi parameter, reduksi orde; kerangka kerja terkait: Bernoulli substitusi v = y^(1-n) dan Riccati solusi khusus</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti cara memperbaiki sebagaimana dirumuskan pakem cabang Persamaan Diferensial: Cauchy-Euler coba x^m dan koefisien tak tentu kali x^ pangkat s. Istilah penyusunnya — cara memperbaiki — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam kesalahan umum koefisien tak tentu. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur cara memperbaiki diringkas oleh pakem cabang berikut: kriteria Hurwitz bagian real negatif dan Lyapunov V dot negatif. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi cara memperbaiki pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus cara memperbaiki dari awal sampai akhir: rumusan soal, penerapan pakem Poincare-Bendixson bidang dua dan bifurkasi Hopf saddle-node pada cara memperbaiki, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data cara memperbaiki yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang cara memperbaiki dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam kesalahan umum koefisien tak tentu. Ruang subbab sebelumnya ("Lupa menambahkan solusi homogen") dan subbab berikutnya ("Mencatat hasil") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Lupa menambahkan solusi homogen" sebagai bekal masuk; tanpa bekal itu, cara memperbaiki kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Mencatat hasil", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Persamaan Diferensial ditopang oleh pakem Frobenius: selisih bulat memunculkan suku logaritma; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil cara memperbaiki sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>E. Mencatat hasil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu mencatat hasil secara tepat dalam rangkaian kesalahan umum koefisien tak tentu. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok mencatat hasil tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mencatat hasil dalam kesalahan umum koefisien tak tentu</li>
    <li>Kerangka: Cauchy-Euler coba x^m dan koefisien tak tentu kali x^ pangkat s; dimensi hitung terkait: Bernoulli substitusi v = y^(1-n) dan Riccati solusi khusus</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: mencatat hasil dipahami mengikuti pakem cabang Persamaan Diferensial — Cauchy-Euler coba x^m dan koefisien tak tentu kali x^ pangkat s. Istilah penyusunnya — mencatat hasil — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam kesalahan umum koefisien tak tentu. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada mencatat hasil bertumpu pada pakem cabang ini: Picard-Lindelöf: Lipschitz menjamin keunikan garis fase stabil. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal mencatat hasil dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi kesalahan umum koefisien tak tentu diambil kasus yang memuat mencatat hasil, lalu mencatat hasil dikerjakan mengikuti pakem Bernoulli substitusi v = y^(1-n) dan Riccati solusi khusus sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data mencatat hasil dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga mencatat hasil harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini kesalahan umum koefisien tak tentu dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Cara memperbaiki") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Cara memperbaiki" sebagai bekal masuk; tanpa bekal itu, mencatat hasil kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal kesalahan umum koefisien tak tentu untuk dipakai pada bab berikutnya, "Latihan pemaksa polinom". Dalam susunan cabang Persamaan Diferensial, subbab ini menempati simpul yang menghubungkan kesalahan umum koefisien tak tentu dengan pakem Wronskian dan identitas Abel, variasi parameter, reduksi orde; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 13: Latihan pemaksa polinom</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Persamaan Tak Homogen: Resonansi, Frekuensi Kritis, dan Solusi Khusus" (Bidang Matematika, cabang Persamaan Diferensial, kelompok 02. Persamaan Linier Orde Tinggi dan Metode Solusinya). Isi bab bergerak melalui soal orde dua; Soal orde tiga; Soal campuran; Pembahasan. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan latihan pemaksa polinom sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Soal orde dua</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan soal orde dua secara tepat dalam rangkaian latihan pemaksa polinom. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil soal orde dua dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok soal orde dua dalam latihan pemaksa polinom</li>
    <li>Kerangka: Frobenius: selisih bulat memunculkan suku logaritma; dimensi hitung terkait: Bernoulli substitusi v = y^(1-n) dan Riccati solusi khusus</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: soal orde dua dipahami mengikuti pakem cabang Persamaan Diferensial — Wronskian dan identitas Abel, variasi parameter, reduksi orde. Pembaca dikenalkan pada kosakata pokoknya — soal orde dua — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di latihan pemaksa polinom, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada soal orde dua bertumpu pada pakem cabang ini: Bernoulli substitusi v = y^(1-n) dan Riccati solusi khusus. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal soal orde dua dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi latihan pemaksa polinom diambil kasus yang memuat soal orde dua, lalu soal orde dua dikerjakan mengikuti pakem kriteria Hurwitz bagian real negatif dan Lyapunov V dot negatif sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data soal orde dua dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga soal orde dua harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam latihan pemaksa polinom. Ruang subbab berikutnya ("Soal orde tiga") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, soal orde dua meletakkan bekal bagi seluruh rangkaian latihan pemaksa polinom. Ke depan, hasilnya diteruskan ke "Soal orde tiga", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Persamaan Diferensial, subbab ini menempati simpul yang menghubungkan latihan pemaksa polinom dengan pakem Bessel, Legendre (Rodrigues), Hermite, Laguerre, dan Chebyshev; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada soal orde dua, kekeliruan khas pembaca adalah tertukar antara soal orde dua dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>B. Soal orde tiga</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan soal orde tiga secara tepat dalam rangkaian latihan pemaksa polinom. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai soal orde tiga — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok soal orde tiga dalam latihan pemaksa polinom</li>
    <li>Kerangka: Bessel, Legendre (Rodrigues), Hermite, Laguerre, dan Chebyshev; kerangka kerja terkait: Picard-Lindelöf: Lipschitz menjamin keunikan garis fase stabil</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti soal orde tiga sebagaimana dirumuskan pakem cabang Persamaan Diferensial: Wronskian dan identitas Abel, variasi parameter, reduksi orde. Unsur istilah yang menyusunnya (soal orde tiga) diurai lebih dulu, sebab kekeliruan pada latihan pemaksa polinom umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur soal orde tiga diringkas oleh pakem cabang berikut: Bessel, Legendre (Rodrigues), Hermite, Laguerre, dan Chebyshev. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi soal orde tiga pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus soal orde tiga dari awal sampai akhir: rumusan soal, penerapan pakem persamaan eksak turunan parsial M terhadap y = N terhadap x pada soal orde tiga, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data soal orde tiga yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang soal orde tiga dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam latihan pemaksa polinom. Ruang subbab sebelumnya ("Soal orde dua") dan subbab berikutnya ("Soal campuran") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Soal orde dua" sebagai bekal masuk; tanpa bekal itu, soal orde tiga kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Soal campuran", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Persamaan Diferensial ditopang oleh pakem Poincare-Bendixson bidang dua dan bifurkasi Hopf saddle-node; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil soal orde tiga sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>C. Soal campuran</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan soal campuran secara tepat dalam rangkaian latihan pemaksa polinom. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil soal campuran dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok soal campuran dalam latihan pemaksa polinom</li>
    <li>Kerangka: Laplace pergeseran e pangkat as, fungsi tangga, dan delta Dirac; dimensi hitung terkait: Picard-Lindelöf: Lipschitz menjamin keunikan garis fase stabil</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah soal campuran, dibaca persis dalam pakem cabang Persamaan Diferensial: Frobenius: selisih bulat memunculkan suku logaritma. Unsur istilah yang menyusunnya (soal campuran) diurai lebih dulu, sebab kekeliruan pada latihan pemaksa polinom umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: PDP parabolik-eliptik-hiperbolik, d'Alembert, dan prinsip maksimum. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks soal campuran.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada soal campuran, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang latihan pemaksa polinom yang memuat soal campuran: diketahui dan ditanyakan ditulis lebih dulu, pakem Wronskian dan identitas Abel, variasi parameter, reduksi orde diterapkan pada soal campuran baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada soal campuran diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada soal campuran, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam latihan pemaksa polinom. Ruang subbab sebelumnya ("Soal orde tiga") dan subbab berikutnya ("Pembahasan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Soal orde tiga" sebagai bekal masuk; tanpa bekal itu, soal campuran kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pembahasan", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Persamaan Diferensial, pokok ini bertumpu pada pakem kriteria Hurwitz bagian real negatif dan Lyapunov V dot negatif dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>D. Pembahasan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan pembahasan secara tepat dalam rangkaian latihan pemaksa polinom. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil pembahasan dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pembahasan dalam latihan pemaksa polinom</li>
    <li>Kerangka: matriks fundamental exp(At) dan Jordan memberi t e lambda t; kerangka kerja terkait: Picard-Lindelöf: Lipschitz menjamin keunikan garis fase stabil</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah pembahasan, dibaca persis dalam pakem cabang Persamaan Diferensial: matriks fundamental exp(At) dan Jordan memberi t e lambda t. Unsur istilah yang menyusunnya (pembahasan) diurai lebih dulu, sebab kekeliruan pada latihan pemaksa polinom umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: Cauchy-Euler coba x^m dan koefisien tak tentu kali x^ pangkat s. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks pembahasan.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada pembahasan, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang latihan pemaksa polinom yang memuat pembahasan: diketahui dan ditanyakan ditulis lebih dulu, pakem Bernoulli substitusi v = y^(1-n) dan Riccati solusi khusus diterapkan pada pembahasan baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada pembahasan diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada pembahasan, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini latihan pemaksa polinom dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Soal campuran") dan subbab berikutnya ("Latihan menebak solusi khusus") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Soal campuran" sebagai bekal masuk; tanpa bekal itu, pembahasan kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Latihan menebak solusi khusus", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Persamaan Diferensial, pokok ini bertumpu pada pakem Bessel, Legendre (Rodrigues), Hermite, Laguerre, dan Chebyshev dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada pembahasan ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (Cauchy-Euler coba x^m dan koefisien tak tentu kali x^ pangkat s); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>E. Latihan menebak solusi khusus</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan latihan menebak solusi khusus secara tepat dalam rangkaian latihan pemaksa polinom. Pada akhir subbab, pembaca sanggup membedakan latihan menebak solusi khusus dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam latihan pemaksa polinom.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok latihan menebak solusi khusus dalam latihan pemaksa polinom</li>
    <li>Kerangka: kriteria Hurwitz bagian real negatif dan Lyapunov V dot negatif; dimensi hitung terkait: Wronskian dan identitas Abel, variasi parameter, reduksi orde</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah latihan menebak solusi khusus, dibaca persis dalam pakem cabang Persamaan Diferensial: Bernoulli substitusi v = y^(1-n) dan Riccati solusi khusus. Pembaca dikenalkan pada kosakata pokoknya — latihan menebak solusi khusus — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di latihan pemaksa polinom, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: Bessel, Legendre (Rodrigues), Hermite, Laguerre, dan Chebyshev. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks latihan menebak solusi khusus.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada latihan menebak solusi khusus, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang latihan pemaksa polinom yang memuat latihan menebak solusi khusus: diketahui dan ditanyakan ditulis lebih dulu, pakem Cauchy-Euler coba x^m dan koefisien tak tentu kali x^ pangkat s diterapkan pada latihan menebak solusi khusus baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada latihan menebak solusi khusus diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada latihan menebak solusi khusus, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam latihan pemaksa polinom. Ruang subbab sebelumnya ("Pembahasan") dan subbab berikutnya ("Memeriksa kasus resonansi") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pembahasan" sebagai bekal masuk; tanpa bekal itu, latihan menebak solusi khusus kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Memeriksa kasus resonansi", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Persamaan Diferensial, pokok ini bertumpu pada pakem kriteria Hurwitz bagian real negatif dan Lyapunov V dot negatif dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>F. Memeriksa kasus resonansi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu memeriksa kasus resonansi secara tepat dalam rangkaian latihan pemaksa polinom. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai memeriksa kasus resonansi — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok memeriksa kasus resonansi dalam latihan pemaksa polinom</li>
    <li>Kerangka: Poincare-Bendixson bidang dua dan bifurkasi Hopf saddle-node; kerangka kerja terkait: Wronskian dan identitas Abel, variasi parameter, reduksi orde</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: memeriksa kasus resonansi dipahami mengikuti pakem cabang Persamaan Diferensial — Frobenius: selisih bulat memunculkan suku logaritma. Pembaca dikenalkan pada kosakata pokoknya — memeriksa kasus resonansi — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di latihan pemaksa polinom, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada memeriksa kasus resonansi bertumpu pada pakem cabang ini: Laplace pergeseran e pangkat as, fungsi tangga, dan delta Dirac. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal memeriksa kasus resonansi dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi latihan pemaksa polinom diambil kasus yang memuat memeriksa kasus resonansi, lalu memeriksa kasus resonansi dikerjakan mengikuti pakem Poincare-Bendixson bidang dua dan bifurkasi Hopf saddle-node sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data memeriksa kasus resonansi dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga memeriksa kasus resonansi harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini latihan pemaksa polinom dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Latihan menebak solusi khusus") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Latihan menebak solusi khusus" sebagai bekal masuk; tanpa bekal itu, memeriksa kasus resonansi kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal latihan pemaksa polinom untuk dipakai pada bab berikutnya, "Latihan pemaksa harmonik". Dalam susunan cabang Persamaan Diferensial, subbab ini menempati simpul yang menghubungkan latihan pemaksa polinom dengan pakem PDP parabolik-eliptik-hiperbolik, d'Alembert, dan prinsip maksimum; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 14: Latihan pemaksa harmonik</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Persamaan Tak Homogen: Resonansi, Frekuensi Kritis, dan Solusi Khusus" (Bidang Matematika, cabang Persamaan Diferensial, kelompok 02. Persamaan Linier Orde Tinggi dan Metode Solusinya). Isi bab bergerak melalui soal tanpa resonansi; Soal dengan resonansi; Soal campuran; Pembahasan. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan latihan pemaksa harmonik sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Soal tanpa resonansi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan soal tanpa resonansi secara tepat dalam rangkaian latihan pemaksa harmonik. Pada akhir subbab, pembaca sanggup membedakan soal tanpa resonansi dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam latihan pemaksa harmonik.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok soal tanpa resonansi dalam latihan pemaksa harmonik</li>
    <li>Kerangka: PDP parabolik-eliptik-hiperbolik, d'Alembert, dan prinsip maksimum; dimensi hitung terkait: Wronskian dan identitas Abel, variasi parameter, reduksi orde</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: soal tanpa resonansi dipahami mengikuti pakem cabang Persamaan Diferensial — Bessel, Legendre (Rodrigues), Hermite, Laguerre, dan Chebyshev. Unsur istilah yang menyusunnya (soal tanpa resonansi) diurai lebih dulu, sebab kekeliruan pada latihan pemaksa harmonik umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada soal tanpa resonansi bertumpu pada pakem cabang ini: Picard-Lindelöf: Lipschitz menjamin keunikan garis fase stabil. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal soal tanpa resonansi dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi latihan pemaksa harmonik diambil kasus yang memuat soal tanpa resonansi, lalu soal tanpa resonansi dikerjakan mengikuti pakem persamaan eksak turunan parsial M terhadap y = N terhadap x sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data soal tanpa resonansi dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga soal tanpa resonansi harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam latihan pemaksa harmonik. Ruang subbab berikutnya ("Soal dengan resonansi") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, soal tanpa resonansi meletakkan bekal bagi seluruh rangkaian latihan pemaksa harmonik. Ke depan, hasilnya diteruskan ke "Soal dengan resonansi", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Persamaan Diferensial, subbab ini menempati simpul yang menghubungkan latihan pemaksa harmonik dengan pakem Cauchy-Euler coba x^m dan koefisien tak tentu kali x^ pangkat s; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>B. Soal dengan resonansi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan soal dengan resonansi secara tepat dalam rangkaian latihan pemaksa harmonik. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok soal dengan resonansi tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok soal dengan resonansi dalam latihan pemaksa harmonik</li>
    <li>Kerangka: persamaan eksak turunan parsial M terhadap y = N terhadap x; kerangka kerja terkait: Cauchy-Euler coba x^m dan koefisien tak tentu kali x^ pangkat s</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah soal dengan resonansi, dibaca persis dalam pakem cabang Persamaan Diferensial: Bessel, Legendre (Rodrigues), Hermite, Laguerre, dan Chebyshev. Pembaca dikenalkan pada kosakata pokoknya — soal dengan resonansi — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di latihan pemaksa harmonik, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: Laplace pergeseran e pangkat as, fungsi tangga, dan delta Dirac. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks soal dengan resonansi.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada soal dengan resonansi, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang latihan pemaksa harmonik yang memuat soal dengan resonansi: diketahui dan ditanyakan ditulis lebih dulu, pakem PDP parabolik-eliptik-hiperbolik, d'Alembert, dan prinsip maksimum diterapkan pada soal dengan resonansi baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada soal dengan resonansi diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada soal dengan resonansi, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam latihan pemaksa harmonik. Ruang subbab sebelumnya ("Soal tanpa resonansi") dan subbab berikutnya ("Soal campuran") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Soal tanpa resonansi" sebagai bekal masuk; tanpa bekal itu, soal dengan resonansi kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Soal campuran", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Persamaan Diferensial, pokok ini bertumpu pada pakem Cauchy-Euler coba x^m dan koefisien tak tentu kali x^ pangkat s dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>C. Soal campuran</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan soal campuran secara tepat dalam rangkaian latihan pemaksa harmonik. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil soal campuran dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok soal campuran dalam latihan pemaksa harmonik</li>
    <li>Kerangka: Bernoulli substitusi v = y^(1-n) dan Riccati solusi khusus; dimensi hitung terkait: Cauchy-Euler coba x^m dan koefisien tak tentu kali x^ pangkat s</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti soal campuran sebagaimana dirumuskan pakem cabang Persamaan Diferensial: Picard-Lindelöf: Lipschitz menjamin keunikan garis fase stabil. Unsur istilah yang menyusunnya (soal campuran) diurai lebih dulu, sebab kekeliruan pada latihan pemaksa harmonik umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur soal campuran diringkas oleh pakem cabang berikut: PDP parabolik-eliptik-hiperbolik, d'Alembert, dan prinsip maksimum. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi soal campuran pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus soal campuran dari awal sampai akhir: rumusan soal, penerapan pakem Poincare-Bendixson bidang dua dan bifurkasi Hopf saddle-node pada soal campuran, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data soal campuran yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang soal campuran dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini latihan pemaksa harmonik dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Soal dengan resonansi") dan subbab berikutnya ("Pembahasan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Soal dengan resonansi" sebagai bekal masuk; tanpa bekal itu, soal campuran kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pembahasan", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Persamaan Diferensial ditopang oleh pakem Cauchy-Euler coba x^m dan koefisien tak tentu kali x^ pangkat s; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil soal campuran sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>D. Pembahasan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan pembahasan secara tepat dalam rangkaian latihan pemaksa harmonik. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil pembahasan dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pembahasan dalam latihan pemaksa harmonik</li>
    <li>Kerangka: Picard-Lindelöf: Lipschitz menjamin keunikan garis fase stabil; kerangka kerja terkait: Cauchy-Euler coba x^m dan koefisien tak tentu kali x^ pangkat s</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti pembahasan sebagaimana dirumuskan pakem cabang Persamaan Diferensial: persamaan eksak turunan parsial M terhadap y = N terhadap x. Unsur istilah yang menyusunnya (pembahasan) diurai lebih dulu, sebab kekeliruan pada latihan pemaksa harmonik umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur pembahasan diringkas oleh pakem cabang berikut: Bessel, Legendre (Rodrigues), Hermite, Laguerre, dan Chebyshev. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi pembahasan pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus pembahasan dari awal sampai akhir: rumusan soal, penerapan pakem kriteria Hurwitz bagian real negatif dan Lyapunov V dot negatif pada pembahasan, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data pembahasan yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang pembahasan dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam latihan pemaksa harmonik. Ruang subbab sebelumnya ("Soal campuran") dan subbab berikutnya ("Memeriksa kasus resonansi") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Soal campuran" sebagai bekal masuk; tanpa bekal itu, pembahasan kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Memeriksa kasus resonansi", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Persamaan Diferensial ditopang oleh pakem Picard-Lindelöf: Lipschitz menjamin keunikan garis fase stabil; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil pembahasan sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>E. Memeriksa kasus resonansi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu memeriksa kasus resonansi secara tepat dalam rangkaian latihan pemaksa harmonik. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok memeriksa kasus resonansi tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok memeriksa kasus resonansi dalam latihan pemaksa harmonik</li>
    <li>Kerangka: Wronskian dan identitas Abel, variasi parameter, reduksi orde; dimensi hitung terkait: Frobenius: selisih bulat memunculkan suku logaritma</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah memeriksa kasus resonansi, dibaca persis dalam pakem cabang Persamaan Diferensial: Bessel, Legendre (Rodrigues), Hermite, Laguerre, dan Chebyshev. Istilah penyusunnya — memeriksa kasus resonansi — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam latihan pemaksa harmonik. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: Frobenius: selisih bulat memunculkan suku logaritma. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks memeriksa kasus resonansi.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada memeriksa kasus resonansi, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang latihan pemaksa harmonik yang memuat memeriksa kasus resonansi: diketahui dan ditanyakan ditulis lebih dulu, pakem matriks fundamental exp(At) dan Jordan memberi t e lambda t diterapkan pada memeriksa kasus resonansi baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada memeriksa kasus resonansi diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada memeriksa kasus resonansi, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam latihan pemaksa harmonik. Ruang subbab sebelumnya ("Pembahasan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pembahasan" sebagai bekal masuk; tanpa bekal itu, memeriksa kasus resonansi kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal latihan pemaksa harmonik untuk dipakai pada bab berikutnya, "Soal cerita getaran terpaksa". Pada peta cabang Persamaan Diferensial, pokok ini bertumpu pada pakem Wronskian dan identitas Abel, variasi parameter, reduksi orde dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 15: Soal cerita getaran terpaksa</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Persamaan Tak Homogen: Resonansi, Frekuensi Kritis, dan Solusi Khusus" (Bidang Matematika, cabang Persamaan Diferensial, kelompok 02. Persamaan Linier Orde Tinggi dan Metode Solusinya). Isi bab bergerak melalui membaca model; Menyelesaikan; Menafsirkan; Memeriksa. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan soal cerita getaran terpaksa sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Membaca model</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu membaca model secara tepat dalam rangkaian soal cerita getaran terpaksa. Pada akhir subbab, pembaca sanggup membedakan membaca model dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam soal cerita getaran terpaksa.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok membaca model dalam soal cerita getaran terpaksa</li>
    <li>Kerangka: Cauchy-Euler coba x^m dan koefisien tak tentu kali x^ pangkat s; dimensi hitung terkait: Frobenius: selisih bulat memunculkan suku logaritma</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti membaca model sebagaimana dirumuskan pakem cabang Persamaan Diferensial: Laplace pergeseran e pangkat as, fungsi tangga, dan delta Dirac. Pembaca dikenalkan pada kosakata pokoknya — membaca model — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di soal cerita getaran terpaksa, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur membaca model diringkas oleh pakem cabang berikut: matriks fundamental exp(At) dan Jordan memberi t e lambda t. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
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
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam soal cerita getaran terpaksa. Ruang subbab berikutnya ("Menyelesaikan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, membaca model meletakkan bekal bagi seluruh rangkaian soal cerita getaran terpaksa. Ke depan, hasilnya diteruskan ke "Menyelesaikan", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Persamaan Diferensial ditopang oleh pakem Bernoulli substitusi v = y^(1-n) dan Riccati solusi khusus; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil membaca model sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>B. Menyelesaikan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menyelesaikan secara tepat dalam rangkaian soal cerita getaran terpaksa. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai menyelesaikan — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok menyelesaikan dalam soal cerita getaran terpaksa</li>
    <li>Kerangka: Frobenius: selisih bulat memunculkan suku logaritma; kerangka kerja terkait: Frobenius: selisih bulat memunculkan suku logaritma</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah menyelesaikan, dibaca persis dalam pakem cabang Persamaan Diferensial: Cauchy-Euler coba x^m dan koefisien tak tentu kali x^ pangkat s. Istilah penyusunnya — menyelesaikan — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam soal cerita getaran terpaksa. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: Picard-Lindelöf: Lipschitz menjamin keunikan garis fase stabil. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks menyelesaikan.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada menyelesaikan, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang soal cerita getaran terpaksa yang memuat menyelesaikan: diketahui dan ditanyakan ditulis lebih dulu, pakem PDP parabolik-eliptik-hiperbolik, d'Alembert, dan prinsip maksimum diterapkan pada menyelesaikan baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada menyelesaikan diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada menyelesaikan, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam soal cerita getaran terpaksa. Ruang subbab sebelumnya ("Membaca model") dan subbab berikutnya ("Menafsirkan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Membaca model" sebagai bekal masuk; tanpa bekal itu, menyelesaikan kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Menafsirkan", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Persamaan Diferensial, pokok ini bertumpu pada pakem kriteria Hurwitz bagian real negatif dan Lyapunov V dot negatif dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada menyelesaikan ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (Picard-Lindelöf: Lipschitz menjamin keunikan garis fase stabil); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>C. Menafsirkan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menafsirkan secara tepat dalam rangkaian soal cerita getaran terpaksa. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok menafsirkan tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok menafsirkan dalam soal cerita getaran terpaksa</li>
    <li>Kerangka: Bessel, Legendre (Rodrigues), Hermite, Laguerre, dan Chebyshev; dimensi hitung terkait: Bessel, Legendre (Rodrigues), Hermite, Laguerre, dan Chebyshev</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah menafsirkan, dibaca persis dalam pakem cabang Persamaan Diferensial: Laplace pergeseran e pangkat as, fungsi tangga, dan delta Dirac. Unsur istilah yang menyusunnya (menafsirkan) diurai lebih dulu, sebab kekeliruan pada soal cerita getaran terpaksa umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: kriteria Hurwitz bagian real negatif dan Lyapunov V dot negatif. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks menafsirkan.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada menafsirkan, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang soal cerita getaran terpaksa yang memuat menafsirkan: diketahui dan ditanyakan ditulis lebih dulu, pakem Poincare-Bendixson bidang dua dan bifurkasi Hopf saddle-node diterapkan pada menafsirkan baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada menafsirkan diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada menafsirkan, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini soal cerita getaran terpaksa dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Menyelesaikan") dan subbab berikutnya ("Memeriksa") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Menyelesaikan" sebagai bekal masuk; tanpa bekal itu, menafsirkan kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Memeriksa", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Persamaan Diferensial, pokok ini bertumpu pada pakem matriks fundamental exp(At) dan Jordan memberi t e lambda t dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>D. Memeriksa</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu memeriksa secara tepat dalam rangkaian soal cerita getaran terpaksa. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai memeriksa — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok memeriksa dalam soal cerita getaran terpaksa</li>
    <li>Kerangka: Laplace pergeseran e pangkat as, fungsi tangga, dan delta Dirac; kerangka kerja terkait: Bessel, Legendre (Rodrigues), Hermite, Laguerre, dan Chebyshev</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti memeriksa sebagaimana dirumuskan pakem cabang Persamaan Diferensial: kriteria Hurwitz bagian real negatif dan Lyapunov V dot negatif. Pembaca dikenalkan pada kosakata pokoknya — memeriksa — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di soal cerita getaran terpaksa, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur memeriksa diringkas oleh pakem cabang berikut: Wronskian dan identitas Abel, variasi parameter, reduksi orde. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi memeriksa pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus memeriksa dari awal sampai akhir: rumusan soal, penerapan pakem Frobenius: selisih bulat memunculkan suku logaritma pada memeriksa, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data memeriksa yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang memeriksa dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam soal cerita getaran terpaksa. Ruang subbab sebelumnya ("Menafsirkan") dan subbab berikutnya ("Mencatat hasil") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Menafsirkan" sebagai bekal masuk; tanpa bekal itu, memeriksa kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Mencatat hasil", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Persamaan Diferensial ditopang oleh pakem Picard-Lindelöf: Lipschitz menjamin keunikan garis fase stabil; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil memeriksa sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>E. Mencatat hasil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu mencatat hasil secara tepat dalam rangkaian soal cerita getaran terpaksa. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil mencatat hasil dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mencatat hasil dalam soal cerita getaran terpaksa</li>
    <li>Kerangka: matriks fundamental exp(At) dan Jordan memberi t e lambda t; dimensi hitung terkait: Bessel, Legendre (Rodrigues), Hermite, Laguerre, dan Chebyshev</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah mencatat hasil, dibaca persis dalam pakem cabang Persamaan Diferensial: matriks fundamental exp(At) dan Jordan memberi t e lambda t. Unsur istilah yang menyusunnya (mencatat hasil) diurai lebih dulu, sebab kekeliruan pada soal cerita getaran terpaksa umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: kriteria Hurwitz bagian real negatif dan Lyapunov V dot negatif. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks mencatat hasil.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada mencatat hasil, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang soal cerita getaran terpaksa yang memuat mencatat hasil: diketahui dan ditanyakan ditulis lebih dulu, pakem Frobenius: selisih bulat memunculkan suku logaritma diterapkan pada mencatat hasil baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada mencatat hasil diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada mencatat hasil, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini soal cerita getaran terpaksa dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Memeriksa") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Memeriksa" sebagai bekal masuk; tanpa bekal itu, mencatat hasil kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal soal cerita getaran terpaksa untuk dipakai pada bab berikutnya, "Menaksir amplitudo resonansi". Pada peta cabang Persamaan Diferensial, pokok ini bertumpu pada pakem Cauchy-Euler coba x^m dan koefisien tak tentu kali x^ pangkat s dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 16: Menaksir amplitudo resonansi</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Persamaan Tak Homogen: Resonansi, Frekuensi Kritis, dan Solusi Khusus" (Bidang Matematika, cabang Persamaan Diferensial, kelompok 02. Persamaan Linier Orde Tinggi dan Metode Solusinya). Isi bab bergerak melalui contoh pembanding; Memeriksa kewajaran; Menyimpulkan; Mencatat hasil. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan menaksir amplitudo resonansi sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Contoh pembanding</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan contoh pembanding secara tepat dalam rangkaian menaksir amplitudo resonansi. Pada akhir subbab, pembaca sanggup membedakan contoh pembanding dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam menaksir amplitudo resonansi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok contoh pembanding dalam menaksir amplitudo resonansi</li>
    <li>Kerangka: kriteria Hurwitz bagian real negatif dan Lyapunov V dot negatif; dimensi hitung terkait: Laplace pergeseran e pangkat as, fungsi tangga, dan delta Dirac</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah contoh pembanding, dibaca persis dalam pakem cabang Persamaan Diferensial: Poincare-Bendixson bidang dua dan bifurkasi Hopf saddle-node. Unsur istilah yang menyusunnya (contoh pembanding) diurai lebih dulu, sebab kekeliruan pada menaksir amplitudo resonansi umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: Picard-Lindelöf: Lipschitz menjamin keunikan garis fase stabil. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks contoh pembanding.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada contoh pembanding, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang menaksir amplitudo resonansi yang memuat contoh pembanding: diketahui dan ditanyakan ditulis lebih dulu, pakem Bessel, Legendre (Rodrigues), Hermite, Laguerre, dan Chebyshev diterapkan pada contoh pembanding baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada contoh pembanding diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada contoh pembanding, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini menaksir amplitudo resonansi dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Memeriksa kewajaran") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, contoh pembanding meletakkan bekal bagi seluruh rangkaian menaksir amplitudo resonansi. Ke depan, hasilnya diteruskan ke "Memeriksa kewajaran", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Persamaan Diferensial, pokok ini bertumpu pada pakem Wronskian dan identitas Abel, variasi parameter, reduksi orde dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>B. Memeriksa kewajaran</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu memeriksa kewajaran secara tepat dalam rangkaian menaksir amplitudo resonansi. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok memeriksa kewajaran tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok memeriksa kewajaran dalam menaksir amplitudo resonansi</li>
    <li>Kerangka: Poincare-Bendixson bidang dua dan bifurkasi Hopf saddle-node; kerangka kerja terkait: Laplace pergeseran e pangkat as, fungsi tangga, dan delta Dirac</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti memeriksa kewajaran sebagaimana dirumuskan pakem cabang Persamaan Diferensial: Bernoulli substitusi v = y^(1-n) dan Riccati solusi khusus. Pembaca dikenalkan pada kosakata pokoknya — memeriksa kewajaran — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di menaksir amplitudo resonansi, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur memeriksa kewajaran diringkas oleh pakem cabang berikut: Wronskian dan identitas Abel, variasi parameter, reduksi orde. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi memeriksa kewajaran pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus memeriksa kewajaran dari awal sampai akhir: rumusan soal, penerapan pakem PDP parabolik-eliptik-hiperbolik, d'Alembert, dan prinsip maksimum pada memeriksa kewajaran, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data memeriksa kewajaran yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang memeriksa kewajaran dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam menaksir amplitudo resonansi. Ruang subbab sebelumnya ("Contoh pembanding") dan subbab berikutnya ("Menyimpulkan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Contoh pembanding" sebagai bekal masuk; tanpa bekal itu, memeriksa kewajaran kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Menyimpulkan", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Persamaan Diferensial ditopang oleh pakem Picard-Lindelöf: Lipschitz menjamin keunikan garis fase stabil; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil memeriksa kewajaran sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>C. Menyimpulkan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menyimpulkan secara tepat dalam rangkaian menaksir amplitudo resonansi. Pada akhir subbab, pembaca sanggup membedakan menyimpulkan dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam menaksir amplitudo resonansi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok menyimpulkan dalam menaksir amplitudo resonansi</li>
    <li>Kerangka: PDP parabolik-eliptik-hiperbolik, d'Alembert, dan prinsip maksimum; dimensi hitung terkait: Laplace pergeseran e pangkat as, fungsi tangga, dan delta Dirac</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti menyimpulkan sebagaimana dirumuskan pakem cabang Persamaan Diferensial: Frobenius: selisih bulat memunculkan suku logaritma. Pembaca dikenalkan pada kosakata pokoknya — menyimpulkan — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di menaksir amplitudo resonansi, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur menyimpulkan diringkas oleh pakem cabang berikut: Wronskian dan identitas Abel, variasi parameter, reduksi orde. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi menyimpulkan pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus menyimpulkan dari awal sampai akhir: rumusan soal, penerapan pakem Picard-Lindelöf: Lipschitz menjamin keunikan garis fase stabil pada menyimpulkan, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data menyimpulkan yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang menyimpulkan dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini menaksir amplitudo resonansi dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Memeriksa kewajaran") dan subbab berikutnya ("Mencatat hasil") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Memeriksa kewajaran" sebagai bekal masuk; tanpa bekal itu, menyimpulkan kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Mencatat hasil", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Persamaan Diferensial ditopang oleh pakem persamaan eksak turunan parsial M terhadap y = N terhadap x; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil menyimpulkan sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>D. Mencatat hasil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu mencatat hasil secara tepat dalam rangkaian menaksir amplitudo resonansi. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil mencatat hasil dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mencatat hasil dalam menaksir amplitudo resonansi</li>
    <li>Kerangka: persamaan eksak turunan parsial M terhadap y = N terhadap x; kerangka kerja terkait: matriks fundamental exp(At) dan Jordan memberi t e lambda t</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah mencatat hasil, dibaca persis dalam pakem cabang Persamaan Diferensial: matriks fundamental exp(At) dan Jordan memberi t e lambda t. Unsur istilah yang menyusunnya (mencatat hasil) diurai lebih dulu, sebab kekeliruan pada menaksir amplitudo resonansi umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: PDP parabolik-eliptik-hiperbolik, d'Alembert, dan prinsip maksimum. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks mencatat hasil.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada mencatat hasil, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang menaksir amplitudo resonansi yang memuat mencatat hasil: diketahui dan ditanyakan ditulis lebih dulu, pakem Poincare-Bendixson bidang dua dan bifurkasi Hopf saddle-node diterapkan pada mencatat hasil baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada mencatat hasil diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada mencatat hasil, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam menaksir amplitudo resonansi. Ruang subbab sebelumnya ("Menyimpulkan") dan subbab berikutnya ("Latihan menebak solusi khusus") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Menyimpulkan" sebagai bekal masuk; tanpa bekal itu, mencatat hasil kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Latihan menebak solusi khusus", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Persamaan Diferensial, pokok ini bertumpu pada pakem Frobenius: selisih bulat memunculkan suku logaritma dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>E. Latihan menebak solusi khusus</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan latihan menebak solusi khusus secara tepat dalam rangkaian menaksir amplitudo resonansi. Pada akhir subbab, pembaca sanggup membedakan latihan menebak solusi khusus dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam menaksir amplitudo resonansi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok latihan menebak solusi khusus dalam menaksir amplitudo resonansi</li>
    <li>Kerangka: Bernoulli substitusi v = y^(1-n) dan Riccati solusi khusus; dimensi hitung terkait: matriks fundamental exp(At) dan Jordan memberi t e lambda t</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah latihan menebak solusi khusus, dibaca persis dalam pakem cabang Persamaan Diferensial: Bernoulli substitusi v = y^(1-n) dan Riccati solusi khusus. Istilah penyusunnya — latihan menebak solusi khusus — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam menaksir amplitudo resonansi. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: Cauchy-Euler coba x^m dan koefisien tak tentu kali x^ pangkat s. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks latihan menebak solusi khusus.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada latihan menebak solusi khusus, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang menaksir amplitudo resonansi yang memuat latihan menebak solusi khusus: diketahui dan ditanyakan ditulis lebih dulu, pakem Poincare-Bendixson bidang dua dan bifurkasi Hopf saddle-node diterapkan pada latihan menebak solusi khusus baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada latihan menebak solusi khusus diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada latihan menebak solusi khusus, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam menaksir amplitudo resonansi. Ruang subbab sebelumnya ("Mencatat hasil") dan subbab berikutnya ("Memeriksa kasus resonansi") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mencatat hasil" sebagai bekal masuk; tanpa bekal itu, latihan menebak solusi khusus kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Memeriksa kasus resonansi", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Persamaan Diferensial, pokok ini bertumpu pada pakem kriteria Hurwitz bagian real negatif dan Lyapunov V dot negatif dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada latihan menebak solusi khusus ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (Cauchy-Euler coba x^m dan koefisien tak tentu kali x^ pangkat s); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>F. Memeriksa kasus resonansi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu memeriksa kasus resonansi secara tepat dalam rangkaian menaksir amplitudo resonansi. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok memeriksa kasus resonansi tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok memeriksa kasus resonansi dalam menaksir amplitudo resonansi</li>
    <li>Kerangka: Picard-Lindelöf: Lipschitz menjamin keunikan garis fase stabil; kerangka kerja terkait: matriks fundamental exp(At) dan Jordan memberi t e lambda t</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah memeriksa kasus resonansi, dibaca persis dalam pakem cabang Persamaan Diferensial: Bessel, Legendre (Rodrigues), Hermite, Laguerre, dan Chebyshev. Unsur istilah yang menyusunnya (memeriksa kasus resonansi) diurai lebih dulu, sebab kekeliruan pada menaksir amplitudo resonansi umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: kriteria Hurwitz bagian real negatif dan Lyapunov V dot negatif. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks memeriksa kasus resonansi.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada memeriksa kasus resonansi, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang menaksir amplitudo resonansi yang memuat memeriksa kasus resonansi: diketahui dan ditanyakan ditulis lebih dulu, pakem Wronskian dan identitas Abel, variasi parameter, reduksi orde diterapkan pada memeriksa kasus resonansi baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada memeriksa kasus resonansi diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada memeriksa kasus resonansi, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam menaksir amplitudo resonansi. Ruang subbab sebelumnya ("Latihan menebak solusi khusus") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Latihan menebak solusi khusus" sebagai bekal masuk; tanpa bekal itu, memeriksa kasus resonansi kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal menaksir amplitudo resonansi untuk dipakai pada bab berikutnya, "Resonansi dan batas aman". Pada peta cabang Persamaan Diferensial, pokok ini bertumpu pada pakem Cauchy-Euler coba x^m dan koefisien tak tentu kali x^ pangkat s dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 17: Resonansi dan batas aman</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Persamaan Tak Homogen: Resonansi, Frekuensi Kritis, dan Solusi Khusus" (Bidang Matematika, cabang Persamaan Diferensial, kelompok 02. Persamaan Linier Orde Tinggi dan Metode Solusinya). Isi bab bergerak melalui contoh kasus; Memeriksa hasil; Menyimpulkan; Mencatat hasil. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan resonansi dan batas aman sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Contoh kasus</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan contoh kasus secara tepat dalam rangkaian resonansi dan batas aman. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil contoh kasus dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok contoh kasus dalam resonansi dan batas aman</li>
    <li>Kerangka: Wronskian dan identitas Abel, variasi parameter, reduksi orde; dimensi hitung terkait: kriteria Hurwitz bagian real negatif dan Lyapunov V dot negatif</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti contoh kasus sebagaimana dirumuskan pakem cabang Persamaan Diferensial: Wronskian dan identitas Abel, variasi parameter, reduksi orde. Unsur istilah yang menyusunnya (contoh kasus) diurai lebih dulu, sebab kekeliruan pada resonansi dan batas aman umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur contoh kasus diringkas oleh pakem cabang berikut: PDP parabolik-eliptik-hiperbolik, d'Alembert, dan prinsip maksimum. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi contoh kasus pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus contoh kasus dari awal sampai akhir: rumusan soal, penerapan pakem persamaan eksak turunan parsial M terhadap y = N terhadap x pada contoh kasus, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data contoh kasus yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang contoh kasus dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini resonansi dan batas aman dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Memeriksa hasil") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, contoh kasus meletakkan bekal bagi seluruh rangkaian resonansi dan batas aman. Ke depan, hasilnya diteruskan ke "Memeriksa hasil", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Persamaan Diferensial ditopang oleh pakem Bessel, Legendre (Rodrigues), Hermite, Laguerre, dan Chebyshev; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil contoh kasus sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>B. Memeriksa hasil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu memeriksa hasil secara tepat dalam rangkaian resonansi dan batas aman. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai memeriksa hasil — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok memeriksa hasil dalam resonansi dan batas aman</li>
    <li>Kerangka: Cauchy-Euler coba x^m dan koefisien tak tentu kali x^ pangkat s; kerangka kerja terkait: kriteria Hurwitz bagian real negatif dan Lyapunov V dot negatif</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: memeriksa hasil dipahami mengikuti pakem cabang Persamaan Diferensial — kriteria Hurwitz bagian real negatif dan Lyapunov V dot negatif. Pembaca dikenalkan pada kosakata pokoknya — memeriksa hasil — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di resonansi dan batas aman, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada memeriksa hasil bertumpu pada pakem cabang ini: Bernoulli substitusi v = y^(1-n) dan Riccati solusi khusus. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal memeriksa hasil dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi resonansi dan batas aman diambil kasus yang memuat memeriksa hasil, lalu memeriksa hasil dikerjakan mengikuti pakem persamaan eksak turunan parsial M terhadap y = N terhadap x sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data memeriksa hasil dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga memeriksa hasil harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam resonansi dan batas aman. Ruang subbab sebelumnya ("Contoh kasus") dan subbab berikutnya ("Menyimpulkan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Contoh kasus" sebagai bekal masuk; tanpa bekal itu, memeriksa hasil kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Menyimpulkan", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Persamaan Diferensial, subbab ini menempati simpul yang menghubungkan resonansi dan batas aman dengan pakem Picard-Lindelöf: Lipschitz menjamin keunikan garis fase stabil; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada memeriksa hasil, kekeliruan khas pembaca adalah tertukar antara memeriksa hasil dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>C. Menyimpulkan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menyimpulkan secara tepat dalam rangkaian resonansi dan batas aman. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil menyimpulkan dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok menyimpulkan dalam resonansi dan batas aman</li>
    <li>Kerangka: Frobenius: selisih bulat memunculkan suku logaritma; dimensi hitung terkait: kriteria Hurwitz bagian real negatif dan Lyapunov V dot negatif</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: menyimpulkan dipahami mengikuti pakem cabang Persamaan Diferensial — Laplace pergeseran e pangkat as, fungsi tangga, dan delta Dirac. Unsur istilah yang menyusunnya (menyimpulkan) diurai lebih dulu, sebab kekeliruan pada resonansi dan batas aman umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada menyimpulkan bertumpu pada pakem cabang ini: PDP parabolik-eliptik-hiperbolik, d'Alembert, dan prinsip maksimum. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal menyimpulkan dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi resonansi dan batas aman diambil kasus yang memuat menyimpulkan, lalu menyimpulkan dikerjakan mengikuti pakem persamaan eksak turunan parsial M terhadap y = N terhadap x sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data menyimpulkan dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga menyimpulkan harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam resonansi dan batas aman. Ruang subbab sebelumnya ("Memeriksa hasil") dan subbab berikutnya ("Mencatat hasil") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Memeriksa hasil" sebagai bekal masuk; tanpa bekal itu, menyimpulkan kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Mencatat hasil", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Persamaan Diferensial, subbab ini menempati simpul yang menghubungkan resonansi dan batas aman dengan pakem Wronskian dan identitas Abel, variasi parameter, reduksi orde; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>D. Mencatat hasil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu mencatat hasil secara tepat dalam rangkaian resonansi dan batas aman. Pada akhir subbab, pembaca sanggup membedakan mencatat hasil dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam resonansi dan batas aman.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mencatat hasil dalam resonansi dan batas aman</li>
    <li>Kerangka: Bessel, Legendre (Rodrigues), Hermite, Laguerre, dan Chebyshev; kerangka kerja terkait: Poincare-Bendixson bidang dua dan bifurkasi Hopf saddle-node</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti mencatat hasil sebagaimana dirumuskan pakem cabang Persamaan Diferensial: PDP parabolik-eliptik-hiperbolik, d'Alembert, dan prinsip maksimum. Unsur istilah yang menyusunnya (mencatat hasil) diurai lebih dulu, sebab kekeliruan pada resonansi dan batas aman umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur mencatat hasil diringkas oleh pakem cabang berikut: persamaan eksak turunan parsial M terhadap y = N terhadap x. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi mencatat hasil pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus mencatat hasil dari awal sampai akhir: rumusan soal, penerapan pakem Laplace pergeseran e pangkat as, fungsi tangga, dan delta Dirac pada mencatat hasil, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data mencatat hasil yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang mencatat hasil dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini resonansi dan batas aman dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Menyimpulkan") dan subbab berikutnya ("Memeriksa kasus resonansi") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Menyimpulkan" sebagai bekal masuk; tanpa bekal itu, mencatat hasil kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Memeriksa kasus resonansi", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Persamaan Diferensial ditopang oleh pakem matriks fundamental exp(At) dan Jordan memberi t e lambda t; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil mencatat hasil sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada mencatat hasil rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam resonansi dan batas aman. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem persamaan eksak turunan parsial M terhadap y = N terhadap x, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>E. Memeriksa kasus resonansi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu memeriksa kasus resonansi secara tepat dalam rangkaian resonansi dan batas aman. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai memeriksa kasus resonansi — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok memeriksa kasus resonansi dalam resonansi dan batas aman</li>
    <li>Kerangka: Laplace pergeseran e pangkat as, fungsi tangga, dan delta Dirac; dimensi hitung terkait: Poincare-Bendixson bidang dua dan bifurkasi Hopf saddle-node</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah memeriksa kasus resonansi, dibaca persis dalam pakem cabang Persamaan Diferensial: persamaan eksak turunan parsial M terhadap y = N terhadap x. Pembaca dikenalkan pada kosakata pokoknya — memeriksa kasus resonansi — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di resonansi dan batas aman, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: Laplace pergeseran e pangkat as, fungsi tangga, dan delta Dirac. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks memeriksa kasus resonansi.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada memeriksa kasus resonansi, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang resonansi dan batas aman yang memuat memeriksa kasus resonansi: diketahui dan ditanyakan ditulis lebih dulu, pakem matriks fundamental exp(At) dan Jordan memberi t e lambda t diterapkan pada memeriksa kasus resonansi baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada memeriksa kasus resonansi diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada memeriksa kasus resonansi, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam resonansi dan batas aman. Ruang subbab sebelumnya ("Mencatat hasil") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mencatat hasil" sebagai bekal masuk; tanpa bekal itu, memeriksa kasus resonansi kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal resonansi dan batas aman untuk dipakai pada bab berikutnya, "Kajian kasus beban berulang pada balok". Pada peta cabang Persamaan Diferensial, pokok ini bertumpu pada pakem Picard-Lindelöf: Lipschitz menjamin keunikan garis fase stabil dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 18: Kajian kasus beban berulang pada balok</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Persamaan Tak Homogen: Resonansi, Frekuensi Kritis, dan Solusi Khusus" (Bidang Matematika, cabang Persamaan Diferensial, kelompok 02. Persamaan Linier Orde Tinggi dan Metode Solusinya). Isi bab bergerak melalui membaca data; Menyelesaikan; Menyimpulkan; Menyusun laporan. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan kajian kasus beban berulang pada balok sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Membaca data</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu membaca data secara tepat dalam rangkaian kajian kasus beban berulang pada balok. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai membaca data — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok membaca data dalam kajian kasus beban berulang pada balok</li>
    <li>Kerangka: matriks fundamental exp(At) dan Jordan memberi t e lambda t; dimensi hitung terkait: Poincare-Bendixson bidang dua dan bifurkasi Hopf saddle-node</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah membaca data, dibaca persis dalam pakem cabang Persamaan Diferensial: matriks fundamental exp(At) dan Jordan memberi t e lambda t. Unsur istilah yang menyusunnya (membaca data) diurai lebih dulu, sebab kekeliruan pada kajian kasus beban berulang pada balok umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: Frobenius: selisih bulat memunculkan suku logaritma. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks membaca data.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada membaca data, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang kajian kasus beban berulang pada balok yang memuat membaca data: diketahui dan ditanyakan ditulis lebih dulu, pakem kriteria Hurwitz bagian real negatif dan Lyapunov V dot negatif diterapkan pada membaca data baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada membaca data diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada membaca data, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam kajian kasus beban berulang pada balok. Ruang subbab berikutnya ("Menyelesaikan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, membaca data meletakkan bekal bagi seluruh rangkaian kajian kasus beban berulang pada balok. Ke depan, hasilnya diteruskan ke "Menyelesaikan", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Persamaan Diferensial, pokok ini bertumpu pada pakem Wronskian dan identitas Abel, variasi parameter, reduksi orde dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>B. Menyelesaikan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menyelesaikan secara tepat dalam rangkaian kajian kasus beban berulang pada balok. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil menyelesaikan dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok menyelesaikan dalam kajian kasus beban berulang pada balok</li>
    <li>Kerangka: kriteria Hurwitz bagian real negatif dan Lyapunov V dot negatif; kerangka kerja terkait: PDP parabolik-eliptik-hiperbolik, d'Alembert, dan prinsip maksimum</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti menyelesaikan sebagaimana dirumuskan pakem cabang Persamaan Diferensial: Bessel, Legendre (Rodrigues), Hermite, Laguerre, dan Chebyshev. Unsur istilah yang menyusunnya (menyelesaikan) diurai lebih dulu, sebab kekeliruan pada kajian kasus beban berulang pada balok umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur menyelesaikan diringkas oleh pakem cabang berikut: Picard-Lindelöf: Lipschitz menjamin keunikan garis fase stabil. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi menyelesaikan pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus menyelesaikan dari awal sampai akhir: rumusan soal, penerapan pakem Bernoulli substitusi v = y^(1-n) dan Riccati solusi khusus pada menyelesaikan, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data menyelesaikan yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang menyelesaikan dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam kajian kasus beban berulang pada balok. Ruang subbab sebelumnya ("Membaca data") dan subbab berikutnya ("Menyimpulkan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Membaca data" sebagai bekal masuk; tanpa bekal itu, menyelesaikan kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Menyimpulkan", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Persamaan Diferensial ditopang oleh pakem Wronskian dan identitas Abel, variasi parameter, reduksi orde; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil menyelesaikan sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada menyelesaikan rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam kajian kasus beban berulang pada balok. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem Picard-Lindelöf: Lipschitz menjamin keunikan garis fase stabil, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>C. Menyimpulkan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menyimpulkan secara tepat dalam rangkaian kajian kasus beban berulang pada balok. Pada akhir subbab, pembaca sanggup membedakan menyimpulkan dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam kajian kasus beban berulang pada balok.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok menyimpulkan dalam kajian kasus beban berulang pada balok</li>
    <li>Kerangka: Poincare-Bendixson bidang dua dan bifurkasi Hopf saddle-node; dimensi hitung terkait: PDP parabolik-eliptik-hiperbolik, d'Alembert, dan prinsip maksimum</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah menyimpulkan, dibaca persis dalam pakem cabang Persamaan Diferensial: kriteria Hurwitz bagian real negatif dan Lyapunov V dot negatif. Pembaca dikenalkan pada kosakata pokoknya — menyimpulkan — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di kajian kasus beban berulang pada balok, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem cabang berikut: PDP parabolik-eliptik-hiperbolik, d'Alembert, dan prinsip maksimum. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks menyimpulkan.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada menyimpulkan, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang kajian kasus beban berulang pada balok yang memuat menyimpulkan: diketahui dan ditanyakan ditulis lebih dulu, pakem Bernoulli substitusi v = y^(1-n) dan Riccati solusi khusus diterapkan pada menyimpulkan baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada menyimpulkan diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada menyimpulkan, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam kajian kasus beban berulang pada balok. Ruang subbab sebelumnya ("Menyelesaikan") dan subbab berikutnya ("Menyusun laporan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Menyelesaikan" sebagai bekal masuk; tanpa bekal itu, menyimpulkan kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Menyusun laporan", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Persamaan Diferensial, pokok ini bertumpu pada pakem Frobenius: selisih bulat memunculkan suku logaritma dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>D. Menyusun laporan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menyusun laporan secara tepat dalam rangkaian kajian kasus beban berulang pada balok. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai menyusun laporan — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok menyusun laporan dalam kajian kasus beban berulang pada balok</li>
    <li>Kerangka: PDP parabolik-eliptik-hiperbolik, d'Alembert, dan prinsip maksimum; kerangka kerja terkait: PDP parabolik-eliptik-hiperbolik, d'Alembert, dan prinsip maksimum</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti menyusun laporan sebagaimana dirumuskan pakem cabang Persamaan Diferensial: Picard-Lindelöf: Lipschitz menjamin keunikan garis fase stabil. Istilah penyusunnya — menyusun laporan — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam kajian kasus beban berulang pada balok. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur menyusun laporan diringkas oleh pakem cabang berikut: persamaan eksak turunan parsial M terhadap y = N terhadap x. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi menyusun laporan pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus menyusun laporan dari awal sampai akhir: rumusan soal, penerapan pakem matriks fundamental exp(At) dan Jordan memberi t e lambda t pada menyusun laporan, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data menyusun laporan yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang menyusun laporan dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini kajian kasus beban berulang pada balok dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Menyimpulkan") dan subbab berikutnya ("Mencatat hasil") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Menyimpulkan" sebagai bekal masuk; tanpa bekal itu, menyusun laporan kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Mencatat hasil", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Persamaan Diferensial ditopang oleh pakem Cauchy-Euler coba x^m dan koefisien tak tentu kali x^ pangkat s; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil menyusun laporan sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada menyusun laporan rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam kajian kasus beban berulang pada balok. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem persamaan eksak turunan parsial M terhadap y = N terhadap x, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>E. Mencatat hasil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu mencatat hasil secara tepat dalam rangkaian kajian kasus beban berulang pada balok. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok mencatat hasil tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mencatat hasil dalam kajian kasus beban berulang pada balok</li>
    <li>Kerangka: persamaan eksak turunan parsial M terhadap y = N terhadap x; dimensi hitung terkait: persamaan eksak turunan parsial M terhadap y = N terhadap x</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti mencatat hasil sebagaimana dirumuskan pakem cabang Persamaan Diferensial: Picard-Lindelöf: Lipschitz menjamin keunikan garis fase stabil. Pembaca dikenalkan pada kosakata pokoknya — mencatat hasil — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di kajian kasus beban berulang pada balok, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur mencatat hasil diringkas oleh pakem cabang berikut: Cauchy-Euler coba x^m dan koefisien tak tentu kali x^ pangkat s. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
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
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam kajian kasus beban berulang pada balok. Ruang subbab sebelumnya ("Menyusun laporan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Menyusun laporan" sebagai bekal masuk; tanpa bekal itu, mencatat hasil kehilangan titik berangkatnya. Sebagai subbab penutup, pokok ini menjadi bekal akhir buku dan jembatan ke buku lain dalam kelompok 02. Persamaan Linier Orde Tinggi dan Metode Solusinya. Kedudukan subbab ini pada cabang Persamaan Diferensial ditopang oleh pakem Bessel, Legendre (Rodrigues), Hermite, Laguerre, dan Chebyshev; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil mencatat hasil sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada mencatat hasil rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam kajian kasus beban berulang pada balok. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem Cauchy-Euler coba x^m dan koefisien tak tentu kali x^ pangkat s, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

</details>
