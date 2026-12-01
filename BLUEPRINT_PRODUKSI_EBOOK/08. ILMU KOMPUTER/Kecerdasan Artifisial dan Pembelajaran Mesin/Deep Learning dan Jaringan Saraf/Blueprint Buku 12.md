<h1>Jaringan Saraf: Perceptron hingga Backpropagation</h1>

<h2>Daftar Bab Buku 12</h2>

<p><strong>Batas Cakupan:</strong> Jaringan saraf (perceptron, sigmoid, ReLU; forward/backward; backpropagation; gradient descent; overfitting, dropout); aplikasi (klasifikasi, regresi). TIDAK membahas CNN/RNN (dibahas di Buku 13)</p>

<details>
<summary><h2>Bab 1: Peta dan kedudukan bahasan: jaringan Saraf: Perceptron hingga Backpropagation</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Jaringan Saraf: Perceptron hingga Backpropagation" (Bidang Ilmu Komputer, cabang Kecerdasan Artifisial dan Pembelajaran Mesin, kelompok Deep Learning dan Jaringan Saraf). Isi bab bergerak melalui pengertian peta dan kedudukan bahasan buku ini dan kedudukannya dalam bab ini; Bukti, data, dan contoh pendukung peta dan kedudukan bahasan buku ini; Penerapan peta dan kedudukan bahasan buku ini pada kasus nyata; Batas keabsahan dan kegagalan model peta dan kedudukan bahasan buku ini. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan peta dan kedudukan bahasan: jaringan Saraf: Perceptron hingga Backpropagation sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian peta dan kedudukan bahasan buku ini dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: jaringan Saraf: Perceptron hingga Backpropagation. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok peta tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian peta dalam peta dan kedudukan bahasan: jaringan Saraf: Perceptron hingga Backpropagation</li>
    <li>Pokok kedudukan bahasan buku ini pada subbab ini</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: Adam dan SGD adalah pengoptimal pelatihan jaringan; dimensi hitung terkait: LSTM dan GRU menangani data berurutan</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah peta dan kedudukan bahasan buku ini, dibaca persis dalam pakem kelompok Deep Learning dan Jaringan Saraf: aturan rantai menggerakkan backpropagation. Unsur istilah yang menyusunnya (peta; kedudukan bahasan buku ini) diurai lebih dulu, sebab kekeliruan pada peta dan kedudukan bahasan: jaringan Saraf: Perceptron hingga Backpropagation umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: Adam dan SGD adalah pengoptimal pelatihan jaringan. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks peta dan kedudukan bahasan buku ini.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada peta dan kedudukan bahasan buku ini, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang peta dan kedudukan bahasan: jaringan Saraf: Perceptron hingga Backpropagation yang memuat peta: diketahui dan ditanyakan ditulis lebih dulu, pakem bobot bersama CNN memangkas jumlah parameter diterapkan pada peta dan kedudukan bahasan buku ini baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada peta diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada peta dan kedudukan bahasan buku ini, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini peta dan kedudukan bahasan: jaringan Saraf: Perceptron hingga Backpropagation dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, peta dan kedudukan bahasan buku ini meletakkan bekal bagi seluruh rangkaian peta dan kedudukan bahasan: jaringan Saraf: Perceptron hingga Backpropagation. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung peta dan kedudukan bahasan buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kecerdasan Artifisial dan Pembelajaran Mesin, pokok ini bertumpu pada pakem fitur dipelajari hierarkis dari garis sampai objek dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung peta dan kedudukan bahasan buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: jaringan Saraf: Perceptron hingga Backpropagation. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok peta tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam peta dan kedudukan bahasan: jaringan Saraf: Perceptron hingga Backpropagation</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung peta pada subbab ini</li>
    <li>Kerangka: bobot bersama CNN memangkas jumlah parameter; kerangka kerja terkait: aturan rantai menggerakkan backpropagation</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti peta dan kedudukan bahasan buku ini sebagaimana dirumuskan pakem kelompok Deep Learning dan Jaringan Saraf: aturan rantai menggerakkan backpropagation. Pembaca dikenalkan pada kosakata pokoknya — peta; kedudukan bahasan buku ini — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di peta dan kedudukan bahasan: jaringan Saraf: Perceptron hingga Backpropagation, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur peta dan kedudukan bahasan buku ini diringkas oleh pakem kelompok berikut: Adam dan SGD adalah pengoptimal pelatihan jaringan. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi peta dan kedudukan bahasan buku ini pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus peta dari awal sampai akhir: rumusan soal, penerapan pakem bobot bersama CNN memangkas jumlah parameter pada peta dan kedudukan bahasan buku ini, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data peta yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang peta dan kedudukan bahasan buku ini dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini peta dan kedudukan bahasan: jaringan Saraf: Perceptron hingga Backpropagation dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pengertian peta dan kedudukan bahasan buku ini dan kedudukannya dalam bab ini") dan subbab berikutnya ("Penerapan peta dan kedudukan bahasan buku ini pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian peta dan kedudukan bahasan buku ini dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, peta dan kedudukan bahasan buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan peta dan kedudukan bahasan buku ini pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kecerdasan Artifisial dan Pembelajaran Mesin ditopang oleh pakem dropout dan normalisasi batch menahan overfitting; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil peta dan kedudukan bahasan buku ini sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>C. Penerapan peta dan kedudukan bahasan buku ini pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: jaringan Saraf: Perceptron hingga Backpropagation. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil peta dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan peta dalam peta dan kedudukan bahasan: jaringan Saraf: Perceptron hingga Backpropagation</li>
    <li>Pokok kedudukan bahasan buku ini pada kasus nyata pada subbab ini</li>
    <li>Kerangka: aturan rantai menggerakkan backpropagation; dimensi hitung terkait: dropout dan normalisasi batch menahan overfitting</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti peta dan kedudukan bahasan buku ini sebagaimana dirumuskan pakem kelompok Deep Learning dan Jaringan Saraf: Adam dan SGD adalah pengoptimal pelatihan jaringan. Unsur istilah yang menyusunnya (peta; kedudukan bahasan buku ini) diurai lebih dulu, sebab kekeliruan pada peta dan kedudukan bahasan: jaringan Saraf: Perceptron hingga Backpropagation umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur peta dan kedudukan bahasan buku ini diringkas oleh pakem kelompok berikut: aturan rantai menggerakkan backpropagation. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi peta dan kedudukan bahasan buku ini pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus peta dari awal sampai akhir: rumusan soal, penerapan pakem fitur dipelajari hierarkis dari garis sampai objek pada peta dan kedudukan bahasan buku ini, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data peta yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang peta dan kedudukan bahasan buku ini dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam peta dan kedudukan bahasan: jaringan Saraf: Perceptron hingga Backpropagation. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung peta dan kedudukan bahasan buku ini") dan subbab berikutnya ("Batas keabsahan dan kegagalan model peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung peta dan kedudukan bahasan buku ini" sebagai bekal masuk; tanpa bekal itu, peta dan kedudukan bahasan buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model peta dan kedudukan bahasan buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kecerdasan Artifisial dan Pembelajaran Mesin ditopang oleh pakem LSTM dan GRU menangani data berurutan; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil peta dan kedudukan bahasan buku ini sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada peta dan kedudukan bahasan buku ini rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam peta dan kedudukan bahasan: jaringan Saraf: Perceptron hingga Backpropagation. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem aturan rantai menggerakkan backpropagation, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>D. Batas keabsahan dan kegagalan model peta dan kedudukan bahasan buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: jaringan Saraf: Perceptron hingga Backpropagation. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai peta — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam peta dan kedudukan bahasan: jaringan Saraf: Perceptron hingga Backpropagation</li>
    <li>Pokok kegagalan model peta pada subbab ini</li>
    <li>Pokok kedudukan bahasan buku ini pada subbab ini</li>
    <li>Kerangka: LSTM dan GRU menangani data berurutan; dimensi hitung terkait: aturan rantai menggerakkan backpropagation</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: peta dan kedudukan bahasan buku ini dipahami mengikuti pakem kelompok Deep Learning dan Jaringan Saraf — Adam dan SGD adalah pengoptimal pelatihan jaringan. Unsur istilah yang menyusunnya (peta; kedudukan bahasan buku ini) diurai lebih dulu, sebab kekeliruan pada peta dan kedudukan bahasan: jaringan Saraf: Perceptron hingga Backpropagation umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada peta dan kedudukan bahasan buku ini bertumpu pada pakem kelompok ini: aturan rantai menggerakkan backpropagation. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal peta dan kedudukan bahasan buku ini dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi peta dan kedudukan bahasan: jaringan Saraf: Perceptron hingga Backpropagation diambil kasus yang memuat peta, lalu peta dan kedudukan bahasan buku ini dikerjakan mengikuti pakem bobot bersama CNN memangkas jumlah parameter sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data peta dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga peta dan kedudukan bahasan buku ini harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam peta dan kedudukan bahasan: jaringan Saraf: Perceptron hingga Backpropagation. Ruang subbab sebelumnya ("Penerapan peta dan kedudukan bahasan buku ini pada kasus nyata") dan subbab berikutnya ("Pertanyaan terbuka terkait peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan peta dan kedudukan bahasan buku ini pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, peta dan kedudukan bahasan buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait peta dan kedudukan bahasan buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kecerdasan Artifisial dan Pembelajaran Mesin, subbab ini menempati simpul yang menghubungkan peta dan kedudukan bahasan: jaringan Saraf: Perceptron hingga Backpropagation dengan pakem dropout dan normalisasi batch menahan overfitting; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>E. Pertanyaan terbuka terkait peta dan kedudukan bahasan buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: jaringan Saraf: Perceptron hingga Backpropagation. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil peta dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait peta dalam peta dan kedudukan bahasan: jaringan Saraf: Perceptron hingga Backpropagation</li>
    <li>Pokok kedudukan bahasan buku ini pada subbab ini</li>
    <li>Kerangka: fitur dipelajari hierarkis dari garis sampai objek; kerangka kerja terkait: bobot bersama CNN memangkas jumlah parameter</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti peta dan kedudukan bahasan buku ini sebagaimana dirumuskan pakem kelompok Deep Learning dan Jaringan Saraf: Adam dan SGD adalah pengoptimal pelatihan jaringan. Istilah penyusunnya — peta; kedudukan bahasan buku ini — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam peta dan kedudukan bahasan: jaringan Saraf: Perceptron hingga Backpropagation. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur peta dan kedudukan bahasan buku ini diringkas oleh pakem kelompok berikut: aturan rantai menggerakkan backpropagation. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi peta dan kedudukan bahasan buku ini pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus peta dari awal sampai akhir: rumusan soal, penerapan pakem dropout dan normalisasi batch menahan overfitting pada peta dan kedudukan bahasan buku ini, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data peta yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang peta dan kedudukan bahasan buku ini dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini peta dan kedudukan bahasan: jaringan Saraf: Perceptron hingga Backpropagation dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model peta dan kedudukan bahasan buku ini") dan subbab berikutnya ("Sejarah singkat pemahaman tentang peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model peta dan kedudukan bahasan buku ini" sebagai bekal masuk; tanpa bekal itu, peta dan kedudukan bahasan buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang peta dan kedudukan bahasan buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kecerdasan Artifisial dan Pembelajaran Mesin ditopang oleh pakem LSTM dan GRU menangani data berurutan; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil peta dan kedudukan bahasan buku ini sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>F. Sejarah singkat pemahaman tentang peta dan kedudukan bahasan buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: jaringan Saraf: Perceptron hingga Backpropagation. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai peta — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang peta dalam peta dan kedudukan bahasan: jaringan Saraf: Perceptron hingga Backpropagation</li>
    <li>Pokok kedudukan bahasan buku ini pada subbab ini</li>
    <li>Kerangka: fitur dipelajari hierarkis dari garis sampai objek; dimensi hitung terkait: dropout dan normalisasi batch menahan overfitting</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti peta dan kedudukan bahasan buku ini sebagaimana dirumuskan pakem kelompok Deep Learning dan Jaringan Saraf: aturan rantai menggerakkan backpropagation. Pembaca dikenalkan pada kosakata pokoknya — peta; kedudukan bahasan buku ini — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di peta dan kedudukan bahasan: jaringan Saraf: Perceptron hingga Backpropagation, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur peta dan kedudukan bahasan buku ini diringkas oleh pakem kelompok berikut: Adam dan SGD adalah pengoptimal pelatihan jaringan. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi peta dan kedudukan bahasan buku ini pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus peta dari awal sampai akhir: rumusan soal, penerapan pakem fitur dipelajari hierarkis dari garis sampai objek pada peta dan kedudukan bahasan buku ini, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data peta yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang peta dan kedudukan bahasan buku ini dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam peta dan kedudukan bahasan: jaringan Saraf: Perceptron hingga Backpropagation. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait peta dan kedudukan bahasan buku ini") dan subbab berikutnya ("Sintesis sementara mengenai peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait peta dan kedudukan bahasan buku ini" sebagai bekal masuk; tanpa bekal itu, peta dan kedudukan bahasan buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai peta dan kedudukan bahasan buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kecerdasan Artifisial dan Pembelajaran Mesin ditopang oleh pakem bobot bersama CNN memangkas jumlah parameter; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil peta dan kedudukan bahasan buku ini sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>G. Sintesis sementara mengenai peta dan kedudukan bahasan buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: jaringan Saraf: Perceptron hingga Backpropagation. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai peta — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai peta dalam peta dan kedudukan bahasan: jaringan Saraf: Perceptron hingga Backpropagation</li>
    <li>Pokok kedudukan bahasan buku ini pada subbab ini</li>
    <li>Kerangka: dropout dan normalisasi batch menahan overfitting; kerangka kerja terkait: fitur dipelajari hierarkis dari garis sampai objek</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: peta dan kedudukan bahasan buku ini dipahami mengikuti pakem kelompok Deep Learning dan Jaringan Saraf — Adam dan SGD adalah pengoptimal pelatihan jaringan. Pembaca dikenalkan pada kosakata pokoknya — peta; kedudukan bahasan buku ini — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di peta dan kedudukan bahasan: jaringan Saraf: Perceptron hingga Backpropagation, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada peta dan kedudukan bahasan buku ini bertumpu pada pakem kelompok ini: aturan rantai menggerakkan backpropagation. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal peta dan kedudukan bahasan buku ini dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi peta dan kedudukan bahasan: jaringan Saraf: Perceptron hingga Backpropagation diambil kasus yang memuat peta, lalu peta dan kedudukan bahasan buku ini dikerjakan mengikuti pakem dropout dan normalisasi batch menahan overfitting sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data peta dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga peta dan kedudukan bahasan buku ini harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam peta dan kedudukan bahasan: jaringan Saraf: Perceptron hingga Backpropagation. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang peta dan kedudukan bahasan buku ini" sebagai bekal masuk; tanpa bekal itu, peta dan kedudukan bahasan buku ini kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal peta dan kedudukan bahasan: jaringan Saraf: Perceptron hingga Backpropagation untuk dipakai pada bab berikutnya, "Sejarah perkembangan pemahaman tentang jaringan saraf (perceptron, sigmoid, ReLU". Dalam susunan cabang Kecerdasan Artifisial dan Pembelajaran Mesin, subbab ini menempati simpul yang menghubungkan peta dan kedudukan bahasan: jaringan Saraf: Perceptron hingga Backpropagation dengan pakem LSTM dan GRU menangani data berurutan; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 2: Sejarah perkembangan pemahaman tentang jaringan saraf (perceptron, sigmoid, ReLU</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Jaringan Saraf: Perceptron hingga Backpropagation" (Bidang Ilmu Komputer, cabang Kecerdasan Artifisial dan Pembelajaran Mesin, kelompok Deep Learning dan Jaringan Saraf). Isi bab bergerak melalui bukti, data, dan contoh pendukung jaringan saraf (perceptron, sigmoid, ReLU; Salah tafsir yang lazim mengenai jaringan saraf (perceptron, sigmoid, ReLU; Pertanyaan terbuka terkait jaringan saraf (perceptron, sigmoid, ReLU; Sejarah singkat pemahaman tentang jaringan saraf (perceptron, sigmoid, ReLU. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan sejarah perkembangan pemahaman tentang jaringan saraf (perceptron, sigmoid, ReLU sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Bukti, data, dan contoh pendukung jaringan saraf (perceptron, sigmoid, ReLU</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan jaringan saraf (perceptron, sigmoid, ReLU secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang jaringan saraf (perceptron, sigmoid, ReLU. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai jaringan saraf (perceptron — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam sejarah perkembangan pemahaman tentang jaringan saraf (perceptron, sigmoid, ReLU</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung jaringan saraf (perceptron pada subbab ini</li>
    <li>Kerangka: bobot bersama CNN memangkas jumlah parameter; dimensi hitung terkait: fitur dipelajari hierarkis dari garis sampai objek</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah jaringan saraf (perceptron, sigmoid, ReLU, dibaca persis dalam pakem kelompok Deep Learning dan Jaringan Saraf: Adam dan SGD adalah pengoptimal pelatihan jaringan. Unsur istilah yang menyusunnya (jaringan saraf (perceptron; sigmoid; reLU) diurai lebih dulu, sebab kekeliruan pada sejarah perkembangan pemahaman tentang jaringan saraf (perceptron, sigmoid, ReLU umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: LSTM dan GRU menangani data berurutan. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks jaringan saraf (perceptron, sigmoid, ReLU.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada jaringan saraf (perceptron, sigmoid, ReLU, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang sejarah perkembangan pemahaman tentang jaringan saraf (perceptron, sigmoid, ReLU yang memuat jaringan saraf (perceptron: diketahui dan ditanyakan ditulis lebih dulu, pakem fitur dipelajari hierarkis dari garis sampai objek diterapkan pada jaringan saraf (perceptron, sigmoid, ReLU baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada jaringan saraf (perceptron diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada jaringan saraf (perceptron, sigmoid, ReLU, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam sejarah perkembangan pemahaman tentang jaringan saraf (perceptron, sigmoid, ReLU. Ruang subbab berikutnya ("Salah tafsir yang lazim mengenai jaringan saraf (perceptron, sigmoid, ReLU") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, jaringan saraf (perceptron, sigmoid, ReLU meletakkan bekal bagi seluruh rangkaian sejarah perkembangan pemahaman tentang jaringan saraf (perceptron, sigmoid, ReLU. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai jaringan saraf (perceptron, sigmoid, ReLU", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kecerdasan Artifisial dan Pembelajaran Mesin, pokok ini bertumpu pada pakem dropout dan normalisasi batch menahan overfitting dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>B. Salah tafsir yang lazim mengenai jaringan saraf (perceptron, sigmoid, ReLU</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan jaringan saraf (perceptron, sigmoid, ReLU secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang jaringan saraf (perceptron, sigmoid, ReLU. Pada akhir subbab, pembaca sanggup membedakan jaringan saraf (perceptron dari sigmoid dan memilih pendekatan yang tepat untuk masing-masing di dalam sejarah perkembangan pemahaman tentang jaringan saraf (perceptron, sigmoid, ReLU.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai jaringan saraf (perceptron dalam sejarah perkembangan pemahaman tentang jaringan saraf (perceptron, sigmoid, ReLU</li>
    <li>Pokok sigmoid pada subbab ini</li>
    <li>Pokok reLU pada subbab ini</li>
    <li>Kerangka: aturan rantai menggerakkan backpropagation; kerangka kerja terkait: bobot bersama CNN memangkas jumlah parameter</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: jaringan saraf (perceptron, sigmoid, ReLU dipahami mengikuti pakem kelompok Deep Learning dan Jaringan Saraf — Adam dan SGD adalah pengoptimal pelatihan jaringan. Pembaca dikenalkan pada kosakata pokoknya — jaringan saraf (perceptron; sigmoid; reLU — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di sejarah perkembangan pemahaman tentang jaringan saraf (perceptron, sigmoid, ReLU, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada jaringan saraf (perceptron, sigmoid, ReLU bertumpu pada pakem kelompok ini: fitur dipelajari hierarkis dari garis sampai objek. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal jaringan saraf (perceptron, sigmoid, ReLU dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi sejarah perkembangan pemahaman tentang jaringan saraf (perceptron, sigmoid, ReLU diambil kasus yang memuat jaringan saraf (perceptron, lalu jaringan saraf (perceptron, sigmoid, ReLU dikerjakan mengikuti pakem LSTM dan GRU menangani data berurutan sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data jaringan saraf (perceptron dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga jaringan saraf (perceptron, sigmoid, ReLU harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini sejarah perkembangan pemahaman tentang jaringan saraf (perceptron, sigmoid, ReLU dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung jaringan saraf (perceptron, sigmoid, ReLU") dan subbab berikutnya ("Pertanyaan terbuka terkait jaringan saraf (perceptron, sigmoid, ReLU") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung jaringan saraf (perceptron, sigmoid, ReLU" sebagai bekal masuk; tanpa bekal itu, jaringan saraf (perceptron, sigmoid, ReLU kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait jaringan saraf (perceptron, sigmoid, ReLU", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kecerdasan Artifisial dan Pembelajaran Mesin, subbab ini menempati simpul yang menghubungkan sejarah perkembangan pemahaman tentang jaringan saraf (perceptron, sigmoid, ReLU dengan pakem dropout dan normalisasi batch menahan overfitting; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada jaringan saraf (perceptron, sigmoid, ReLU, kekeliruan khas pembaca adalah tertukar antara jaringan saraf (perceptron dan sigmoid, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>C. Pertanyaan terbuka terkait jaringan saraf (perceptron, sigmoid, ReLU</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan jaringan saraf (perceptron, sigmoid, ReLU secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang jaringan saraf (perceptron, sigmoid, ReLU. Pada akhir subbab, pembaca sanggup membedakan jaringan saraf (perceptron dari sigmoid dan memilih pendekatan yang tepat untuk masing-masing di dalam sejarah perkembangan pemahaman tentang jaringan saraf (perceptron, sigmoid, ReLU.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait jaringan saraf (perceptron dalam sejarah perkembangan pemahaman tentang jaringan saraf (perceptron, sigmoid, ReLU</li>
    <li>Pokok sigmoid pada subbab ini</li>
    <li>Pokok reLU pada subbab ini</li>
    <li>Kerangka: LSTM dan GRU menangani data berurutan; kerangka kerja terkait: Adam dan SGD adalah pengoptimal pelatihan jaringan</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah jaringan saraf (perceptron, sigmoid, ReLU, dibaca persis dalam pakem kelompok Deep Learning dan Jaringan Saraf: Adam dan SGD adalah pengoptimal pelatihan jaringan. Unsur istilah yang menyusunnya (jaringan saraf (perceptron; sigmoid; reLU) diurai lebih dulu, sebab kekeliruan pada sejarah perkembangan pemahaman tentang jaringan saraf (perceptron, sigmoid, ReLU umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: LSTM dan GRU menangani data berurutan. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks jaringan saraf (perceptron, sigmoid, ReLU.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada jaringan saraf (perceptron, sigmoid, ReLU, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang sejarah perkembangan pemahaman tentang jaringan saraf (perceptron, sigmoid, ReLU yang memuat jaringan saraf (perceptron: diketahui dan ditanyakan ditulis lebih dulu, pakem fitur dipelajari hierarkis dari garis sampai objek diterapkan pada jaringan saraf (perceptron, sigmoid, ReLU baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada jaringan saraf (perceptron diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada jaringan saraf (perceptron, sigmoid, ReLU, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam sejarah perkembangan pemahaman tentang jaringan saraf (perceptron, sigmoid, ReLU. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai jaringan saraf (perceptron, sigmoid, ReLU") dan subbab berikutnya ("Sejarah singkat pemahaman tentang jaringan saraf (perceptron, sigmoid, ReLU") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai jaringan saraf (perceptron, sigmoid, ReLU" sebagai bekal masuk; tanpa bekal itu, jaringan saraf (perceptron, sigmoid, ReLU kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang jaringan saraf (perceptron, sigmoid, ReLU", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kecerdasan Artifisial dan Pembelajaran Mesin, pokok ini bertumpu pada pakem bobot bersama CNN memangkas jumlah parameter dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>D. Sejarah singkat pemahaman tentang jaringan saraf (perceptron, sigmoid, ReLU</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan jaringan saraf (perceptron, sigmoid, ReLU secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang jaringan saraf (perceptron, sigmoid, ReLU. Pada akhir subbab, pembaca sanggup membedakan jaringan saraf (perceptron dari sigmoid dan memilih pendekatan yang tepat untuk masing-masing di dalam sejarah perkembangan pemahaman tentang jaringan saraf (perceptron, sigmoid, ReLU.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang jaringan saraf (perceptron dalam sejarah perkembangan pemahaman tentang jaringan saraf (perceptron, sigmoid, ReLU</li>
    <li>Pokok sigmoid pada subbab ini</li>
    <li>Pokok reLU pada subbab ini</li>
    <li>Kerangka: dropout dan normalisasi batch menahan overfitting; dimensi hitung terkait: Adam dan SGD adalah pengoptimal pelatihan jaringan</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: jaringan saraf (perceptron, sigmoid, ReLU dipahami mengikuti pakem kelompok Deep Learning dan Jaringan Saraf — Adam dan SGD adalah pengoptimal pelatihan jaringan. Istilah penyusunnya — jaringan saraf (perceptron; sigmoid; reLU — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam sejarah perkembangan pemahaman tentang jaringan saraf (perceptron, sigmoid, ReLU. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada jaringan saraf (perceptron, sigmoid, ReLU bertumpu pada pakem kelompok ini: dropout dan normalisasi batch menahan overfitting. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal jaringan saraf (perceptron, sigmoid, ReLU dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi sejarah perkembangan pemahaman tentang jaringan saraf (perceptron, sigmoid, ReLU diambil kasus yang memuat jaringan saraf (perceptron, lalu jaringan saraf (perceptron, sigmoid, ReLU dikerjakan mengikuti pakem LSTM dan GRU menangani data berurutan sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data jaringan saraf (perceptron dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga jaringan saraf (perceptron, sigmoid, ReLU harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam sejarah perkembangan pemahaman tentang jaringan saraf (perceptron, sigmoid, ReLU. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait jaringan saraf (perceptron, sigmoid, ReLU") dan subbab berikutnya ("Sintesis sementara mengenai jaringan saraf (perceptron, sigmoid, ReLU") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait jaringan saraf (perceptron, sigmoid, ReLU" sebagai bekal masuk; tanpa bekal itu, jaringan saraf (perceptron, sigmoid, ReLU kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai jaringan saraf (perceptron, sigmoid, ReLU", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kecerdasan Artifisial dan Pembelajaran Mesin, subbab ini menempati simpul yang menghubungkan sejarah perkembangan pemahaman tentang jaringan saraf (perceptron, sigmoid, ReLU dengan pakem aturan rantai menggerakkan backpropagation; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>E. Sintesis sementara mengenai jaringan saraf (perceptron, sigmoid, ReLU</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan jaringan saraf (perceptron, sigmoid, ReLU secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang jaringan saraf (perceptron, sigmoid, ReLU. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil jaringan saraf (perceptron dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai jaringan saraf (perceptron dalam sejarah perkembangan pemahaman tentang jaringan saraf (perceptron, sigmoid, ReLU</li>
    <li>Pokok sigmoid pada subbab ini</li>
    <li>Pokok reLU pada subbab ini</li>
    <li>Kerangka: fitur dipelajari hierarkis dari garis sampai objek; kerangka kerja terkait: LSTM dan GRU menangani data berurutan</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti jaringan saraf (perceptron, sigmoid, ReLU sebagaimana dirumuskan pakem kelompok Deep Learning dan Jaringan Saraf: Adam dan SGD adalah pengoptimal pelatihan jaringan. Istilah penyusunnya — jaringan saraf (perceptron; sigmoid; reLU — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam sejarah perkembangan pemahaman tentang jaringan saraf (perceptron, sigmoid, ReLU. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur jaringan saraf (perceptron, sigmoid, ReLU diringkas oleh pakem kelompok berikut: dropout dan normalisasi batch menahan overfitting. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi jaringan saraf (perceptron, sigmoid, ReLU pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus jaringan saraf (perceptron dari awal sampai akhir: rumusan soal, penerapan pakem bobot bersama CNN memangkas jumlah parameter pada jaringan saraf (perceptron, sigmoid, ReLU, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data jaringan saraf (perceptron yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang jaringan saraf (perceptron, sigmoid, ReLU dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam sejarah perkembangan pemahaman tentang jaringan saraf (perceptron, sigmoid, ReLU. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang jaringan saraf (perceptron, sigmoid, ReLU") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang jaringan saraf (perceptron, sigmoid, ReLU" sebagai bekal masuk; tanpa bekal itu, jaringan saraf (perceptron, sigmoid, ReLU kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal sejarah perkembangan pemahaman tentang jaringan saraf (perceptron, sigmoid, ReLU untuk dipakai pada bab berikutnya, "Studi kasus: forward/backward pada sistem nyata". Kedudukan subbab ini pada cabang Kecerdasan Artifisial dan Pembelajaran Mesin ditopang oleh pakem LSTM dan GRU menangani data berurutan; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil jaringan saraf (perceptron, sigmoid, ReLU sebagai bahan mentahnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 3: Studi kasus: forward/backward pada sistem nyata</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Jaringan Saraf: Perceptron hingga Backpropagation" (Bidang Ilmu Komputer, cabang Kecerdasan Artifisial dan Pembelajaran Mesin, kelompok Deep Learning dan Jaringan Saraf). Isi bab bergerak melalui pengertian forward/backward dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar forward/backward; Bukti, data, dan contoh pendukung forward/backward; Penerapan forward/backward pada kasus nyata. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan studi kasus: forward/backward pada sistem nyata sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian forward/backward dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan forward/backward secara tepat dalam rangkaian studi kasus: forward/backward pada sistem nyata. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai forward/backward — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian forward/backward dalam studi kasus: forward/backward pada sistem nyata</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: aturan rantai menggerakkan backpropagation; dimensi hitung terkait: fitur dipelajari hierarkis dari garis sampai objek</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah forward/backward, dibaca persis dalam pakem kelompok Deep Learning dan Jaringan Saraf: Adam dan SGD adalah pengoptimal pelatihan jaringan. Istilah penyusunnya — forward/backward — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam studi kasus: forward/backward pada sistem nyata. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: bobot bersama CNN memangkas jumlah parameter. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks forward/backward.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada forward/backward, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang studi kasus: forward/backward pada sistem nyata yang memuat forward/backward: diketahui dan ditanyakan ditulis lebih dulu, pakem aturan rantai menggerakkan backpropagation diterapkan pada forward/backward baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada forward/backward diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada forward/backward, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam studi kasus: forward/backward pada sistem nyata. Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar forward/backward") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, forward/backward meletakkan bekal bagi seluruh rangkaian studi kasus: forward/backward pada sistem nyata. Ke depan, hasilnya diteruskan ke "Besaran penentu dan hubungan dasar forward/backward", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kecerdasan Artifisial dan Pembelajaran Mesin, pokok ini bertumpu pada pakem dropout dan normalisasi batch menahan overfitting dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar forward/backward</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan forward/backward secara tepat dalam rangkaian studi kasus: forward/backward pada sistem nyata. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai forward/backward — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam studi kasus: forward/backward pada sistem nyata</li>
    <li>Pokok hubungan dasar forward/backward pada subbab ini</li>
    <li>Kerangka: dropout dan normalisasi batch menahan overfitting; dimensi hitung terkait: bobot bersama CNN memangkas jumlah parameter</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti forward/backward sebagaimana dirumuskan pakem kelompok Deep Learning dan Jaringan Saraf: LSTM dan GRU menangani data berurutan. Unsur istilah yang menyusunnya (forward/backward) diurai lebih dulu, sebab kekeliruan pada studi kasus: forward/backward pada sistem nyata umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur forward/backward diringkas oleh pakem kelompok berikut: aturan rantai menggerakkan backpropagation. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi forward/backward pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus forward/backward dari awal sampai akhir: rumusan soal, penerapan pakem bobot bersama CNN memangkas jumlah parameter pada forward/backward, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data forward/backward yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang forward/backward dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini studi kasus: forward/backward pada sistem nyata dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pengertian forward/backward dan kedudukannya dalam bab ini") dan subbab berikutnya ("Bukti, data, dan contoh pendukung forward/backward") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian forward/backward dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, forward/backward kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung forward/backward", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kecerdasan Artifisial dan Pembelajaran Mesin ditopang oleh pakem dropout dan normalisasi batch menahan overfitting; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil forward/backward sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada forward/backward rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam studi kasus: forward/backward pada sistem nyata. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem aturan rantai menggerakkan backpropagation, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>C. Bukti, data, dan contoh pendukung forward/backward</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan forward/backward secara tepat dalam rangkaian studi kasus: forward/backward pada sistem nyata. Pada akhir subbab, pembaca sanggup membedakan forward/backward dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam studi kasus: forward/backward pada sistem nyata.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam studi kasus: forward/backward pada sistem nyata</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung forward/backward pada subbab ini</li>
    <li>Kerangka: dropout dan normalisasi batch menahan overfitting; kerangka kerja terkait: bobot bersama CNN memangkas jumlah parameter</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah forward/backward, dibaca persis dalam pakem kelompok Deep Learning dan Jaringan Saraf: bobot bersama CNN memangkas jumlah parameter. Istilah penyusunnya — forward/backward — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam studi kasus: forward/backward pada sistem nyata. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: fitur dipelajari hierarkis dari garis sampai objek. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks forward/backward.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada forward/backward, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang studi kasus: forward/backward pada sistem nyata yang memuat forward/backward: diketahui dan ditanyakan ditulis lebih dulu, pakem LSTM dan GRU menangani data berurutan diterapkan pada forward/backward baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada forward/backward diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada forward/backward, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini studi kasus: forward/backward pada sistem nyata dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar forward/backward") dan subbab berikutnya ("Penerapan forward/backward pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar forward/backward" sebagai bekal masuk; tanpa bekal itu, forward/backward kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan forward/backward pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kecerdasan Artifisial dan Pembelajaran Mesin, pokok ini bertumpu pada pakem dropout dan normalisasi batch menahan overfitting dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>D. Penerapan forward/backward pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan forward/backward secara tepat dalam rangkaian studi kasus: forward/backward pada sistem nyata. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai forward/backward — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan forward/backward pada kasus nyata dalam studi kasus: forward/backward pada sistem nyata</li>
    <li>Kerangka: Adam dan SGD adalah pengoptimal pelatihan jaringan; kerangka kerja terkait: bobot bersama CNN memangkas jumlah parameter</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah forward/backward, dibaca persis dalam pakem kelompok Deep Learning dan Jaringan Saraf: aturan rantai menggerakkan backpropagation. Pembaca dikenalkan pada kosakata pokoknya — forward/backward — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di studi kasus: forward/backward pada sistem nyata, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: bobot bersama CNN memangkas jumlah parameter. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks forward/backward.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada forward/backward, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang studi kasus: forward/backward pada sistem nyata yang memuat forward/backward: diketahui dan ditanyakan ditulis lebih dulu, pakem Adam dan SGD adalah pengoptimal pelatihan jaringan diterapkan pada forward/backward baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada forward/backward diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada forward/backward, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini studi kasus: forward/backward pada sistem nyata dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung forward/backward") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan forward/backward") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung forward/backward" sebagai bekal masuk; tanpa bekal itu, forward/backward kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan forward/backward", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kecerdasan Artifisial dan Pembelajaran Mesin, pokok ini bertumpu pada pakem fitur dipelajari hierarkis dari garis sampai objek dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada forward/backward ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (bobot bersama CNN memangkas jumlah parameter); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>E. Teknik pengukuran yang terkait dengan forward/backward</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan forward/backward secara tepat dalam rangkaian studi kasus: forward/backward pada sistem nyata. Pada akhir subbab, pembaca sanggup membedakan forward/backward dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam studi kasus: forward/backward pada sistem nyata.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan forward/backward dalam studi kasus: forward/backward pada sistem nyata</li>
    <li>Kerangka: Adam dan SGD adalah pengoptimal pelatihan jaringan; dimensi hitung terkait: fitur dipelajari hierarkis dari garis sampai objek</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah forward/backward, dibaca persis dalam pakem kelompok Deep Learning dan Jaringan Saraf: Adam dan SGD adalah pengoptimal pelatihan jaringan. Pembaca dikenalkan pada kosakata pokoknya — forward/backward — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di studi kasus: forward/backward pada sistem nyata, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: fitur dipelajari hierarkis dari garis sampai objek. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks forward/backward.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada forward/backward, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang studi kasus: forward/backward pada sistem nyata yang memuat forward/backward: diketahui dan ditanyakan ditulis lebih dulu, pakem dropout dan normalisasi batch menahan overfitting diterapkan pada forward/backward baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada forward/backward diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada forward/backward, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam studi kasus: forward/backward pada sistem nyata. Ruang subbab sebelumnya ("Penerapan forward/backward pada kasus nyata") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam forward/backward") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan forward/backward pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, forward/backward kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam forward/backward", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kecerdasan Artifisial dan Pembelajaran Mesin, pokok ini bertumpu pada pakem LSTM dan GRU menangani data berurutan dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada forward/backward ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (fitur dipelajari hierarkis dari garis sampai objek); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>F. Perbandingan dengan pendekatan lain dalam forward/backward</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan forward/backward secara tepat dalam rangkaian studi kasus: forward/backward pada sistem nyata. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok forward/backward tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam forward/backward dalam studi kasus: forward/backward pada sistem nyata</li>
    <li>Kerangka: dropout dan normalisasi batch menahan overfitting; dimensi hitung terkait: LSTM dan GRU menangani data berurutan</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: forward/backward dipahami mengikuti pakem kelompok Deep Learning dan Jaringan Saraf — aturan rantai menggerakkan backpropagation. Pembaca dikenalkan pada kosakata pokoknya — forward/backward — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di studi kasus: forward/backward pada sistem nyata, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada forward/backward bertumpu pada pakem kelompok ini: fitur dipelajari hierarkis dari garis sampai objek. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal forward/backward dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi studi kasus: forward/backward pada sistem nyata diambil kasus yang memuat forward/backward, lalu forward/backward dikerjakan mengikuti pakem bobot bersama CNN memangkas jumlah parameter sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data forward/backward dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga forward/backward harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini studi kasus: forward/backward pada sistem nyata dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan forward/backward") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan forward/backward" sebagai bekal masuk; tanpa bekal itu, forward/backward kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal studi kasus: forward/backward pada sistem nyata untuk dipakai pada bab berikutnya, "Sejarah perkembangan pemahaman tentang aplikasi (klasifikasi, regresi)". Dalam susunan cabang Kecerdasan Artifisial dan Pembelajaran Mesin, subbab ini menempati simpul yang menghubungkan studi kasus: forward/backward pada sistem nyata dengan pakem dropout dan normalisasi batch menahan overfitting; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 4: Sejarah perkembangan pemahaman tentang aplikasi (klasifikasi, regresi)</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Jaringan Saraf: Perceptron hingga Backpropagation" (Bidang Ilmu Komputer, cabang Kecerdasan Artifisial dan Pembelajaran Mesin, kelompok Deep Learning dan Jaringan Saraf). Isi bab bergerak melalui besaran penentu dan hubungan dasar aplikasi (klasifikasi, regresi); Mekanisme aplikasi (klasifikasi, regresi) langkah demi langkah; Penerapan aplikasi (klasifikasi, regresi) pada kasus nyata; Pertanyaan terbuka terkait aplikasi (klasifikasi, regresi). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan sejarah perkembangan pemahaman tentang aplikasi (klasifikasi, regresi) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar aplikasi (klasifikasi, regresi)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (klasifikasi, regresi) secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang aplikasi (klasifikasi, regresi). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil aplikasi (klasifikasi dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam sejarah perkembangan pemahaman tentang aplikasi (klasifikasi, regresi)</li>
    <li>Pokok hubungan dasar aplikasi (klasifikasi pada subbab ini</li>
    <li>Pokok regresi) pada subbab ini</li>
    <li>Kerangka: Adam dan SGD adalah pengoptimal pelatihan jaringan; dimensi hitung terkait: fitur dipelajari hierarkis dari garis sampai objek</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aplikasi (klasifikasi, regresi) sebagaimana dirumuskan pakem kelompok Deep Learning dan Jaringan Saraf: fitur dipelajari hierarkis dari garis sampai objek. Unsur istilah yang menyusunnya (aplikasi (klasifikasi; regresi)) diurai lebih dulu, sebab kekeliruan pada sejarah perkembangan pemahaman tentang aplikasi (klasifikasi, regresi) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aplikasi (klasifikasi, regresi) diringkas oleh pakem kelompok berikut: dropout dan normalisasi batch menahan overfitting. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aplikasi (klasifikasi, regresi) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aplikasi (klasifikasi dari awal sampai akhir: rumusan soal, penerapan pakem bobot bersama CNN memangkas jumlah parameter pada aplikasi (klasifikasi, regresi), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aplikasi (klasifikasi yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aplikasi (klasifikasi, regresi) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam sejarah perkembangan pemahaman tentang aplikasi (klasifikasi, regresi). Ruang subbab berikutnya ("Mekanisme aplikasi (klasifikasi, regresi) langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, aplikasi (klasifikasi, regresi) meletakkan bekal bagi seluruh rangkaian sejarah perkembangan pemahaman tentang aplikasi (klasifikasi, regresi). Ke depan, hasilnya diteruskan ke "Mekanisme aplikasi (klasifikasi, regresi) langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kecerdasan Artifisial dan Pembelajaran Mesin ditopang oleh pakem Adam dan SGD adalah pengoptimal pelatihan jaringan; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aplikasi (klasifikasi, regresi) sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada aplikasi (klasifikasi, regresi) rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam sejarah perkembangan pemahaman tentang aplikasi (klasifikasi, regresi). Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem dropout dan normalisasi batch menahan overfitting, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>B. Mekanisme aplikasi (klasifikasi, regresi) langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (klasifikasi, regresi) secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang aplikasi (klasifikasi, regresi). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok aplikasi (klasifikasi tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme aplikasi (klasifikasi dalam sejarah perkembangan pemahaman tentang aplikasi (klasifikasi, regresi)</li>
    <li>Pokok regresi) langkah demi langkah pada subbab ini</li>
    <li>Kerangka: dropout dan normalisasi batch menahan overfitting; dimensi hitung terkait: bobot bersama CNN memangkas jumlah parameter</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aplikasi (klasifikasi, regresi) sebagaimana dirumuskan pakem kelompok Deep Learning dan Jaringan Saraf: LSTM dan GRU menangani data berurutan. Pembaca dikenalkan pada kosakata pokoknya — aplikasi (klasifikasi; regresi) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di sejarah perkembangan pemahaman tentang aplikasi (klasifikasi, regresi), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aplikasi (klasifikasi, regresi) diringkas oleh pakem kelompok berikut: bobot bersama CNN memangkas jumlah parameter. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aplikasi (klasifikasi, regresi) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aplikasi (klasifikasi dari awal sampai akhir: rumusan soal, penerapan pakem fitur dipelajari hierarkis dari garis sampai objek pada aplikasi (klasifikasi, regresi), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aplikasi (klasifikasi yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aplikasi (klasifikasi, regresi) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam sejarah perkembangan pemahaman tentang aplikasi (klasifikasi, regresi). Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar aplikasi (klasifikasi, regresi)") dan subbab berikutnya ("Penerapan aplikasi (klasifikasi, regresi) pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar aplikasi (klasifikasi, regresi)" sebagai bekal masuk; tanpa bekal itu, aplikasi (klasifikasi, regresi) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan aplikasi (klasifikasi, regresi) pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kecerdasan Artifisial dan Pembelajaran Mesin ditopang oleh pakem aturan rantai menggerakkan backpropagation; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aplikasi (klasifikasi, regresi) sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada aplikasi (klasifikasi, regresi) rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam sejarah perkembangan pemahaman tentang aplikasi (klasifikasi, regresi). Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem bobot bersama CNN memangkas jumlah parameter, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>C. Penerapan aplikasi (klasifikasi, regresi) pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (klasifikasi, regresi) secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang aplikasi (klasifikasi, regresi). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil aplikasi (klasifikasi dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan aplikasi (klasifikasi dalam sejarah perkembangan pemahaman tentang aplikasi (klasifikasi, regresi)</li>
    <li>Pokok regresi) pada kasus nyata pada subbab ini</li>
    <li>Kerangka: dropout dan normalisasi batch menahan overfitting; kerangka kerja terkait: Adam dan SGD adalah pengoptimal pelatihan jaringan</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aplikasi (klasifikasi, regresi) sebagaimana dirumuskan pakem kelompok Deep Learning dan Jaringan Saraf: dropout dan normalisasi batch menahan overfitting. Unsur istilah yang menyusunnya (aplikasi (klasifikasi; regresi)) diurai lebih dulu, sebab kekeliruan pada sejarah perkembangan pemahaman tentang aplikasi (klasifikasi, regresi) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aplikasi (klasifikasi, regresi) diringkas oleh pakem kelompok berikut: LSTM dan GRU menangani data berurutan. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aplikasi (klasifikasi, regresi) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aplikasi (klasifikasi dari awal sampai akhir: rumusan soal, penerapan pakem bobot bersama CNN memangkas jumlah parameter pada aplikasi (klasifikasi, regresi), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aplikasi (klasifikasi yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aplikasi (klasifikasi, regresi) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam sejarah perkembangan pemahaman tentang aplikasi (klasifikasi, regresi). Ruang subbab sebelumnya ("Mekanisme aplikasi (klasifikasi, regresi) langkah demi langkah") dan subbab berikutnya ("Pertanyaan terbuka terkait aplikasi (klasifikasi, regresi)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme aplikasi (klasifikasi, regresi) langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, aplikasi (klasifikasi, regresi) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait aplikasi (klasifikasi, regresi)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kecerdasan Artifisial dan Pembelajaran Mesin ditopang oleh pakem fitur dipelajari hierarkis dari garis sampai objek; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aplikasi (klasifikasi, regresi) sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada aplikasi (klasifikasi, regresi) rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam sejarah perkembangan pemahaman tentang aplikasi (klasifikasi, regresi). Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem LSTM dan GRU menangani data berurutan, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>D. Pertanyaan terbuka terkait aplikasi (klasifikasi, regresi)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (klasifikasi, regresi) secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang aplikasi (klasifikasi, regresi). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok aplikasi (klasifikasi tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait aplikasi (klasifikasi dalam sejarah perkembangan pemahaman tentang aplikasi (klasifikasi, regresi)</li>
    <li>Pokok regresi) pada subbab ini</li>
    <li>Kerangka: Adam dan SGD adalah pengoptimal pelatihan jaringan; kerangka kerja terkait: LSTM dan GRU menangani data berurutan</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi (klasifikasi, regresi) dipahami mengikuti pakem kelompok Deep Learning dan Jaringan Saraf — bobot bersama CNN memangkas jumlah parameter. Istilah penyusunnya — aplikasi (klasifikasi; regresi) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam sejarah perkembangan pemahaman tentang aplikasi (klasifikasi, regresi). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi (klasifikasi, regresi) bertumpu pada pakem kelompok ini: aturan rantai menggerakkan backpropagation. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi (klasifikasi, regresi) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi sejarah perkembangan pemahaman tentang aplikasi (klasifikasi, regresi) diambil kasus yang memuat aplikasi (klasifikasi, lalu aplikasi (klasifikasi, regresi) dikerjakan mengikuti pakem Adam dan SGD adalah pengoptimal pelatihan jaringan sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi (klasifikasi dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi (klasifikasi, regresi) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam sejarah perkembangan pemahaman tentang aplikasi (klasifikasi, regresi). Ruang subbab sebelumnya ("Penerapan aplikasi (klasifikasi, regresi) pada kasus nyata") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan aplikasi (klasifikasi, regresi)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan aplikasi (klasifikasi, regresi) pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, aplikasi (klasifikasi, regresi) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan aplikasi (klasifikasi, regresi)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kecerdasan Artifisial dan Pembelajaran Mesin, subbab ini menempati simpul yang menghubungkan sejarah perkembangan pemahaman tentang aplikasi (klasifikasi, regresi) dengan pakem fitur dipelajari hierarkis dari garis sampai objek; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>E. Teknik pengukuran yang terkait dengan aplikasi (klasifikasi, regresi)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (klasifikasi, regresi) secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang aplikasi (klasifikasi, regresi). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil aplikasi (klasifikasi dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan aplikasi (klasifikasi dalam sejarah perkembangan pemahaman tentang aplikasi (klasifikasi, regresi)</li>
    <li>Pokok regresi) pada subbab ini</li>
    <li>Kerangka: LSTM dan GRU menangani data berurutan; kerangka kerja terkait: dropout dan normalisasi batch menahan overfitting</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi (klasifikasi, regresi) dipahami mengikuti pakem kelompok Deep Learning dan Jaringan Saraf — aturan rantai menggerakkan backpropagation. Pembaca dikenalkan pada kosakata pokoknya — aplikasi (klasifikasi; regresi) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di sejarah perkembangan pemahaman tentang aplikasi (klasifikasi, regresi), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi (klasifikasi, regresi) bertumpu pada pakem kelompok ini: Adam dan SGD adalah pengoptimal pelatihan jaringan. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi (klasifikasi, regresi) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi sejarah perkembangan pemahaman tentang aplikasi (klasifikasi, regresi) diambil kasus yang memuat aplikasi (klasifikasi, lalu aplikasi (klasifikasi, regresi) dikerjakan mengikuti pakem fitur dipelajari hierarkis dari garis sampai objek sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi (klasifikasi dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi (klasifikasi, regresi) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam sejarah perkembangan pemahaman tentang aplikasi (klasifikasi, regresi). Ruang subbab sebelumnya ("Pertanyaan terbuka terkait aplikasi (klasifikasi, regresi)") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam aplikasi (klasifikasi, regresi)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait aplikasi (klasifikasi, regresi)" sebagai bekal masuk; tanpa bekal itu, aplikasi (klasifikasi, regresi) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam aplikasi (klasifikasi, regresi)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kecerdasan Artifisial dan Pembelajaran Mesin, subbab ini menempati simpul yang menghubungkan sejarah perkembangan pemahaman tentang aplikasi (klasifikasi, regresi) dengan pakem bobot bersama CNN memangkas jumlah parameter; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada aplikasi (klasifikasi, regresi), kekeliruan khas pembaca adalah tertukar antara aplikasi (klasifikasi dan regresi), serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>F. Perbandingan dengan pendekatan lain dalam aplikasi (klasifikasi, regresi)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (klasifikasi, regresi) secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang aplikasi (klasifikasi, regresi). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil aplikasi (klasifikasi dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam aplikasi (klasifikasi dalam sejarah perkembangan pemahaman tentang aplikasi (klasifikasi, regresi)</li>
    <li>Pokok regresi) pada subbab ini</li>
    <li>Kerangka: fitur dipelajari hierarkis dari garis sampai objek; dimensi hitung terkait: aturan rantai menggerakkan backpropagation</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi (klasifikasi, regresi) dipahami mengikuti pakem kelompok Deep Learning dan Jaringan Saraf — dropout dan normalisasi batch menahan overfitting. Unsur istilah yang menyusunnya (aplikasi (klasifikasi; regresi)) diurai lebih dulu, sebab kekeliruan pada sejarah perkembangan pemahaman tentang aplikasi (klasifikasi, regresi) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi (klasifikasi, regresi) bertumpu pada pakem kelompok ini: LSTM dan GRU menangani data berurutan. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi (klasifikasi, regresi) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi sejarah perkembangan pemahaman tentang aplikasi (klasifikasi, regresi) diambil kasus yang memuat aplikasi (klasifikasi, lalu aplikasi (klasifikasi, regresi) dikerjakan mengikuti pakem Adam dan SGD adalah pengoptimal pelatihan jaringan sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi (klasifikasi dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi (klasifikasi, regresi) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini sejarah perkembangan pemahaman tentang aplikasi (klasifikasi, regresi) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan aplikasi (klasifikasi, regresi)") dan subbab berikutnya ("Sintesis sementara mengenai aplikasi (klasifikasi, regresi)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan aplikasi (klasifikasi, regresi)" sebagai bekal masuk; tanpa bekal itu, aplikasi (klasifikasi, regresi) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai aplikasi (klasifikasi, regresi)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kecerdasan Artifisial dan Pembelajaran Mesin, subbab ini menempati simpul yang menghubungkan sejarah perkembangan pemahaman tentang aplikasi (klasifikasi, regresi) dengan pakem fitur dipelajari hierarkis dari garis sampai objek; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>G. Sintesis sementara mengenai aplikasi (klasifikasi, regresi)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (klasifikasi, regresi) secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang aplikasi (klasifikasi, regresi). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil aplikasi (klasifikasi dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai aplikasi (klasifikasi dalam sejarah perkembangan pemahaman tentang aplikasi (klasifikasi, regresi)</li>
    <li>Pokok regresi) pada subbab ini</li>
    <li>Kerangka: aturan rantai menggerakkan backpropagation; dimensi hitung terkait: fitur dipelajari hierarkis dari garis sampai objek</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi (klasifikasi, regresi) dipahami mengikuti pakem kelompok Deep Learning dan Jaringan Saraf — LSTM dan GRU menangani data berurutan. Unsur istilah yang menyusunnya (aplikasi (klasifikasi; regresi)) diurai lebih dulu, sebab kekeliruan pada sejarah perkembangan pemahaman tentang aplikasi (klasifikasi, regresi) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi (klasifikasi, regresi) bertumpu pada pakem kelompok ini: Adam dan SGD adalah pengoptimal pelatihan jaringan. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi (klasifikasi, regresi) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi sejarah perkembangan pemahaman tentang aplikasi (klasifikasi, regresi) diambil kasus yang memuat aplikasi (klasifikasi, lalu aplikasi (klasifikasi, regresi) dikerjakan mengikuti pakem bobot bersama CNN memangkas jumlah parameter sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi (klasifikasi dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi (klasifikasi, regresi) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini sejarah perkembangan pemahaman tentang aplikasi (klasifikasi, regresi) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam aplikasi (klasifikasi, regresi)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Perbandingan dengan pendekatan lain dalam aplikasi (klasifikasi, regresi)" sebagai bekal masuk; tanpa bekal itu, aplikasi (klasifikasi, regresi) kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal sejarah perkembangan pemahaman tentang aplikasi (klasifikasi, regresi) untuk dipakai pada bab berikutnya, "Keterkaitan aplikasi (klasifikasi, regresi) dengan bahasan lain di buku ini". Dalam susunan cabang Kecerdasan Artifisial dan Pembelajaran Mesin, subbab ini menempati simpul yang menghubungkan sejarah perkembangan pemahaman tentang aplikasi (klasifikasi, regresi) dengan pakem dropout dan normalisasi batch menahan overfitting; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 5: Keterkaitan aplikasi (klasifikasi, regresi) dengan bahasan lain di buku ini</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Jaringan Saraf: Perceptron hingga Backpropagation" (Bidang Ilmu Komputer, cabang Kecerdasan Artifisial dan Pembelajaran Mesin, kelompok Deep Learning dan Jaringan Saraf). Isi bab bergerak melalui pengertian aplikasi (klasifikasi, regresi) dan kedudukannya dalam bab ini; Mekanisme aplikasi (klasifikasi, regresi) langkah demi langkah; Penerapan aplikasi (klasifikasi, regresi) pada kasus nyata; Batas keabsahan dan kegagalan model aplikasi (klasifikasi, regresi). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan keterkaitan aplikasi (klasifikasi, regresi) dengan bahasan lain di buku ini sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian aplikasi (klasifikasi, regresi) dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (klasifikasi, regresi) secara tepat dalam rangkaian keterkaitan aplikasi (klasifikasi, regresi) dengan bahasan lain di buku ini. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok aplikasi (klasifikasi tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian aplikasi (klasifikasi dalam keterkaitan aplikasi (klasifikasi, regresi) dengan bahasan lain di buku ini</li>
    <li>Pokok regresi) pada subbab ini</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: bobot bersama CNN memangkas jumlah parameter; dimensi hitung terkait: dropout dan normalisasi batch menahan overfitting</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi (klasifikasi, regresi), dibaca persis dalam pakem kelompok Deep Learning dan Jaringan Saraf: aturan rantai menggerakkan backpropagation. Istilah penyusunnya — aplikasi (klasifikasi; regresi) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam keterkaitan aplikasi (klasifikasi, regresi) dengan bahasan lain di buku ini. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: Adam dan SGD adalah pengoptimal pelatihan jaringan. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi (klasifikasi, regresi).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi (klasifikasi, regresi), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang keterkaitan aplikasi (klasifikasi, regresi) dengan bahasan lain di buku ini yang memuat aplikasi (klasifikasi: diketahui dan ditanyakan ditulis lebih dulu, pakem LSTM dan GRU menangani data berurutan diterapkan pada aplikasi (klasifikasi, regresi) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi (klasifikasi diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi (klasifikasi, regresi), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam keterkaitan aplikasi (klasifikasi, regresi) dengan bahasan lain di buku ini. Ruang subbab berikutnya ("Mekanisme aplikasi (klasifikasi, regresi) langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, aplikasi (klasifikasi, regresi) meletakkan bekal bagi seluruh rangkaian keterkaitan aplikasi (klasifikasi, regresi) dengan bahasan lain di buku ini. Ke depan, hasilnya diteruskan ke "Mekanisme aplikasi (klasifikasi, regresi) langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kecerdasan Artifisial dan Pembelajaran Mesin, pokok ini bertumpu pada pakem dropout dan normalisasi batch menahan overfitting dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>B. Mekanisme aplikasi (klasifikasi, regresi) langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (klasifikasi, regresi) secara tepat dalam rangkaian keterkaitan aplikasi (klasifikasi, regresi) dengan bahasan lain di buku ini. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil aplikasi (klasifikasi dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme aplikasi (klasifikasi dalam keterkaitan aplikasi (klasifikasi, regresi) dengan bahasan lain di buku ini</li>
    <li>Pokok regresi) langkah demi langkah pada subbab ini</li>
    <li>Kerangka: aturan rantai menggerakkan backpropagation; kerangka kerja terkait: bobot bersama CNN memangkas jumlah parameter</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi (klasifikasi, regresi) dipahami mengikuti pakem kelompok Deep Learning dan Jaringan Saraf — dropout dan normalisasi batch menahan overfitting. Pembaca dikenalkan pada kosakata pokoknya — aplikasi (klasifikasi; regresi) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di keterkaitan aplikasi (klasifikasi, regresi) dengan bahasan lain di buku ini, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi (klasifikasi, regresi) bertumpu pada pakem kelompok ini: Adam dan SGD adalah pengoptimal pelatihan jaringan. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi (klasifikasi, regresi) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi keterkaitan aplikasi (klasifikasi, regresi) dengan bahasan lain di buku ini diambil kasus yang memuat aplikasi (klasifikasi, lalu aplikasi (klasifikasi, regresi) dikerjakan mengikuti pakem bobot bersama CNN memangkas jumlah parameter sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi (klasifikasi dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi (klasifikasi, regresi) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam keterkaitan aplikasi (klasifikasi, regresi) dengan bahasan lain di buku ini. Ruang subbab sebelumnya ("Pengertian aplikasi (klasifikasi, regresi) dan kedudukannya dalam bab ini") dan subbab berikutnya ("Penerapan aplikasi (klasifikasi, regresi) pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian aplikasi (klasifikasi, regresi) dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, aplikasi (klasifikasi, regresi) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan aplikasi (klasifikasi, regresi) pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kecerdasan Artifisial dan Pembelajaran Mesin, subbab ini menempati simpul yang menghubungkan keterkaitan aplikasi (klasifikasi, regresi) dengan bahasan lain di buku ini dengan pakem LSTM dan GRU menangani data berurutan; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada aplikasi (klasifikasi, regresi), kekeliruan khas pembaca adalah tertukar antara aplikasi (klasifikasi dan regresi), serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>C. Penerapan aplikasi (klasifikasi, regresi) pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (klasifikasi, regresi) secara tepat dalam rangkaian keterkaitan aplikasi (klasifikasi, regresi) dengan bahasan lain di buku ini. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok aplikasi (klasifikasi tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan aplikasi (klasifikasi dalam keterkaitan aplikasi (klasifikasi, regresi) dengan bahasan lain di buku ini</li>
    <li>Pokok regresi) pada kasus nyata pada subbab ini</li>
    <li>Kerangka: LSTM dan GRU menangani data berurutan; kerangka kerja terkait: Adam dan SGD adalah pengoptimal pelatihan jaringan</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aplikasi (klasifikasi, regresi) sebagaimana dirumuskan pakem kelompok Deep Learning dan Jaringan Saraf: fitur dipelajari hierarkis dari garis sampai objek. Pembaca dikenalkan pada kosakata pokoknya — aplikasi (klasifikasi; regresi) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di keterkaitan aplikasi (klasifikasi, regresi) dengan bahasan lain di buku ini, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aplikasi (klasifikasi, regresi) diringkas oleh pakem kelompok berikut: aturan rantai menggerakkan backpropagation. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aplikasi (klasifikasi, regresi) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aplikasi (klasifikasi dari awal sampai akhir: rumusan soal, penerapan pakem Adam dan SGD adalah pengoptimal pelatihan jaringan pada aplikasi (klasifikasi, regresi), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aplikasi (klasifikasi yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aplikasi (klasifikasi, regresi) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam keterkaitan aplikasi (klasifikasi, regresi) dengan bahasan lain di buku ini. Ruang subbab sebelumnya ("Mekanisme aplikasi (klasifikasi, regresi) langkah demi langkah") dan subbab berikutnya ("Batas keabsahan dan kegagalan model aplikasi (klasifikasi, regresi)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme aplikasi (klasifikasi, regresi) langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, aplikasi (klasifikasi, regresi) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model aplikasi (klasifikasi, regresi)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kecerdasan Artifisial dan Pembelajaran Mesin ditopang oleh pakem bobot bersama CNN memangkas jumlah parameter; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aplikasi (klasifikasi, regresi) sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada aplikasi (klasifikasi, regresi) rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam keterkaitan aplikasi (klasifikasi, regresi) dengan bahasan lain di buku ini. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem aturan rantai menggerakkan backpropagation, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>D. Batas keabsahan dan kegagalan model aplikasi (klasifikasi, regresi)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (klasifikasi, regresi) secara tepat dalam rangkaian keterkaitan aplikasi (klasifikasi, regresi) dengan bahasan lain di buku ini. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai aplikasi (klasifikasi — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam keterkaitan aplikasi (klasifikasi, regresi) dengan bahasan lain di buku ini</li>
    <li>Pokok kegagalan model aplikasi (klasifikasi pada subbab ini</li>
    <li>Pokok regresi) pada subbab ini</li>
    <li>Kerangka: Adam dan SGD adalah pengoptimal pelatihan jaringan; kerangka kerja terkait: aturan rantai menggerakkan backpropagation</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi (klasifikasi, regresi) dipahami mengikuti pakem kelompok Deep Learning dan Jaringan Saraf — aturan rantai menggerakkan backpropagation. Pembaca dikenalkan pada kosakata pokoknya — aplikasi (klasifikasi; regresi) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di keterkaitan aplikasi (klasifikasi, regresi) dengan bahasan lain di buku ini, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi (klasifikasi, regresi) bertumpu pada pakem kelompok ini: Adam dan SGD adalah pengoptimal pelatihan jaringan. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi (klasifikasi, regresi) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi keterkaitan aplikasi (klasifikasi, regresi) dengan bahasan lain di buku ini diambil kasus yang memuat aplikasi (klasifikasi, lalu aplikasi (klasifikasi, regresi) dikerjakan mengikuti pakem dropout dan normalisasi batch menahan overfitting sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi (klasifikasi dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi (klasifikasi, regresi) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini keterkaitan aplikasi (klasifikasi, regresi) dengan bahasan lain di buku ini dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Penerapan aplikasi (klasifikasi, regresi) pada kasus nyata") dan subbab berikutnya ("Salah tafsir yang lazim mengenai aplikasi (klasifikasi, regresi)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan aplikasi (klasifikasi, regresi) pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, aplikasi (klasifikasi, regresi) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai aplikasi (klasifikasi, regresi)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kecerdasan Artifisial dan Pembelajaran Mesin, subbab ini menempati simpul yang menghubungkan keterkaitan aplikasi (klasifikasi, regresi) dengan bahasan lain di buku ini dengan pakem LSTM dan GRU menangani data berurutan; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>E. Salah tafsir yang lazim mengenai aplikasi (klasifikasi, regresi)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (klasifikasi, regresi) secara tepat dalam rangkaian keterkaitan aplikasi (klasifikasi, regresi) dengan bahasan lain di buku ini. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil aplikasi (klasifikasi dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai aplikasi (klasifikasi dalam keterkaitan aplikasi (klasifikasi, regresi) dengan bahasan lain di buku ini</li>
    <li>Pokok regresi) pada subbab ini</li>
    <li>Kerangka: aturan rantai menggerakkan backpropagation; dimensi hitung terkait: dropout dan normalisasi batch menahan overfitting</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi (klasifikasi, regresi), dibaca persis dalam pakem kelompok Deep Learning dan Jaringan Saraf: LSTM dan GRU menangani data berurutan. Istilah penyusunnya — aplikasi (klasifikasi; regresi) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam keterkaitan aplikasi (klasifikasi, regresi) dengan bahasan lain di buku ini. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: aturan rantai menggerakkan backpropagation. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi (klasifikasi, regresi).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi (klasifikasi, regresi), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang keterkaitan aplikasi (klasifikasi, regresi) dengan bahasan lain di buku ini yang memuat aplikasi (klasifikasi: diketahui dan ditanyakan ditulis lebih dulu, pakem Adam dan SGD adalah pengoptimal pelatihan jaringan diterapkan pada aplikasi (klasifikasi, regresi) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi (klasifikasi diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi (klasifikasi, regresi), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam keterkaitan aplikasi (klasifikasi, regresi) dengan bahasan lain di buku ini. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model aplikasi (klasifikasi, regresi)") dan subbab berikutnya ("Sejarah singkat pemahaman tentang aplikasi (klasifikasi, regresi)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model aplikasi (klasifikasi, regresi)" sebagai bekal masuk; tanpa bekal itu, aplikasi (klasifikasi, regresi) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang aplikasi (klasifikasi, regresi)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kecerdasan Artifisial dan Pembelajaran Mesin, pokok ini bertumpu pada pakem fitur dipelajari hierarkis dari garis sampai objek dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada aplikasi (klasifikasi, regresi) ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (aturan rantai menggerakkan backpropagation); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>F. Sejarah singkat pemahaman tentang aplikasi (klasifikasi, regresi)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (klasifikasi, regresi) secara tepat dalam rangkaian keterkaitan aplikasi (klasifikasi, regresi) dengan bahasan lain di buku ini. Pada akhir subbab, pembaca sanggup membedakan aplikasi (klasifikasi dari regresi) dan memilih pendekatan yang tepat untuk masing-masing di dalam keterkaitan aplikasi (klasifikasi, regresi) dengan bahasan lain di buku ini.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang aplikasi (klasifikasi dalam keterkaitan aplikasi (klasifikasi, regresi) dengan bahasan lain di buku ini</li>
    <li>Pokok regresi) pada subbab ini</li>
    <li>Kerangka: dropout dan normalisasi batch menahan overfitting; dimensi hitung terkait: Adam dan SGD adalah pengoptimal pelatihan jaringan</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aplikasi (klasifikasi, regresi) sebagaimana dirumuskan pakem kelompok Deep Learning dan Jaringan Saraf: Adam dan SGD adalah pengoptimal pelatihan jaringan. Istilah penyusunnya — aplikasi (klasifikasi; regresi) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam keterkaitan aplikasi (klasifikasi, regresi) dengan bahasan lain di buku ini. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aplikasi (klasifikasi, regresi) diringkas oleh pakem kelompok berikut: fitur dipelajari hierarkis dari garis sampai objek. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aplikasi (klasifikasi, regresi) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aplikasi (klasifikasi dari awal sampai akhir: rumusan soal, penerapan pakem aturan rantai menggerakkan backpropagation pada aplikasi (klasifikasi, regresi), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aplikasi (klasifikasi yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aplikasi (klasifikasi, regresi) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam keterkaitan aplikasi (klasifikasi, regresi) dengan bahasan lain di buku ini. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai aplikasi (klasifikasi, regresi)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai aplikasi (klasifikasi, regresi)" sebagai bekal masuk; tanpa bekal itu, aplikasi (klasifikasi, regresi) kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal keterkaitan aplikasi (klasifikasi, regresi) dengan bahasan lain di buku ini untuk dipakai pada bab berikutnya, "Pertanyaan terbuka seputar gradient descent". Kedudukan subbab ini pada cabang Kecerdasan Artifisial dan Pembelajaran Mesin ditopang oleh pakem dropout dan normalisasi batch menahan overfitting; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aplikasi (klasifikasi, regresi) sebagai bahan mentahnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 6: Pertanyaan terbuka seputar gradient descent</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Jaringan Saraf: Perceptron hingga Backpropagation" (Bidang Ilmu Komputer, cabang Kecerdasan Artifisial dan Pembelajaran Mesin, kelompok Deep Learning dan Jaringan Saraf). Isi bab bergerak melalui besaran penentu dan hubungan dasar gradient descent; Penerapan gradient descent pada kasus nyata; Batas keabsahan dan kegagalan model gradient descent; Pertanyaan terbuka terkait gradient descent. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan pertanyaan terbuka seputar gradient descent sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar gradient descent</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan gradient descent secara tepat dalam rangkaian pertanyaan terbuka seputar gradient descent. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok gradient descent tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam pertanyaan terbuka seputar gradient descent</li>
    <li>Pokok hubungan dasar gradient descent pada subbab ini</li>
    <li>Kerangka: bobot bersama CNN memangkas jumlah parameter; dimensi hitung terkait: LSTM dan GRU menangani data berurutan</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: gradient descent dipahami mengikuti pakem kelompok Deep Learning dan Jaringan Saraf — LSTM dan GRU menangani data berurutan. Unsur istilah yang menyusunnya (gradient descent) diurai lebih dulu, sebab kekeliruan pada pertanyaan terbuka seputar gradient descent umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada gradient descent bertumpu pada pakem kelompok ini: Adam dan SGD adalah pengoptimal pelatihan jaringan. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal gradient descent dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi pertanyaan terbuka seputar gradient descent diambil kasus yang memuat gradient descent, lalu gradient descent dikerjakan mengikuti pakem bobot bersama CNN memangkas jumlah parameter sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data gradient descent dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga gradient descent harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini pertanyaan terbuka seputar gradient descent dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Penerapan gradient descent pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, gradient descent meletakkan bekal bagi seluruh rangkaian pertanyaan terbuka seputar gradient descent. Ke depan, hasilnya diteruskan ke "Penerapan gradient descent pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kecerdasan Artifisial dan Pembelajaran Mesin, subbab ini menempati simpul yang menghubungkan pertanyaan terbuka seputar gradient descent dengan pakem fitur dipelajari hierarkis dari garis sampai objek; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada gradient descent, kekeliruan khas pembaca adalah tertukar antara gradient descent dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>B. Penerapan gradient descent pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan gradient descent secara tepat dalam rangkaian pertanyaan terbuka seputar gradient descent. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil gradient descent dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan gradient descent pada kasus nyata dalam pertanyaan terbuka seputar gradient descent</li>
    <li>Kerangka: bobot bersama CNN memangkas jumlah parameter; kerangka kerja terkait: Adam dan SGD adalah pengoptimal pelatihan jaringan</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah gradient descent, dibaca persis dalam pakem kelompok Deep Learning dan Jaringan Saraf: bobot bersama CNN memangkas jumlah parameter. Istilah penyusunnya — gradient descent — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam pertanyaan terbuka seputar gradient descent. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: aturan rantai menggerakkan backpropagation. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks gradient descent.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada gradient descent, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang pertanyaan terbuka seputar gradient descent yang memuat gradient descent: diketahui dan ditanyakan ditulis lebih dulu, pakem fitur dipelajari hierarkis dari garis sampai objek diterapkan pada gradient descent baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada gradient descent diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada gradient descent, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini pertanyaan terbuka seputar gradient descent dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar gradient descent") dan subbab berikutnya ("Batas keabsahan dan kegagalan model gradient descent") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar gradient descent" sebagai bekal masuk; tanpa bekal itu, gradient descent kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model gradient descent", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kecerdasan Artifisial dan Pembelajaran Mesin, pokok ini bertumpu pada pakem LSTM dan GRU menangani data berurutan dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada gradient descent ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (aturan rantai menggerakkan backpropagation); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>C. Batas keabsahan dan kegagalan model gradient descent</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan gradient descent secara tepat dalam rangkaian pertanyaan terbuka seputar gradient descent. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai gradient descent — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam pertanyaan terbuka seputar gradient descent</li>
    <li>Pokok kegagalan model gradient descent pada subbab ini</li>
    <li>Kerangka: bobot bersama CNN memangkas jumlah parameter; dimensi hitung terkait: aturan rantai menggerakkan backpropagation</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti gradient descent sebagaimana dirumuskan pakem kelompok Deep Learning dan Jaringan Saraf: bobot bersama CNN memangkas jumlah parameter. Istilah penyusunnya — gradient descent — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam pertanyaan terbuka seputar gradient descent. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur gradient descent diringkas oleh pakem kelompok berikut: aturan rantai menggerakkan backpropagation. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi gradient descent pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus gradient descent dari awal sampai akhir: rumusan soal, penerapan pakem dropout dan normalisasi batch menahan overfitting pada gradient descent, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data gradient descent yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang gradient descent dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pertanyaan terbuka seputar gradient descent. Ruang subbab sebelumnya ("Penerapan gradient descent pada kasus nyata") dan subbab berikutnya ("Pertanyaan terbuka terkait gradient descent") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan gradient descent pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, gradient descent kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait gradient descent", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kecerdasan Artifisial dan Pembelajaran Mesin ditopang oleh pakem fitur dipelajari hierarkis dari garis sampai objek; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil gradient descent sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>D. Pertanyaan terbuka terkait gradient descent</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan gradient descent secara tepat dalam rangkaian pertanyaan terbuka seputar gradient descent. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil gradient descent dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait gradient descent dalam pertanyaan terbuka seputar gradient descent</li>
    <li>Kerangka: fitur dipelajari hierarkis dari garis sampai objek; dimensi hitung terkait: dropout dan normalisasi batch menahan overfitting</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: gradient descent dipahami mengikuti pakem kelompok Deep Learning dan Jaringan Saraf — Adam dan SGD adalah pengoptimal pelatihan jaringan. Istilah penyusunnya — gradient descent — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam pertanyaan terbuka seputar gradient descent. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada gradient descent bertumpu pada pakem kelompok ini: bobot bersama CNN memangkas jumlah parameter. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal gradient descent dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi pertanyaan terbuka seputar gradient descent diambil kasus yang memuat gradient descent, lalu gradient descent dikerjakan mengikuti pakem LSTM dan GRU menangani data berurutan sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data gradient descent dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga gradient descent harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pertanyaan terbuka seputar gradient descent. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model gradient descent") dan subbab berikutnya ("Sejarah singkat pemahaman tentang gradient descent") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model gradient descent" sebagai bekal masuk; tanpa bekal itu, gradient descent kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang gradient descent", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kecerdasan Artifisial dan Pembelajaran Mesin, subbab ini menempati simpul yang menghubungkan pertanyaan terbuka seputar gradient descent dengan pakem fitur dipelajari hierarkis dari garis sampai objek; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>E. Sejarah singkat pemahaman tentang gradient descent</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan gradient descent secara tepat dalam rangkaian pertanyaan terbuka seputar gradient descent. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil gradient descent dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang gradient descent dalam pertanyaan terbuka seputar gradient descent</li>
    <li>Kerangka: bobot bersama CNN memangkas jumlah parameter; dimensi hitung terkait: fitur dipelajari hierarkis dari garis sampai objek</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah gradient descent, dibaca persis dalam pakem kelompok Deep Learning dan Jaringan Saraf: Adam dan SGD adalah pengoptimal pelatihan jaringan. Unsur istilah yang menyusunnya (gradient descent) diurai lebih dulu, sebab kekeliruan pada pertanyaan terbuka seputar gradient descent umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: bobot bersama CNN memangkas jumlah parameter. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks gradient descent.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada gradient descent, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang pertanyaan terbuka seputar gradient descent yang memuat gradient descent: diketahui dan ditanyakan ditulis lebih dulu, pakem fitur dipelajari hierarkis dari garis sampai objek diterapkan pada gradient descent baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada gradient descent diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada gradient descent, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pertanyaan terbuka seputar gradient descent. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait gradient descent") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam gradient descent") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait gradient descent" sebagai bekal masuk; tanpa bekal itu, gradient descent kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam gradient descent", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kecerdasan Artifisial dan Pembelajaran Mesin, pokok ini bertumpu pada pakem aturan rantai menggerakkan backpropagation dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>F. Perbandingan dengan pendekatan lain dalam gradient descent</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan gradient descent secara tepat dalam rangkaian pertanyaan terbuka seputar gradient descent. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok gradient descent tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam gradient descent dalam pertanyaan terbuka seputar gradient descent</li>
    <li>Kerangka: LSTM dan GRU menangani data berurutan; dimensi hitung terkait: dropout dan normalisasi batch menahan overfitting</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti gradient descent sebagaimana dirumuskan pakem kelompok Deep Learning dan Jaringan Saraf: dropout dan normalisasi batch menahan overfitting. Istilah penyusunnya — gradient descent — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam pertanyaan terbuka seputar gradient descent. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur gradient descent diringkas oleh pakem kelompok berikut: Adam dan SGD adalah pengoptimal pelatihan jaringan. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi gradient descent pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus gradient descent dari awal sampai akhir: rumusan soal, penerapan pakem fitur dipelajari hierarkis dari garis sampai objek pada gradient descent, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data gradient descent yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang gradient descent dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini pertanyaan terbuka seputar gradient descent dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang gradient descent") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang gradient descent" sebagai bekal masuk; tanpa bekal itu, gradient descent kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal pertanyaan terbuka seputar gradient descent untuk dipakai pada bab berikutnya, "Pendalaman: overfitting, dropout)". Kedudukan subbab ini pada cabang Kecerdasan Artifisial dan Pembelajaran Mesin ditopang oleh pakem LSTM dan GRU menangani data berurutan; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil gradient descent sebagai bahan mentahnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 7: Pendalaman: overfitting, dropout)</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Jaringan Saraf: Perceptron hingga Backpropagation" (Bidang Ilmu Komputer, cabang Kecerdasan Artifisial dan Pembelajaran Mesin, kelompok Deep Learning dan Jaringan Saraf). Isi bab bergerak melalui pengertian overfitting, dropout) dan kedudukannya dalam bab ini; Bukti, data, dan contoh pendukung overfitting, dropout); Penerapan overfitting, dropout) pada kasus nyata; Batas keabsahan dan kegagalan model overfitting, dropout). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan pendalaman: overfitting, dropout) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian overfitting, dropout) dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan overfitting, dropout) secara tepat dalam rangkaian pendalaman: overfitting, dropout). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil overfitting dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian overfitting dalam pendalaman: overfitting, dropout)</li>
    <li>Pokok dropout) pada subbab ini</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: Adam dan SGD adalah pengoptimal pelatihan jaringan; dimensi hitung terkait: dropout dan normalisasi batch menahan overfitting</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah overfitting, dropout), dibaca persis dalam pakem kelompok Deep Learning dan Jaringan Saraf: dropout dan normalisasi batch menahan overfitting. Pembaca dikenalkan pada kosakata pokoknya — overfitting; dropout) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di pendalaman: overfitting, dropout), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: fitur dipelajari hierarkis dari garis sampai objek. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks overfitting, dropout).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada overfitting, dropout), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang pendalaman: overfitting, dropout) yang memuat overfitting: diketahui dan ditanyakan ditulis lebih dulu, pakem Adam dan SGD adalah pengoptimal pelatihan jaringan diterapkan pada overfitting, dropout) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada overfitting diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada overfitting, dropout), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pendalaman: overfitting, dropout). Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung overfitting, dropout)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, overfitting, dropout) meletakkan bekal bagi seluruh rangkaian pendalaman: overfitting, dropout). Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung overfitting, dropout)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kecerdasan Artifisial dan Pembelajaran Mesin, pokok ini bertumpu pada pakem bobot bersama CNN memangkas jumlah parameter dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung overfitting, dropout)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan overfitting, dropout) secara tepat dalam rangkaian pendalaman: overfitting, dropout). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil overfitting dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam pendalaman: overfitting, dropout)</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung overfitting pada subbab ini</li>
    <li>Kerangka: aturan rantai menggerakkan backpropagation; kerangka kerja terkait: bobot bersama CNN memangkas jumlah parameter</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti overfitting, dropout) sebagaimana dirumuskan pakem kelompok Deep Learning dan Jaringan Saraf: dropout dan normalisasi batch menahan overfitting. Unsur istilah yang menyusunnya (overfitting; dropout)) diurai lebih dulu, sebab kekeliruan pada pendalaman: overfitting, dropout) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur overfitting, dropout) diringkas oleh pakem kelompok berikut: fitur dipelajari hierarkis dari garis sampai objek. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi overfitting, dropout) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus overfitting dari awal sampai akhir: rumusan soal, penerapan pakem LSTM dan GRU menangani data berurutan pada overfitting, dropout), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data overfitting yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang overfitting, dropout) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pendalaman: overfitting, dropout). Ruang subbab sebelumnya ("Pengertian overfitting, dropout) dan kedudukannya dalam bab ini") dan subbab berikutnya ("Penerapan overfitting, dropout) pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian overfitting, dropout) dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, overfitting, dropout) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan overfitting, dropout) pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kecerdasan Artifisial dan Pembelajaran Mesin ditopang oleh pakem aturan rantai menggerakkan backpropagation; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil overfitting, dropout) sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>C. Penerapan overfitting, dropout) pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan overfitting, dropout) secara tepat dalam rangkaian pendalaman: overfitting, dropout). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil overfitting dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan overfitting dalam pendalaman: overfitting, dropout)</li>
    <li>Pokok dropout) pada kasus nyata pada subbab ini</li>
    <li>Kerangka: Adam dan SGD adalah pengoptimal pelatihan jaringan; dimensi hitung terkait: fitur dipelajari hierarkis dari garis sampai objek</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: overfitting, dropout) dipahami mengikuti pakem kelompok Deep Learning dan Jaringan Saraf — dropout dan normalisasi batch menahan overfitting. Unsur istilah yang menyusunnya (overfitting; dropout)) diurai lebih dulu, sebab kekeliruan pada pendalaman: overfitting, dropout) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada overfitting, dropout) bertumpu pada pakem kelompok ini: fitur dipelajari hierarkis dari garis sampai objek. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal overfitting, dropout) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi pendalaman: overfitting, dropout) diambil kasus yang memuat overfitting, lalu overfitting, dropout) dikerjakan mengikuti pakem aturan rantai menggerakkan backpropagation sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data overfitting dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga overfitting, dropout) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pendalaman: overfitting, dropout). Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung overfitting, dropout)") dan subbab berikutnya ("Batas keabsahan dan kegagalan model overfitting, dropout)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung overfitting, dropout)" sebagai bekal masuk; tanpa bekal itu, overfitting, dropout) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model overfitting, dropout)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kecerdasan Artifisial dan Pembelajaran Mesin, subbab ini menempati simpul yang menghubungkan pendalaman: overfitting, dropout) dengan pakem bobot bersama CNN memangkas jumlah parameter; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada overfitting, dropout), kekeliruan khas pembaca adalah tertukar antara overfitting dan dropout), serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>D. Batas keabsahan dan kegagalan model overfitting, dropout)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan overfitting, dropout) secara tepat dalam rangkaian pendalaman: overfitting, dropout). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil overfitting dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam pendalaman: overfitting, dropout)</li>
    <li>Pokok kegagalan model overfitting pada subbab ini</li>
    <li>Pokok dropout) pada subbab ini</li>
    <li>Kerangka: Adam dan SGD adalah pengoptimal pelatihan jaringan; kerangka kerja terkait: LSTM dan GRU menangani data berurutan</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah overfitting, dropout), dibaca persis dalam pakem kelompok Deep Learning dan Jaringan Saraf: dropout dan normalisasi batch menahan overfitting. Istilah penyusunnya — overfitting; dropout) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam pendalaman: overfitting, dropout). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: aturan rantai menggerakkan backpropagation. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks overfitting, dropout).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada overfitting, dropout), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang pendalaman: overfitting, dropout) yang memuat overfitting: diketahui dan ditanyakan ditulis lebih dulu, pakem Adam dan SGD adalah pengoptimal pelatihan jaringan diterapkan pada overfitting, dropout) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada overfitting diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada overfitting, dropout), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini pendalaman: overfitting, dropout) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Penerapan overfitting, dropout) pada kasus nyata") dan subbab berikutnya ("Pertanyaan terbuka terkait overfitting, dropout)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan overfitting, dropout) pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, overfitting, dropout) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait overfitting, dropout)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kecerdasan Artifisial dan Pembelajaran Mesin, pokok ini bertumpu pada pakem bobot bersama CNN memangkas jumlah parameter dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>E. Pertanyaan terbuka terkait overfitting, dropout)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan overfitting, dropout) secara tepat dalam rangkaian pendalaman: overfitting, dropout). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil overfitting dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait overfitting dalam pendalaman: overfitting, dropout)</li>
    <li>Pokok dropout) pada subbab ini</li>
    <li>Kerangka: dropout dan normalisasi batch menahan overfitting; kerangka kerja terkait: Adam dan SGD adalah pengoptimal pelatihan jaringan</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah overfitting, dropout), dibaca persis dalam pakem kelompok Deep Learning dan Jaringan Saraf: dropout dan normalisasi batch menahan overfitting. Istilah penyusunnya — overfitting; dropout) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam pendalaman: overfitting, dropout). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: Adam dan SGD adalah pengoptimal pelatihan jaringan. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks overfitting, dropout).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada overfitting, dropout), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang pendalaman: overfitting, dropout) yang memuat overfitting: diketahui dan ditanyakan ditulis lebih dulu, pakem bobot bersama CNN memangkas jumlah parameter diterapkan pada overfitting, dropout) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada overfitting diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada overfitting, dropout), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pendalaman: overfitting, dropout). Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model overfitting, dropout)") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan overfitting, dropout)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model overfitting, dropout)" sebagai bekal masuk; tanpa bekal itu, overfitting, dropout) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan overfitting, dropout)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kecerdasan Artifisial dan Pembelajaran Mesin, pokok ini bertumpu pada pakem aturan rantai menggerakkan backpropagation dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>F. Teknik pengukuran yang terkait dengan overfitting, dropout)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan overfitting, dropout) secara tepat dalam rangkaian pendalaman: overfitting, dropout). Pada akhir subbab, pembaca sanggup membedakan overfitting dari dropout) dan memilih pendekatan yang tepat untuk masing-masing di dalam pendalaman: overfitting, dropout).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan overfitting dalam pendalaman: overfitting, dropout)</li>
    <li>Pokok dropout) pada subbab ini</li>
    <li>Kerangka: LSTM dan GRU menangani data berurutan; dimensi hitung terkait: aturan rantai menggerakkan backpropagation</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: overfitting, dropout) dipahami mengikuti pakem kelompok Deep Learning dan Jaringan Saraf — dropout dan normalisasi batch menahan overfitting. Pembaca dikenalkan pada kosakata pokoknya — overfitting; dropout) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di pendalaman: overfitting, dropout), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada overfitting, dropout) bertumpu pada pakem kelompok ini: Adam dan SGD adalah pengoptimal pelatihan jaringan. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal overfitting, dropout) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi pendalaman: overfitting, dropout) diambil kasus yang memuat overfitting, lalu overfitting, dropout) dikerjakan mengikuti pakem fitur dipelajari hierarkis dari garis sampai objek sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data overfitting dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga overfitting, dropout) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini pendalaman: overfitting, dropout) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait overfitting, dropout)") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam overfitting, dropout)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait overfitting, dropout)" sebagai bekal masuk; tanpa bekal itu, overfitting, dropout) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam overfitting, dropout)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kecerdasan Artifisial dan Pembelajaran Mesin, subbab ini menempati simpul yang menghubungkan pendalaman: overfitting, dropout) dengan pakem LSTM dan GRU menangani data berurutan; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada overfitting, dropout), kekeliruan khas pembaca adalah tertukar antara overfitting dan dropout), serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>G. Perbandingan dengan pendekatan lain dalam overfitting, dropout)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan overfitting, dropout) secara tepat dalam rangkaian pendalaman: overfitting, dropout). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok overfitting tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam overfitting dalam pendalaman: overfitting, dropout)</li>
    <li>Pokok dropout) pada subbab ini</li>
    <li>Kerangka: fitur dipelajari hierarkis dari garis sampai objek; kerangka kerja terkait: bobot bersama CNN memangkas jumlah parameter</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah overfitting, dropout), dibaca persis dalam pakem kelompok Deep Learning dan Jaringan Saraf: dropout dan normalisasi batch menahan overfitting. Pembaca dikenalkan pada kosakata pokoknya — overfitting; dropout) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di pendalaman: overfitting, dropout), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: LSTM dan GRU menangani data berurutan. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks overfitting, dropout).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada overfitting, dropout), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang pendalaman: overfitting, dropout) yang memuat overfitting: diketahui dan ditanyakan ditulis lebih dulu, pakem Adam dan SGD adalah pengoptimal pelatihan jaringan diterapkan pada overfitting, dropout) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada overfitting diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada overfitting, dropout), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pendalaman: overfitting, dropout). Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan overfitting, dropout)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan overfitting, dropout)" sebagai bekal masuk; tanpa bekal itu, overfitting, dropout) kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal pendalaman: overfitting, dropout) untuk dipakai pada bab berikutnya, "Contoh penerapan gagasan overfitting, dropout)". Pada peta cabang Kecerdasan Artifisial dan Pembelajaran Mesin, pokok ini bertumpu pada pakem aturan rantai menggerakkan backpropagation dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 8: Contoh penerapan gagasan overfitting, dropout)</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Jaringan Saraf: Perceptron hingga Backpropagation" (Bidang Ilmu Komputer, cabang Kecerdasan Artifisial dan Pembelajaran Mesin, kelompok Deep Learning dan Jaringan Saraf). Isi bab bergerak melalui mekanisme overfitting, dropout) langkah demi langkah; Bukti, data, dan contoh pendukung overfitting, dropout); Batas keabsahan dan kegagalan model overfitting, dropout); Salah tafsir yang lazim mengenai overfitting, dropout). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan contoh penerapan gagasan overfitting, dropout) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Mekanisme overfitting, dropout) langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan overfitting, dropout) secara tepat dalam rangkaian contoh penerapan gagasan overfitting, dropout). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil overfitting dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme overfitting dalam contoh penerapan gagasan overfitting, dropout)</li>
    <li>Pokok dropout) langkah demi langkah pada subbab ini</li>
    <li>Kerangka: aturan rantai menggerakkan backpropagation; dimensi hitung terkait: fitur dipelajari hierarkis dari garis sampai objek</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti overfitting, dropout) sebagaimana dirumuskan pakem kelompok Deep Learning dan Jaringan Saraf: dropout dan normalisasi batch menahan overfitting. Istilah penyusunnya — overfitting; dropout) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam contoh penerapan gagasan overfitting, dropout). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur overfitting, dropout) diringkas oleh pakem kelompok berikut: aturan rantai menggerakkan backpropagation. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi overfitting, dropout) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus overfitting dari awal sampai akhir: rumusan soal, penerapan pakem fitur dipelajari hierarkis dari garis sampai objek pada overfitting, dropout), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data overfitting yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang overfitting, dropout) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam contoh penerapan gagasan overfitting, dropout). Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung overfitting, dropout)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, overfitting, dropout) meletakkan bekal bagi seluruh rangkaian contoh penerapan gagasan overfitting, dropout). Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung overfitting, dropout)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kecerdasan Artifisial dan Pembelajaran Mesin ditopang oleh pakem LSTM dan GRU menangani data berurutan; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil overfitting, dropout) sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada overfitting, dropout) rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam contoh penerapan gagasan overfitting, dropout). Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem aturan rantai menggerakkan backpropagation, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung overfitting, dropout)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan overfitting, dropout) secara tepat dalam rangkaian contoh penerapan gagasan overfitting, dropout). Pada akhir subbab, pembaca sanggup membedakan overfitting dari dropout) dan memilih pendekatan yang tepat untuk masing-masing di dalam contoh penerapan gagasan overfitting, dropout).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam contoh penerapan gagasan overfitting, dropout)</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung overfitting pada subbab ini</li>
    <li>Kerangka: Adam dan SGD adalah pengoptimal pelatihan jaringan; kerangka kerja terkait: LSTM dan GRU menangani data berurutan</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: overfitting, dropout) dipahami mengikuti pakem kelompok Deep Learning dan Jaringan Saraf — dropout dan normalisasi batch menahan overfitting. Unsur istilah yang menyusunnya (overfitting; dropout)) diurai lebih dulu, sebab kekeliruan pada contoh penerapan gagasan overfitting, dropout) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada overfitting, dropout) bertumpu pada pakem kelompok ini: LSTM dan GRU menangani data berurutan. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal overfitting, dropout) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi contoh penerapan gagasan overfitting, dropout) diambil kasus yang memuat overfitting, lalu overfitting, dropout) dikerjakan mengikuti pakem Adam dan SGD adalah pengoptimal pelatihan jaringan sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data overfitting dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga overfitting, dropout) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini contoh penerapan gagasan overfitting, dropout) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Mekanisme overfitting, dropout) langkah demi langkah") dan subbab berikutnya ("Batas keabsahan dan kegagalan model overfitting, dropout)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme overfitting, dropout) langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, overfitting, dropout) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model overfitting, dropout)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kecerdasan Artifisial dan Pembelajaran Mesin, subbab ini menempati simpul yang menghubungkan contoh penerapan gagasan overfitting, dropout) dengan pakem aturan rantai menggerakkan backpropagation; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>C. Batas keabsahan dan kegagalan model overfitting, dropout)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan overfitting, dropout) secara tepat dalam rangkaian contoh penerapan gagasan overfitting, dropout). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil overfitting dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam contoh penerapan gagasan overfitting, dropout)</li>
    <li>Pokok kegagalan model overfitting pada subbab ini</li>
    <li>Pokok dropout) pada subbab ini</li>
    <li>Kerangka: fitur dipelajari hierarkis dari garis sampai objek; kerangka kerja terkait: bobot bersama CNN memangkas jumlah parameter</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti overfitting, dropout) sebagaimana dirumuskan pakem kelompok Deep Learning dan Jaringan Saraf: dropout dan normalisasi batch menahan overfitting. Pembaca dikenalkan pada kosakata pokoknya — overfitting; dropout) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di contoh penerapan gagasan overfitting, dropout), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur overfitting, dropout) diringkas oleh pakem kelompok berikut: LSTM dan GRU menangani data berurutan. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi overfitting, dropout) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus overfitting dari awal sampai akhir: rumusan soal, penerapan pakem aturan rantai menggerakkan backpropagation pada overfitting, dropout), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data overfitting yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang overfitting, dropout) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam contoh penerapan gagasan overfitting, dropout). Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung overfitting, dropout)") dan subbab berikutnya ("Salah tafsir yang lazim mengenai overfitting, dropout)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung overfitting, dropout)" sebagai bekal masuk; tanpa bekal itu, overfitting, dropout) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai overfitting, dropout)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kecerdasan Artifisial dan Pembelajaran Mesin ditopang oleh pakem bobot bersama CNN memangkas jumlah parameter; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil overfitting, dropout) sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>D. Salah tafsir yang lazim mengenai overfitting, dropout)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan overfitting, dropout) secara tepat dalam rangkaian contoh penerapan gagasan overfitting, dropout). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai overfitting — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai overfitting dalam contoh penerapan gagasan overfitting, dropout)</li>
    <li>Pokok dropout) pada subbab ini</li>
    <li>Kerangka: fitur dipelajari hierarkis dari garis sampai objek; dimensi hitung terkait: aturan rantai menggerakkan backpropagation</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti overfitting, dropout) sebagaimana dirumuskan pakem kelompok Deep Learning dan Jaringan Saraf: dropout dan normalisasi batch menahan overfitting. Pembaca dikenalkan pada kosakata pokoknya — overfitting; dropout) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di contoh penerapan gagasan overfitting, dropout), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur overfitting, dropout) diringkas oleh pakem kelompok berikut: fitur dipelajari hierarkis dari garis sampai objek. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi overfitting, dropout) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus overfitting dari awal sampai akhir: rumusan soal, penerapan pakem LSTM dan GRU menangani data berurutan pada overfitting, dropout), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data overfitting yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang overfitting, dropout) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam contoh penerapan gagasan overfitting, dropout). Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model overfitting, dropout)") dan subbab berikutnya ("Pertanyaan terbuka terkait overfitting, dropout)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model overfitting, dropout)" sebagai bekal masuk; tanpa bekal itu, overfitting, dropout) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait overfitting, dropout)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kecerdasan Artifisial dan Pembelajaran Mesin ditopang oleh pakem bobot bersama CNN memangkas jumlah parameter; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil overfitting, dropout) sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada overfitting, dropout) rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam contoh penerapan gagasan overfitting, dropout). Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem fitur dipelajari hierarkis dari garis sampai objek, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>E. Pertanyaan terbuka terkait overfitting, dropout)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan overfitting, dropout) secara tepat dalam rangkaian contoh penerapan gagasan overfitting, dropout). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai overfitting — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait overfitting dalam contoh penerapan gagasan overfitting, dropout)</li>
    <li>Pokok dropout) pada subbab ini</li>
    <li>Kerangka: LSTM dan GRU menangani data berurutan; kerangka kerja terkait: fitur dipelajari hierarkis dari garis sampai objek</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: overfitting, dropout) dipahami mengikuti pakem kelompok Deep Learning dan Jaringan Saraf — dropout dan normalisasi batch menahan overfitting. Pembaca dikenalkan pada kosakata pokoknya — overfitting; dropout) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di contoh penerapan gagasan overfitting, dropout), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada overfitting, dropout) bertumpu pada pakem kelompok ini: bobot bersama CNN memangkas jumlah parameter. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal overfitting, dropout) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi contoh penerapan gagasan overfitting, dropout) diambil kasus yang memuat overfitting, lalu overfitting, dropout) dikerjakan mengikuti pakem fitur dipelajari hierarkis dari garis sampai objek sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data overfitting dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga overfitting, dropout) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam contoh penerapan gagasan overfitting, dropout). Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai overfitting, dropout)") dan subbab berikutnya ("Sintesis sementara mengenai overfitting, dropout)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai overfitting, dropout)" sebagai bekal masuk; tanpa bekal itu, overfitting, dropout) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai overfitting, dropout)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kecerdasan Artifisial dan Pembelajaran Mesin, subbab ini menempati simpul yang menghubungkan contoh penerapan gagasan overfitting, dropout) dengan pakem Adam dan SGD adalah pengoptimal pelatihan jaringan; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>F. Sintesis sementara mengenai overfitting, dropout)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan overfitting, dropout) secara tepat dalam rangkaian contoh penerapan gagasan overfitting, dropout). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil overfitting dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai overfitting dalam contoh penerapan gagasan overfitting, dropout)</li>
    <li>Pokok dropout) pada subbab ini</li>
    <li>Kerangka: Adam dan SGD adalah pengoptimal pelatihan jaringan; kerangka kerja terkait: LSTM dan GRU menangani data berurutan</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah overfitting, dropout), dibaca persis dalam pakem kelompok Deep Learning dan Jaringan Saraf: dropout dan normalisasi batch menahan overfitting. Istilah penyusunnya — overfitting; dropout) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam contoh penerapan gagasan overfitting, dropout). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: bobot bersama CNN memangkas jumlah parameter. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks overfitting, dropout).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada overfitting, dropout), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang contoh penerapan gagasan overfitting, dropout) yang memuat overfitting: diketahui dan ditanyakan ditulis lebih dulu, pakem fitur dipelajari hierarkis dari garis sampai objek diterapkan pada overfitting, dropout) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada overfitting diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada overfitting, dropout), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini contoh penerapan gagasan overfitting, dropout) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait overfitting, dropout)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait overfitting, dropout)" sebagai bekal masuk; tanpa bekal itu, overfitting, dropout) kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal contoh penerapan gagasan overfitting, dropout) untuk dipakai pada bab berikutnya, "Studi kasus: gradient descent pada sistem nyata". Pada peta cabang Kecerdasan Artifisial dan Pembelajaran Mesin, pokok ini bertumpu pada pakem aturan rantai menggerakkan backpropagation dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 9: Studi kasus: gradient descent pada sistem nyata</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Jaringan Saraf: Perceptron hingga Backpropagation" (Bidang Ilmu Komputer, cabang Kecerdasan Artifisial dan Pembelajaran Mesin, kelompok Deep Learning dan Jaringan Saraf). Isi bab bergerak melalui besaran penentu dan hubungan dasar gradient descent; Mekanisme gradient descent langkah demi langkah; Bukti, data, dan contoh pendukung gradient descent; Pertanyaan terbuka terkait gradient descent. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan studi kasus: gradient descent pada sistem nyata sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar gradient descent</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan gradient descent secara tepat dalam rangkaian studi kasus: gradient descent pada sistem nyata. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil gradient descent dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam studi kasus: gradient descent pada sistem nyata</li>
    <li>Pokok hubungan dasar gradient descent pada subbab ini</li>
    <li>Kerangka: LSTM dan GRU menangani data berurutan; kerangka kerja terkait: Adam dan SGD adalah pengoptimal pelatihan jaringan</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: gradient descent dipahami mengikuti pakem kelompok Deep Learning dan Jaringan Saraf — bobot bersama CNN memangkas jumlah parameter. Istilah penyusunnya — gradient descent — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam studi kasus: gradient descent pada sistem nyata. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada gradient descent bertumpu pada pakem kelompok ini: aturan rantai menggerakkan backpropagation. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal gradient descent dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi studi kasus: gradient descent pada sistem nyata diambil kasus yang memuat gradient descent, lalu gradient descent dikerjakan mengikuti pakem Adam dan SGD adalah pengoptimal pelatihan jaringan sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data gradient descent dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga gradient descent harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini studi kasus: gradient descent pada sistem nyata dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Mekanisme gradient descent langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, gradient descent meletakkan bekal bagi seluruh rangkaian studi kasus: gradient descent pada sistem nyata. Ke depan, hasilnya diteruskan ke "Mekanisme gradient descent langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kecerdasan Artifisial dan Pembelajaran Mesin, subbab ini menempati simpul yang menghubungkan studi kasus: gradient descent pada sistem nyata dengan pakem LSTM dan GRU menangani data berurutan; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada gradient descent, kekeliruan khas pembaca adalah tertukar antara gradient descent dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>B. Mekanisme gradient descent langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan gradient descent secara tepat dalam rangkaian studi kasus: gradient descent pada sistem nyata. Pada akhir subbab, pembaca sanggup membedakan gradient descent dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam studi kasus: gradient descent pada sistem nyata.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme gradient descent langkah demi langkah dalam studi kasus: gradient descent pada sistem nyata</li>
    <li>Kerangka: Adam dan SGD adalah pengoptimal pelatihan jaringan; kerangka kerja terkait: bobot bersama CNN memangkas jumlah parameter</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah gradient descent, dibaca persis dalam pakem kelompok Deep Learning dan Jaringan Saraf: LSTM dan GRU menangani data berurutan. Unsur istilah yang menyusunnya (gradient descent) diurai lebih dulu, sebab kekeliruan pada studi kasus: gradient descent pada sistem nyata umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: dropout dan normalisasi batch menahan overfitting. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks gradient descent.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada gradient descent, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang studi kasus: gradient descent pada sistem nyata yang memuat gradient descent: diketahui dan ditanyakan ditulis lebih dulu, pakem bobot bersama CNN memangkas jumlah parameter diterapkan pada gradient descent baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada gradient descent diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada gradient descent, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam studi kasus: gradient descent pada sistem nyata. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar gradient descent") dan subbab berikutnya ("Bukti, data, dan contoh pendukung gradient descent") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar gradient descent" sebagai bekal masuk; tanpa bekal itu, gradient descent kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung gradient descent", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kecerdasan Artifisial dan Pembelajaran Mesin, pokok ini bertumpu pada pakem Adam dan SGD adalah pengoptimal pelatihan jaringan dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada gradient descent ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (dropout dan normalisasi batch menahan overfitting); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>C. Bukti, data, dan contoh pendukung gradient descent</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan gradient descent secara tepat dalam rangkaian studi kasus: gradient descent pada sistem nyata. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil gradient descent dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam studi kasus: gradient descent pada sistem nyata</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung gradient descent pada subbab ini</li>
    <li>Kerangka: bobot bersama CNN memangkas jumlah parameter; dimensi hitung terkait: aturan rantai menggerakkan backpropagation</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah gradient descent, dibaca persis dalam pakem kelompok Deep Learning dan Jaringan Saraf: fitur dipelajari hierarkis dari garis sampai objek. Pembaca dikenalkan pada kosakata pokoknya — gradient descent — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di studi kasus: gradient descent pada sistem nyata, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: bobot bersama CNN memangkas jumlah parameter. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks gradient descent.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada gradient descent, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang studi kasus: gradient descent pada sistem nyata yang memuat gradient descent: diketahui dan ditanyakan ditulis lebih dulu, pakem Adam dan SGD adalah pengoptimal pelatihan jaringan diterapkan pada gradient descent baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada gradient descent diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada gradient descent, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam studi kasus: gradient descent pada sistem nyata. Ruang subbab sebelumnya ("Mekanisme gradient descent langkah demi langkah") dan subbab berikutnya ("Pertanyaan terbuka terkait gradient descent") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme gradient descent langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, gradient descent kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait gradient descent", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kecerdasan Artifisial dan Pembelajaran Mesin, pokok ini bertumpu pada pakem LSTM dan GRU menangani data berurutan dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>D. Pertanyaan terbuka terkait gradient descent</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan gradient descent secara tepat dalam rangkaian studi kasus: gradient descent pada sistem nyata. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil gradient descent dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait gradient descent dalam studi kasus: gradient descent pada sistem nyata</li>
    <li>Kerangka: LSTM dan GRU menangani data berurutan; dimensi hitung terkait: aturan rantai menggerakkan backpropagation</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah gradient descent, dibaca persis dalam pakem kelompok Deep Learning dan Jaringan Saraf: Adam dan SGD adalah pengoptimal pelatihan jaringan. Istilah penyusunnya — gradient descent — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam studi kasus: gradient descent pada sistem nyata. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: bobot bersama CNN memangkas jumlah parameter. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks gradient descent.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada gradient descent, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang studi kasus: gradient descent pada sistem nyata yang memuat gradient descent: diketahui dan ditanyakan ditulis lebih dulu, pakem fitur dipelajari hierarkis dari garis sampai objek diterapkan pada gradient descent baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada gradient descent diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada gradient descent, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam studi kasus: gradient descent pada sistem nyata. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung gradient descent") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam gradient descent") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung gradient descent" sebagai bekal masuk; tanpa bekal itu, gradient descent kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam gradient descent", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kecerdasan Artifisial dan Pembelajaran Mesin, pokok ini bertumpu pada pakem dropout dan normalisasi batch menahan overfitting dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>E. Perbandingan dengan pendekatan lain dalam gradient descent</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan gradient descent secara tepat dalam rangkaian studi kasus: gradient descent pada sistem nyata. Pada akhir subbab, pembaca sanggup membedakan gradient descent dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam studi kasus: gradient descent pada sistem nyata.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam gradient descent dalam studi kasus: gradient descent pada sistem nyata</li>
    <li>Kerangka: bobot bersama CNN memangkas jumlah parameter; dimensi hitung terkait: fitur dipelajari hierarkis dari garis sampai objek</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti gradient descent sebagaimana dirumuskan pakem kelompok Deep Learning dan Jaringan Saraf: LSTM dan GRU menangani data berurutan. Pembaca dikenalkan pada kosakata pokoknya — gradient descent — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di studi kasus: gradient descent pada sistem nyata, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur gradient descent diringkas oleh pakem kelompok berikut: dropout dan normalisasi batch menahan overfitting. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi gradient descent pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus gradient descent dari awal sampai akhir: rumusan soal, penerapan pakem aturan rantai menggerakkan backpropagation pada gradient descent, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data gradient descent yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang gradient descent dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam studi kasus: gradient descent pada sistem nyata. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait gradient descent") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait gradient descent" sebagai bekal masuk; tanpa bekal itu, gradient descent kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal studi kasus: gradient descent pada sistem nyata untuk dipakai pada bab berikutnya, "Keterkaitan forward/backward dengan bahasan lain di buku ini". Kedudukan subbab ini pada cabang Kecerdasan Artifisial dan Pembelajaran Mesin ditopang oleh pakem bobot bersama CNN memangkas jumlah parameter; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil gradient descent sebagai bahan mentahnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 10: Keterkaitan forward/backward dengan bahasan lain di buku ini</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Jaringan Saraf: Perceptron hingga Backpropagation" (Bidang Ilmu Komputer, cabang Kecerdasan Artifisial dan Pembelajaran Mesin, kelompok Deep Learning dan Jaringan Saraf). Isi bab bergerak melalui pengertian forward/backward dan kedudukannya dalam bab ini; Penerapan forward/backward pada kasus nyata; Batas keabsahan dan kegagalan model forward/backward; Salah tafsir yang lazim mengenai forward/backward. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan keterkaitan forward/backward dengan bahasan lain di buku ini sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian forward/backward dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan forward/backward secara tepat dalam rangkaian keterkaitan forward/backward dengan bahasan lain di buku ini. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai forward/backward — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian forward/backward dalam keterkaitan forward/backward dengan bahasan lain di buku ini</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: aturan rantai menggerakkan backpropagation; dimensi hitung terkait: Adam dan SGD adalah pengoptimal pelatihan jaringan</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah forward/backward, dibaca persis dalam pakem kelompok Deep Learning dan Jaringan Saraf: dropout dan normalisasi batch menahan overfitting. Unsur istilah yang menyusunnya (forward/backward) diurai lebih dulu, sebab kekeliruan pada keterkaitan forward/backward dengan bahasan lain di buku ini umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: fitur dipelajari hierarkis dari garis sampai objek. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks forward/backward.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada forward/backward, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang keterkaitan forward/backward dengan bahasan lain di buku ini yang memuat forward/backward: diketahui dan ditanyakan ditulis lebih dulu, pakem aturan rantai menggerakkan backpropagation diterapkan pada forward/backward baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada forward/backward diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada forward/backward, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam keterkaitan forward/backward dengan bahasan lain di buku ini. Ruang subbab berikutnya ("Penerapan forward/backward pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, forward/backward meletakkan bekal bagi seluruh rangkaian keterkaitan forward/backward dengan bahasan lain di buku ini. Ke depan, hasilnya diteruskan ke "Penerapan forward/backward pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kecerdasan Artifisial dan Pembelajaran Mesin, pokok ini bertumpu pada pakem Adam dan SGD adalah pengoptimal pelatihan jaringan dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>B. Penerapan forward/backward pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan forward/backward secara tepat dalam rangkaian keterkaitan forward/backward dengan bahasan lain di buku ini. Pada akhir subbab, pembaca sanggup membedakan forward/backward dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam keterkaitan forward/backward dengan bahasan lain di buku ini.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan forward/backward pada kasus nyata dalam keterkaitan forward/backward dengan bahasan lain di buku ini</li>
    <li>Kerangka: aturan rantai menggerakkan backpropagation; kerangka kerja terkait: LSTM dan GRU menangani data berurutan</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: forward/backward dipahami mengikuti pakem kelompok Deep Learning dan Jaringan Saraf — bobot bersama CNN memangkas jumlah parameter. Istilah penyusunnya — forward/backward — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam keterkaitan forward/backward dengan bahasan lain di buku ini. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada forward/backward bertumpu pada pakem kelompok ini: dropout dan normalisasi batch menahan overfitting. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal forward/backward dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi keterkaitan forward/backward dengan bahasan lain di buku ini diambil kasus yang memuat forward/backward, lalu forward/backward dikerjakan mengikuti pakem Adam dan SGD adalah pengoptimal pelatihan jaringan sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data forward/backward dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga forward/backward harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam keterkaitan forward/backward dengan bahasan lain di buku ini. Ruang subbab sebelumnya ("Pengertian forward/backward dan kedudukannya dalam bab ini") dan subbab berikutnya ("Batas keabsahan dan kegagalan model forward/backward") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian forward/backward dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, forward/backward kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model forward/backward", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kecerdasan Artifisial dan Pembelajaran Mesin, subbab ini menempati simpul yang menghubungkan keterkaitan forward/backward dengan bahasan lain di buku ini dengan pakem fitur dipelajari hierarkis dari garis sampai objek; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada forward/backward, kekeliruan khas pembaca adalah tertukar antara forward/backward dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>C. Batas keabsahan dan kegagalan model forward/backward</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan forward/backward secara tepat dalam rangkaian keterkaitan forward/backward dengan bahasan lain di buku ini. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil forward/backward dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam keterkaitan forward/backward dengan bahasan lain di buku ini</li>
    <li>Pokok kegagalan model forward/backward pada subbab ini</li>
    <li>Kerangka: LSTM dan GRU menangani data berurutan; kerangka kerja terkait: aturan rantai menggerakkan backpropagation</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: forward/backward dipahami mengikuti pakem kelompok Deep Learning dan Jaringan Saraf — LSTM dan GRU menangani data berurutan. Istilah penyusunnya — forward/backward — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam keterkaitan forward/backward dengan bahasan lain di buku ini. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada forward/backward bertumpu pada pakem kelompok ini: dropout dan normalisasi batch menahan overfitting. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal forward/backward dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi keterkaitan forward/backward dengan bahasan lain di buku ini diambil kasus yang memuat forward/backward, lalu forward/backward dikerjakan mengikuti pakem aturan rantai menggerakkan backpropagation sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data forward/backward dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga forward/backward harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam keterkaitan forward/backward dengan bahasan lain di buku ini. Ruang subbab sebelumnya ("Penerapan forward/backward pada kasus nyata") dan subbab berikutnya ("Salah tafsir yang lazim mengenai forward/backward") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan forward/backward pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, forward/backward kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai forward/backward", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kecerdasan Artifisial dan Pembelajaran Mesin, subbab ini menempati simpul yang menghubungkan keterkaitan forward/backward dengan bahasan lain di buku ini dengan pakem Adam dan SGD adalah pengoptimal pelatihan jaringan; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>D. Salah tafsir yang lazim mengenai forward/backward</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan forward/backward secara tepat dalam rangkaian keterkaitan forward/backward dengan bahasan lain di buku ini. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil forward/backward dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai forward/backward dalam keterkaitan forward/backward dengan bahasan lain di buku ini</li>
    <li>Kerangka: aturan rantai menggerakkan backpropagation; kerangka kerja terkait: Adam dan SGD adalah pengoptimal pelatihan jaringan</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti forward/backward sebagaimana dirumuskan pakem kelompok Deep Learning dan Jaringan Saraf: fitur dipelajari hierarkis dari garis sampai objek. Istilah penyusunnya — forward/backward — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam keterkaitan forward/backward dengan bahasan lain di buku ini. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur forward/backward diringkas oleh pakem kelompok berikut: dropout dan normalisasi batch menahan overfitting. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi forward/backward pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus forward/backward dari awal sampai akhir: rumusan soal, penerapan pakem aturan rantai menggerakkan backpropagation pada forward/backward, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data forward/backward yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang forward/backward dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini keterkaitan forward/backward dengan bahasan lain di buku ini dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model forward/backward") dan subbab berikutnya ("Sejarah singkat pemahaman tentang forward/backward") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model forward/backward" sebagai bekal masuk; tanpa bekal itu, forward/backward kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang forward/backward", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kecerdasan Artifisial dan Pembelajaran Mesin ditopang oleh pakem Adam dan SGD adalah pengoptimal pelatihan jaringan; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil forward/backward sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada forward/backward rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam keterkaitan forward/backward dengan bahasan lain di buku ini. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem dropout dan normalisasi batch menahan overfitting, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>E. Sejarah singkat pemahaman tentang forward/backward</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan forward/backward secara tepat dalam rangkaian keterkaitan forward/backward dengan bahasan lain di buku ini. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil forward/backward dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang forward/backward dalam keterkaitan forward/backward dengan bahasan lain di buku ini</li>
    <li>Kerangka: LSTM dan GRU menangani data berurutan; kerangka kerja terkait: bobot bersama CNN memangkas jumlah parameter</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: forward/backward dipahami mengikuti pakem kelompok Deep Learning dan Jaringan Saraf — bobot bersama CNN memangkas jumlah parameter. Unsur istilah yang menyusunnya (forward/backward) diurai lebih dulu, sebab kekeliruan pada keterkaitan forward/backward dengan bahasan lain di buku ini umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada forward/backward bertumpu pada pakem kelompok ini: LSTM dan GRU menangani data berurutan. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal forward/backward dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi keterkaitan forward/backward dengan bahasan lain di buku ini diambil kasus yang memuat forward/backward, lalu forward/backward dikerjakan mengikuti pakem dropout dan normalisasi batch menahan overfitting sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data forward/backward dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga forward/backward harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam keterkaitan forward/backward dengan bahasan lain di buku ini. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai forward/backward") dan subbab berikutnya ("Sintesis sementara mengenai forward/backward") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai forward/backward" sebagai bekal masuk; tanpa bekal itu, forward/backward kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai forward/backward", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kecerdasan Artifisial dan Pembelajaran Mesin, subbab ini menempati simpul yang menghubungkan keterkaitan forward/backward dengan bahasan lain di buku ini dengan pakem aturan rantai menggerakkan backpropagation; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>F. Sintesis sementara mengenai forward/backward</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan forward/backward secara tepat dalam rangkaian keterkaitan forward/backward dengan bahasan lain di buku ini. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok forward/backward tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai forward/backward dalam keterkaitan forward/backward dengan bahasan lain di buku ini</li>
    <li>Kerangka: fitur dipelajari hierarkis dari garis sampai objek; dimensi hitung terkait: aturan rantai menggerakkan backpropagation</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti forward/backward sebagaimana dirumuskan pakem kelompok Deep Learning dan Jaringan Saraf: dropout dan normalisasi batch menahan overfitting. Istilah penyusunnya — forward/backward — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam keterkaitan forward/backward dengan bahasan lain di buku ini. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur forward/backward diringkas oleh pakem kelompok berikut: aturan rantai menggerakkan backpropagation. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi forward/backward pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus forward/backward dari awal sampai akhir: rumusan soal, penerapan pakem fitur dipelajari hierarkis dari garis sampai objek pada forward/backward, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data forward/backward yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang forward/backward dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini keterkaitan forward/backward dengan bahasan lain di buku ini dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang forward/backward") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang forward/backward" sebagai bekal masuk; tanpa bekal itu, forward/backward kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal keterkaitan forward/backward dengan bahasan lain di buku ini untuk dipakai pada bab berikutnya, "Teknik analisis terkait backpropagation". Kedudukan subbab ini pada cabang Kecerdasan Artifisial dan Pembelajaran Mesin ditopang oleh pakem bobot bersama CNN memangkas jumlah parameter; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil forward/backward sebagai bahan mentahnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 11: Teknik analisis terkait backpropagation</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Jaringan Saraf: Perceptron hingga Backpropagation" (Bidang Ilmu Komputer, cabang Kecerdasan Artifisial dan Pembelajaran Mesin, kelompok Deep Learning dan Jaringan Saraf). Isi bab bergerak melalui pengertian backpropagation dan kedudukannya dalam bab ini; Penerapan backpropagation pada kasus nyata; Batas keabsahan dan kegagalan model backpropagation; Salah tafsir yang lazim mengenai backpropagation. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan teknik analisis terkait backpropagation sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian backpropagation dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan backpropagation secara tepat dalam rangkaian teknik analisis terkait backpropagation. Pada akhir subbab, pembaca sanggup membedakan backpropagation dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam teknik analisis terkait backpropagation.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian backpropagation dalam teknik analisis terkait backpropagation</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: bobot bersama CNN memangkas jumlah parameter; dimensi hitung terkait: Adam dan SGD adalah pengoptimal pelatihan jaringan</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah backpropagation, dibaca persis dalam pakem kelompok Deep Learning dan Jaringan Saraf: aturan rantai menggerakkan backpropagation. Unsur istilah yang menyusunnya (backpropagation) diurai lebih dulu, sebab kekeliruan pada teknik analisis terkait backpropagation umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: bobot bersama CNN memangkas jumlah parameter. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks backpropagation.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada backpropagation, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang teknik analisis terkait backpropagation yang memuat backpropagation: diketahui dan ditanyakan ditulis lebih dulu, pakem Adam dan SGD adalah pengoptimal pelatihan jaringan diterapkan pada backpropagation baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada backpropagation diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada backpropagation, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam teknik analisis terkait backpropagation. Ruang subbab berikutnya ("Penerapan backpropagation pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, backpropagation meletakkan bekal bagi seluruh rangkaian teknik analisis terkait backpropagation. Ke depan, hasilnya diteruskan ke "Penerapan backpropagation pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kecerdasan Artifisial dan Pembelajaran Mesin, pokok ini bertumpu pada pakem fitur dipelajari hierarkis dari garis sampai objek dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>B. Penerapan backpropagation pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan backpropagation secara tepat dalam rangkaian teknik analisis terkait backpropagation. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil backpropagation dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan backpropagation pada kasus nyata dalam teknik analisis terkait backpropagation</li>
    <li>Kerangka: Adam dan SGD adalah pengoptimal pelatihan jaringan; kerangka kerja terkait: bobot bersama CNN memangkas jumlah parameter</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti backpropagation sebagaimana dirumuskan pakem kelompok Deep Learning dan Jaringan Saraf: aturan rantai menggerakkan backpropagation. Istilah penyusunnya — backpropagation — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam teknik analisis terkait backpropagation. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur backpropagation diringkas oleh pakem kelompok berikut: fitur dipelajari hierarkis dari garis sampai objek. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi backpropagation pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus backpropagation dari awal sampai akhir: rumusan soal, penerapan pakem dropout dan normalisasi batch menahan overfitting pada backpropagation, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data backpropagation yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang backpropagation dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam teknik analisis terkait backpropagation. Ruang subbab sebelumnya ("Pengertian backpropagation dan kedudukannya dalam bab ini") dan subbab berikutnya ("Batas keabsahan dan kegagalan model backpropagation") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian backpropagation dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, backpropagation kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model backpropagation", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kecerdasan Artifisial dan Pembelajaran Mesin ditopang oleh pakem bobot bersama CNN memangkas jumlah parameter; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil backpropagation sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada backpropagation rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam teknik analisis terkait backpropagation. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem fitur dipelajari hierarkis dari garis sampai objek, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>C. Batas keabsahan dan kegagalan model backpropagation</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan backpropagation secara tepat dalam rangkaian teknik analisis terkait backpropagation. Pada akhir subbab, pembaca sanggup membedakan backpropagation dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam teknik analisis terkait backpropagation.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam teknik analisis terkait backpropagation</li>
    <li>Pokok kegagalan model backpropagation pada subbab ini</li>
    <li>Kerangka: Adam dan SGD adalah pengoptimal pelatihan jaringan; dimensi hitung terkait: aturan rantai menggerakkan backpropagation</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: backpropagation dipahami mengikuti pakem kelompok Deep Learning dan Jaringan Saraf — aturan rantai menggerakkan backpropagation. Istilah penyusunnya — backpropagation — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam teknik analisis terkait backpropagation. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada backpropagation bertumpu pada pakem kelompok ini: LSTM dan GRU menangani data berurutan. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal backpropagation dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi teknik analisis terkait backpropagation diambil kasus yang memuat backpropagation, lalu backpropagation dikerjakan mengikuti pakem dropout dan normalisasi batch menahan overfitting sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data backpropagation dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga backpropagation harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam teknik analisis terkait backpropagation. Ruang subbab sebelumnya ("Penerapan backpropagation pada kasus nyata") dan subbab berikutnya ("Salah tafsir yang lazim mengenai backpropagation") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan backpropagation pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, backpropagation kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai backpropagation", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kecerdasan Artifisial dan Pembelajaran Mesin, subbab ini menempati simpul yang menghubungkan teknik analisis terkait backpropagation dengan pakem fitur dipelajari hierarkis dari garis sampai objek; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>D. Salah tafsir yang lazim mengenai backpropagation</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan backpropagation secara tepat dalam rangkaian teknik analisis terkait backpropagation. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok backpropagation tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai backpropagation dalam teknik analisis terkait backpropagation</li>
    <li>Kerangka: aturan rantai menggerakkan backpropagation; kerangka kerja terkait: Adam dan SGD adalah pengoptimal pelatihan jaringan</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti backpropagation sebagaimana dirumuskan pakem kelompok Deep Learning dan Jaringan Saraf: aturan rantai menggerakkan backpropagation. Unsur istilah yang menyusunnya (backpropagation) diurai lebih dulu, sebab kekeliruan pada teknik analisis terkait backpropagation umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur backpropagation diringkas oleh pakem kelompok berikut: bobot bersama CNN memangkas jumlah parameter. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi backpropagation pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus backpropagation dari awal sampai akhir: rumusan soal, penerapan pakem LSTM dan GRU menangani data berurutan pada backpropagation, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data backpropagation yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang backpropagation dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam teknik analisis terkait backpropagation. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model backpropagation") dan subbab berikutnya ("Sejarah singkat pemahaman tentang backpropagation") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model backpropagation" sebagai bekal masuk; tanpa bekal itu, backpropagation kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang backpropagation", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kecerdasan Artifisial dan Pembelajaran Mesin ditopang oleh pakem Adam dan SGD adalah pengoptimal pelatihan jaringan; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil backpropagation sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada backpropagation rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam teknik analisis terkait backpropagation. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem bobot bersama CNN memangkas jumlah parameter, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>E. Sejarah singkat pemahaman tentang backpropagation</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan backpropagation secara tepat dalam rangkaian teknik analisis terkait backpropagation. Pada akhir subbab, pembaca sanggup membedakan backpropagation dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam teknik analisis terkait backpropagation.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang backpropagation dalam teknik analisis terkait backpropagation</li>
    <li>Kerangka: fitur dipelajari hierarkis dari garis sampai objek; kerangka kerja terkait: LSTM dan GRU menangani data berurutan</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti backpropagation sebagaimana dirumuskan pakem kelompok Deep Learning dan Jaringan Saraf: aturan rantai menggerakkan backpropagation. Pembaca dikenalkan pada kosakata pokoknya — backpropagation — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di teknik analisis terkait backpropagation, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur backpropagation diringkas oleh pakem kelompok berikut: fitur dipelajari hierarkis dari garis sampai objek. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi backpropagation pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus backpropagation dari awal sampai akhir: rumusan soal, penerapan pakem LSTM dan GRU menangani data berurutan pada backpropagation, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data backpropagation yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang backpropagation dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini teknik analisis terkait backpropagation dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai backpropagation") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan backpropagation") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai backpropagation" sebagai bekal masuk; tanpa bekal itu, backpropagation kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan backpropagation", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kecerdasan Artifisial dan Pembelajaran Mesin ditopang oleh pakem Adam dan SGD adalah pengoptimal pelatihan jaringan; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil backpropagation sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>F. Teknik pengukuran yang terkait dengan backpropagation</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan backpropagation secara tepat dalam rangkaian teknik analisis terkait backpropagation. Pada akhir subbab, pembaca sanggup membedakan backpropagation dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam teknik analisis terkait backpropagation.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan backpropagation dalam teknik analisis terkait backpropagation</li>
    <li>Kerangka: fitur dipelajari hierarkis dari garis sampai objek; dimensi hitung terkait: dropout dan normalisasi batch menahan overfitting</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah backpropagation, dibaca persis dalam pakem kelompok Deep Learning dan Jaringan Saraf: aturan rantai menggerakkan backpropagation. Istilah penyusunnya — backpropagation — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam teknik analisis terkait backpropagation. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: Adam dan SGD adalah pengoptimal pelatihan jaringan. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks backpropagation.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada backpropagation, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang teknik analisis terkait backpropagation yang memuat backpropagation: diketahui dan ditanyakan ditulis lebih dulu, pakem fitur dipelajari hierarkis dari garis sampai objek diterapkan pada backpropagation baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada backpropagation diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada backpropagation, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam teknik analisis terkait backpropagation. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang backpropagation") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam backpropagation") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang backpropagation" sebagai bekal masuk; tanpa bekal itu, backpropagation kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam backpropagation", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kecerdasan Artifisial dan Pembelajaran Mesin, pokok ini bertumpu pada pakem dropout dan normalisasi batch menahan overfitting dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada backpropagation ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (Adam dan SGD adalah pengoptimal pelatihan jaringan); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>G. Perbandingan dengan pendekatan lain dalam backpropagation</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan backpropagation secara tepat dalam rangkaian teknik analisis terkait backpropagation. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil backpropagation dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam backpropagation dalam teknik analisis terkait backpropagation</li>
    <li>Kerangka: aturan rantai menggerakkan backpropagation; dimensi hitung terkait: LSTM dan GRU menangani data berurutan</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: backpropagation dipahami mengikuti pakem kelompok Deep Learning dan Jaringan Saraf — aturan rantai menggerakkan backpropagation. Istilah penyusunnya — backpropagation — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam teknik analisis terkait backpropagation. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada backpropagation bertumpu pada pakem kelompok ini: LSTM dan GRU menangani data berurutan. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal backpropagation dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi teknik analisis terkait backpropagation diambil kasus yang memuat backpropagation, lalu backpropagation dikerjakan mengikuti pakem Adam dan SGD adalah pengoptimal pelatihan jaringan sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data backpropagation dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga backpropagation harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam teknik analisis terkait backpropagation. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan backpropagation") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan backpropagation" sebagai bekal masuk; tanpa bekal itu, backpropagation kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal teknik analisis terkait backpropagation untuk dipakai pada bab berikutnya, "Salah tafsir yang lazim tentang overfitting, dropout)". Dalam susunan cabang Kecerdasan Artifisial dan Pembelajaran Mesin, subbab ini menempati simpul yang menghubungkan teknik analisis terkait backpropagation dengan pakem bobot bersama CNN memangkas jumlah parameter; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 12: Salah tafsir yang lazim tentang overfitting, dropout)</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Jaringan Saraf: Perceptron hingga Backpropagation" (Bidang Ilmu Komputer, cabang Kecerdasan Artifisial dan Pembelajaran Mesin, kelompok Deep Learning dan Jaringan Saraf). Isi bab bergerak melalui pengertian overfitting, dropout) dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar overfitting, dropout); Mekanisme overfitting, dropout) langkah demi langkah; Sejarah singkat pemahaman tentang overfitting, dropout). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan salah tafsir yang lazim tentang overfitting, dropout) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian overfitting, dropout) dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan overfitting, dropout) secara tepat dalam rangkaian salah tafsir yang lazim tentang overfitting, dropout). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai overfitting — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian overfitting dalam salah tafsir yang lazim tentang overfitting, dropout)</li>
    <li>Pokok dropout) pada subbab ini</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: LSTM dan GRU menangani data berurutan; kerangka kerja terkait: fitur dipelajari hierarkis dari garis sampai objek</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: overfitting, dropout) dipahami mengikuti pakem kelompok Deep Learning dan Jaringan Saraf — dropout dan normalisasi batch menahan overfitting. Pembaca dikenalkan pada kosakata pokoknya — overfitting; dropout) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di salah tafsir yang lazim tentang overfitting, dropout), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada overfitting, dropout) bertumpu pada pakem kelompok ini: LSTM dan GRU menangani data berurutan. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal overfitting, dropout) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi salah tafsir yang lazim tentang overfitting, dropout) diambil kasus yang memuat overfitting, lalu overfitting, dropout) dikerjakan mengikuti pakem fitur dipelajari hierarkis dari garis sampai objek sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data overfitting dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga overfitting, dropout) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini salah tafsir yang lazim tentang overfitting, dropout) dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar overfitting, dropout)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, overfitting, dropout) meletakkan bekal bagi seluruh rangkaian salah tafsir yang lazim tentang overfitting, dropout). Ke depan, hasilnya diteruskan ke "Besaran penentu dan hubungan dasar overfitting, dropout)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kecerdasan Artifisial dan Pembelajaran Mesin, subbab ini menempati simpul yang menghubungkan salah tafsir yang lazim tentang overfitting, dropout) dengan pakem aturan rantai menggerakkan backpropagation; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar overfitting, dropout)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan overfitting, dropout) secara tepat dalam rangkaian salah tafsir yang lazim tentang overfitting, dropout). Pada akhir subbab, pembaca sanggup membedakan overfitting dari dropout) dan memilih pendekatan yang tepat untuk masing-masing di dalam salah tafsir yang lazim tentang overfitting, dropout).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam salah tafsir yang lazim tentang overfitting, dropout)</li>
    <li>Pokok hubungan dasar overfitting pada subbab ini</li>
    <li>Pokok dropout) pada subbab ini</li>
    <li>Kerangka: Adam dan SGD adalah pengoptimal pelatihan jaringan; kerangka kerja terkait: aturan rantai menggerakkan backpropagation</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah overfitting, dropout), dibaca persis dalam pakem kelompok Deep Learning dan Jaringan Saraf: dropout dan normalisasi batch menahan overfitting. Istilah penyusunnya — overfitting; dropout) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam salah tafsir yang lazim tentang overfitting, dropout). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: fitur dipelajari hierarkis dari garis sampai objek. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks overfitting, dropout).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada overfitting, dropout), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang salah tafsir yang lazim tentang overfitting, dropout) yang memuat overfitting: diketahui dan ditanyakan ditulis lebih dulu, pakem aturan rantai menggerakkan backpropagation diterapkan pada overfitting, dropout) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada overfitting diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada overfitting, dropout), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam salah tafsir yang lazim tentang overfitting, dropout). Ruang subbab sebelumnya ("Pengertian overfitting, dropout) dan kedudukannya dalam bab ini") dan subbab berikutnya ("Mekanisme overfitting, dropout) langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian overfitting, dropout) dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, overfitting, dropout) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Mekanisme overfitting, dropout) langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kecerdasan Artifisial dan Pembelajaran Mesin, pokok ini bertumpu pada pakem Adam dan SGD adalah pengoptimal pelatihan jaringan dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada overfitting, dropout) ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (fitur dipelajari hierarkis dari garis sampai objek); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>C. Mekanisme overfitting, dropout) langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan overfitting, dropout) secara tepat dalam rangkaian salah tafsir yang lazim tentang overfitting, dropout). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil overfitting dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme overfitting dalam salah tafsir yang lazim tentang overfitting, dropout)</li>
    <li>Pokok dropout) langkah demi langkah pada subbab ini</li>
    <li>Kerangka: dropout dan normalisasi batch menahan overfitting; kerangka kerja terkait: bobot bersama CNN memangkas jumlah parameter</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: overfitting, dropout) dipahami mengikuti pakem kelompok Deep Learning dan Jaringan Saraf — dropout dan normalisasi batch menahan overfitting. Pembaca dikenalkan pada kosakata pokoknya — overfitting; dropout) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di salah tafsir yang lazim tentang overfitting, dropout), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada overfitting, dropout) bertumpu pada pakem kelompok ini: Adam dan SGD adalah pengoptimal pelatihan jaringan. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal overfitting, dropout) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi salah tafsir yang lazim tentang overfitting, dropout) diambil kasus yang memuat overfitting, lalu overfitting, dropout) dikerjakan mengikuti pakem bobot bersama CNN memangkas jumlah parameter sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data overfitting dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga overfitting, dropout) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam salah tafsir yang lazim tentang overfitting, dropout). Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar overfitting, dropout)") dan subbab berikutnya ("Sejarah singkat pemahaman tentang overfitting, dropout)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar overfitting, dropout)" sebagai bekal masuk; tanpa bekal itu, overfitting, dropout) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang overfitting, dropout)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kecerdasan Artifisial dan Pembelajaran Mesin, subbab ini menempati simpul yang menghubungkan salah tafsir yang lazim tentang overfitting, dropout) dengan pakem LSTM dan GRU menangani data berurutan; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada overfitting, dropout), kekeliruan khas pembaca adalah tertukar antara overfitting dan dropout), serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>D. Sejarah singkat pemahaman tentang overfitting, dropout)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan overfitting, dropout) secara tepat dalam rangkaian salah tafsir yang lazim tentang overfitting, dropout). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok overfitting tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang overfitting dalam salah tafsir yang lazim tentang overfitting, dropout)</li>
    <li>Pokok dropout) pada subbab ini</li>
    <li>Kerangka: dropout dan normalisasi batch menahan overfitting; dimensi hitung terkait: bobot bersama CNN memangkas jumlah parameter</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah overfitting, dropout), dibaca persis dalam pakem kelompok Deep Learning dan Jaringan Saraf: dropout dan normalisasi batch menahan overfitting. Pembaca dikenalkan pada kosakata pokoknya — overfitting; dropout) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di salah tafsir yang lazim tentang overfitting, dropout), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: LSTM dan GRU menangani data berurutan. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks overfitting, dropout).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada overfitting, dropout), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang salah tafsir yang lazim tentang overfitting, dropout) yang memuat overfitting: diketahui dan ditanyakan ditulis lebih dulu, pakem aturan rantai menggerakkan backpropagation diterapkan pada overfitting, dropout) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada overfitting diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada overfitting, dropout), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam salah tafsir yang lazim tentang overfitting, dropout). Ruang subbab sebelumnya ("Mekanisme overfitting, dropout) langkah demi langkah") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan overfitting, dropout)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme overfitting, dropout) langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, overfitting, dropout) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan overfitting, dropout)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kecerdasan Artifisial dan Pembelajaran Mesin, pokok ini bertumpu pada pakem bobot bersama CNN memangkas jumlah parameter dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>E. Teknik pengukuran yang terkait dengan overfitting, dropout)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan overfitting, dropout) secara tepat dalam rangkaian salah tafsir yang lazim tentang overfitting, dropout). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok overfitting tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan overfitting dalam salah tafsir yang lazim tentang overfitting, dropout)</li>
    <li>Pokok dropout) pada subbab ini</li>
    <li>Kerangka: bobot bersama CNN memangkas jumlah parameter; dimensi hitung terkait: LSTM dan GRU menangani data berurutan</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti overfitting, dropout) sebagaimana dirumuskan pakem kelompok Deep Learning dan Jaringan Saraf: dropout dan normalisasi batch menahan overfitting. Istilah penyusunnya — overfitting; dropout) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam salah tafsir yang lazim tentang overfitting, dropout). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur overfitting, dropout) diringkas oleh pakem kelompok berikut: aturan rantai menggerakkan backpropagation. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi overfitting, dropout) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus overfitting dari awal sampai akhir: rumusan soal, penerapan pakem LSTM dan GRU menangani data berurutan pada overfitting, dropout), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data overfitting yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang overfitting, dropout) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam salah tafsir yang lazim tentang overfitting, dropout). Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang overfitting, dropout)") dan subbab berikutnya ("Sintesis sementara mengenai overfitting, dropout)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang overfitting, dropout)" sebagai bekal masuk; tanpa bekal itu, overfitting, dropout) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai overfitting, dropout)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kecerdasan Artifisial dan Pembelajaran Mesin ditopang oleh pakem bobot bersama CNN memangkas jumlah parameter; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil overfitting, dropout) sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada overfitting, dropout) rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam salah tafsir yang lazim tentang overfitting, dropout). Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem aturan rantai menggerakkan backpropagation, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>F. Sintesis sementara mengenai overfitting, dropout)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan overfitting, dropout) secara tepat dalam rangkaian salah tafsir yang lazim tentang overfitting, dropout). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil overfitting dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai overfitting dalam salah tafsir yang lazim tentang overfitting, dropout)</li>
    <li>Pokok dropout) pada subbab ini</li>
    <li>Kerangka: aturan rantai menggerakkan backpropagation; kerangka kerja terkait: dropout dan normalisasi batch menahan overfitting</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti overfitting, dropout) sebagaimana dirumuskan pakem kelompok Deep Learning dan Jaringan Saraf: dropout dan normalisasi batch menahan overfitting. Unsur istilah yang menyusunnya (overfitting; dropout)) diurai lebih dulu, sebab kekeliruan pada salah tafsir yang lazim tentang overfitting, dropout) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur overfitting, dropout) diringkas oleh pakem kelompok berikut: aturan rantai menggerakkan backpropagation. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi overfitting, dropout) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus overfitting dari awal sampai akhir: rumusan soal, penerapan pakem bobot bersama CNN memangkas jumlah parameter pada overfitting, dropout), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data overfitting yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang overfitting, dropout) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam salah tafsir yang lazim tentang overfitting, dropout). Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan overfitting, dropout)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan overfitting, dropout)" sebagai bekal masuk; tanpa bekal itu, overfitting, dropout) kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal salah tafsir yang lazim tentang overfitting, dropout) untuk dipakai pada bab berikutnya, "Pendalaman: aplikasi (klasifikasi, regresi)". Kedudukan subbab ini pada cabang Kecerdasan Artifisial dan Pembelajaran Mesin ditopang oleh pakem fitur dipelajari hierarkis dari garis sampai objek; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil overfitting, dropout) sebagai bahan mentahnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 13: Pendalaman: aplikasi (klasifikasi, regresi)</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Jaringan Saraf: Perceptron hingga Backpropagation" (Bidang Ilmu Komputer, cabang Kecerdasan Artifisial dan Pembelajaran Mesin, kelompok Deep Learning dan Jaringan Saraf). Isi bab bergerak melalui pengertian aplikasi (klasifikasi, regresi) dan kedudukannya dalam bab ini; Bukti, data, dan contoh pendukung aplikasi (klasifikasi, regresi); Penerapan aplikasi (klasifikasi, regresi) pada kasus nyata; Salah tafsir yang lazim mengenai aplikasi (klasifikasi, regresi). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan pendalaman: aplikasi (klasifikasi, regresi) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian aplikasi (klasifikasi, regresi) dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (klasifikasi, regresi) secara tepat dalam rangkaian pendalaman: aplikasi (klasifikasi, regresi). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai aplikasi (klasifikasi — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian aplikasi (klasifikasi dalam pendalaman: aplikasi (klasifikasi, regresi)</li>
    <li>Pokok regresi) pada subbab ini</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: LSTM dan GRU menangani data berurutan; kerangka kerja terkait: Adam dan SGD adalah pengoptimal pelatihan jaringan</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi (klasifikasi, regresi), dibaca persis dalam pakem kelompok Deep Learning dan Jaringan Saraf: fitur dipelajari hierarkis dari garis sampai objek. Pembaca dikenalkan pada kosakata pokoknya — aplikasi (klasifikasi; regresi) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di pendalaman: aplikasi (klasifikasi, regresi), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: LSTM dan GRU menangani data berurutan. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi (klasifikasi, regresi).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi (klasifikasi, regresi), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang pendalaman: aplikasi (klasifikasi, regresi) yang memuat aplikasi (klasifikasi: diketahui dan ditanyakan ditulis lebih dulu, pakem Adam dan SGD adalah pengoptimal pelatihan jaringan diterapkan pada aplikasi (klasifikasi, regresi) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi (klasifikasi diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi (klasifikasi, regresi), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini pendalaman: aplikasi (klasifikasi, regresi) dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung aplikasi (klasifikasi, regresi)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, aplikasi (klasifikasi, regresi) meletakkan bekal bagi seluruh rangkaian pendalaman: aplikasi (klasifikasi, regresi). Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung aplikasi (klasifikasi, regresi)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kecerdasan Artifisial dan Pembelajaran Mesin, pokok ini bertumpu pada pakem dropout dan normalisasi batch menahan overfitting dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung aplikasi (klasifikasi, regresi)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (klasifikasi, regresi) secara tepat dalam rangkaian pendalaman: aplikasi (klasifikasi, regresi). Pada akhir subbab, pembaca sanggup membedakan aplikasi (klasifikasi dari regresi) dan memilih pendekatan yang tepat untuk masing-masing di dalam pendalaman: aplikasi (klasifikasi, regresi).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam pendalaman: aplikasi (klasifikasi, regresi)</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung aplikasi (klasifikasi pada subbab ini</li>
    <li>Kerangka: aturan rantai menggerakkan backpropagation; kerangka kerja terkait: fitur dipelajari hierarkis dari garis sampai objek</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi (klasifikasi, regresi) dipahami mengikuti pakem kelompok Deep Learning dan Jaringan Saraf — fitur dipelajari hierarkis dari garis sampai objek. Istilah penyusunnya — aplikasi (klasifikasi; regresi) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam pendalaman: aplikasi (klasifikasi, regresi). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi (klasifikasi, regresi) bertumpu pada pakem kelompok ini: bobot bersama CNN memangkas jumlah parameter. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi (klasifikasi, regresi) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi pendalaman: aplikasi (klasifikasi, regresi) diambil kasus yang memuat aplikasi (klasifikasi, lalu aplikasi (klasifikasi, regresi) dikerjakan mengikuti pakem Adam dan SGD adalah pengoptimal pelatihan jaringan sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi (klasifikasi dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi (klasifikasi, regresi) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini pendalaman: aplikasi (klasifikasi, regresi) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pengertian aplikasi (klasifikasi, regresi) dan kedudukannya dalam bab ini") dan subbab berikutnya ("Penerapan aplikasi (klasifikasi, regresi) pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian aplikasi (klasifikasi, regresi) dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, aplikasi (klasifikasi, regresi) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan aplikasi (klasifikasi, regresi) pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kecerdasan Artifisial dan Pembelajaran Mesin, subbab ini menempati simpul yang menghubungkan pendalaman: aplikasi (klasifikasi, regresi) dengan pakem LSTM dan GRU menangani data berurutan; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>C. Penerapan aplikasi (klasifikasi, regresi) pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (klasifikasi, regresi) secara tepat dalam rangkaian pendalaman: aplikasi (klasifikasi, regresi). Pada akhir subbab, pembaca sanggup membedakan aplikasi (klasifikasi dari regresi) dan memilih pendekatan yang tepat untuk masing-masing di dalam pendalaman: aplikasi (klasifikasi, regresi).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan aplikasi (klasifikasi dalam pendalaman: aplikasi (klasifikasi, regresi)</li>
    <li>Pokok regresi) pada kasus nyata pada subbab ini</li>
    <li>Kerangka: aturan rantai menggerakkan backpropagation; dimensi hitung terkait: LSTM dan GRU menangani data berurutan</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi (klasifikasi, regresi) dipahami mengikuti pakem kelompok Deep Learning dan Jaringan Saraf — Adam dan SGD adalah pengoptimal pelatihan jaringan. Istilah penyusunnya — aplikasi (klasifikasi; regresi) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam pendalaman: aplikasi (klasifikasi, regresi). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi (klasifikasi, regresi) bertumpu pada pakem kelompok ini: LSTM dan GRU menangani data berurutan. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi (klasifikasi, regresi) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi pendalaman: aplikasi (klasifikasi, regresi) diambil kasus yang memuat aplikasi (klasifikasi, lalu aplikasi (klasifikasi, regresi) dikerjakan mengikuti pakem fitur dipelajari hierarkis dari garis sampai objek sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi (klasifikasi dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi (klasifikasi, regresi) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini pendalaman: aplikasi (klasifikasi, regresi) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung aplikasi (klasifikasi, regresi)") dan subbab berikutnya ("Salah tafsir yang lazim mengenai aplikasi (klasifikasi, regresi)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung aplikasi (klasifikasi, regresi)" sebagai bekal masuk; tanpa bekal itu, aplikasi (klasifikasi, regresi) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai aplikasi (klasifikasi, regresi)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kecerdasan Artifisial dan Pembelajaran Mesin, subbab ini menempati simpul yang menghubungkan pendalaman: aplikasi (klasifikasi, regresi) dengan pakem aturan rantai menggerakkan backpropagation; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada aplikasi (klasifikasi, regresi), kekeliruan khas pembaca adalah tertukar antara aplikasi (klasifikasi dan regresi), serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>D. Salah tafsir yang lazim mengenai aplikasi (klasifikasi, regresi)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (klasifikasi, regresi) secara tepat dalam rangkaian pendalaman: aplikasi (klasifikasi, regresi). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil aplikasi (klasifikasi dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai aplikasi (klasifikasi dalam pendalaman: aplikasi (klasifikasi, regresi)</li>
    <li>Pokok regresi) pada subbab ini</li>
    <li>Kerangka: Adam dan SGD adalah pengoptimal pelatihan jaringan; kerangka kerja terkait: aturan rantai menggerakkan backpropagation</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi (klasifikasi, regresi) dipahami mengikuti pakem kelompok Deep Learning dan Jaringan Saraf — aturan rantai menggerakkan backpropagation. Istilah penyusunnya — aplikasi (klasifikasi; regresi) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam pendalaman: aplikasi (klasifikasi, regresi). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi (klasifikasi, regresi) bertumpu pada pakem kelompok ini: LSTM dan GRU menangani data berurutan. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi (klasifikasi, regresi) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi pendalaman: aplikasi (klasifikasi, regresi) diambil kasus yang memuat aplikasi (klasifikasi, lalu aplikasi (klasifikasi, regresi) dikerjakan mengikuti pakem bobot bersama CNN memangkas jumlah parameter sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi (klasifikasi dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi (klasifikasi, regresi) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pendalaman: aplikasi (klasifikasi, regresi). Ruang subbab sebelumnya ("Penerapan aplikasi (klasifikasi, regresi) pada kasus nyata") dan subbab berikutnya ("Pertanyaan terbuka terkait aplikasi (klasifikasi, regresi)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan aplikasi (klasifikasi, regresi) pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, aplikasi (klasifikasi, regresi) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait aplikasi (klasifikasi, regresi)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kecerdasan Artifisial dan Pembelajaran Mesin, subbab ini menempati simpul yang menghubungkan pendalaman: aplikasi (klasifikasi, regresi) dengan pakem fitur dipelajari hierarkis dari garis sampai objek; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada aplikasi (klasifikasi, regresi), kekeliruan khas pembaca adalah tertukar antara aplikasi (klasifikasi dan regresi), serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>E. Pertanyaan terbuka terkait aplikasi (klasifikasi, regresi)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (klasifikasi, regresi) secara tepat dalam rangkaian pendalaman: aplikasi (klasifikasi, regresi). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai aplikasi (klasifikasi — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait aplikasi (klasifikasi dalam pendalaman: aplikasi (klasifikasi, regresi)</li>
    <li>Pokok regresi) pada subbab ini</li>
    <li>Kerangka: dropout dan normalisasi batch menahan overfitting; kerangka kerja terkait: bobot bersama CNN memangkas jumlah parameter</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi (klasifikasi, regresi), dibaca persis dalam pakem kelompok Deep Learning dan Jaringan Saraf: dropout dan normalisasi batch menahan overfitting. Unsur istilah yang menyusunnya (aplikasi (klasifikasi; regresi)) diurai lebih dulu, sebab kekeliruan pada pendalaman: aplikasi (klasifikasi, regresi) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: bobot bersama CNN memangkas jumlah parameter. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi (klasifikasi, regresi).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi (klasifikasi, regresi), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang pendalaman: aplikasi (klasifikasi, regresi) yang memuat aplikasi (klasifikasi: diketahui dan ditanyakan ditulis lebih dulu, pakem LSTM dan GRU menangani data berurutan diterapkan pada aplikasi (klasifikasi, regresi) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi (klasifikasi diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi (klasifikasi, regresi), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pendalaman: aplikasi (klasifikasi, regresi). Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai aplikasi (klasifikasi, regresi)") dan subbab berikutnya ("Sejarah singkat pemahaman tentang aplikasi (klasifikasi, regresi)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai aplikasi (klasifikasi, regresi)" sebagai bekal masuk; tanpa bekal itu, aplikasi (klasifikasi, regresi) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang aplikasi (klasifikasi, regresi)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kecerdasan Artifisial dan Pembelajaran Mesin, pokok ini bertumpu pada pakem aturan rantai menggerakkan backpropagation dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>F. Sejarah singkat pemahaman tentang aplikasi (klasifikasi, regresi)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (klasifikasi, regresi) secara tepat dalam rangkaian pendalaman: aplikasi (klasifikasi, regresi). Pada akhir subbab, pembaca sanggup membedakan aplikasi (klasifikasi dari regresi) dan memilih pendekatan yang tepat untuk masing-masing di dalam pendalaman: aplikasi (klasifikasi, regresi).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang aplikasi (klasifikasi dalam pendalaman: aplikasi (klasifikasi, regresi)</li>
    <li>Pokok regresi) pada subbab ini</li>
    <li>Kerangka: aturan rantai menggerakkan backpropagation; kerangka kerja terkait: dropout dan normalisasi batch menahan overfitting</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi (klasifikasi, regresi) dipahami mengikuti pakem kelompok Deep Learning dan Jaringan Saraf — LSTM dan GRU menangani data berurutan. Unsur istilah yang menyusunnya (aplikasi (klasifikasi; regresi)) diurai lebih dulu, sebab kekeliruan pada pendalaman: aplikasi (klasifikasi, regresi) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi (klasifikasi, regresi) bertumpu pada pakem kelompok ini: dropout dan normalisasi batch menahan overfitting. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi (klasifikasi, regresi) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi pendalaman: aplikasi (klasifikasi, regresi) diambil kasus yang memuat aplikasi (klasifikasi, lalu aplikasi (klasifikasi, regresi) dikerjakan mengikuti pakem Adam dan SGD adalah pengoptimal pelatihan jaringan sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi (klasifikasi dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi (klasifikasi, regresi) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini pendalaman: aplikasi (klasifikasi, regresi) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait aplikasi (klasifikasi, regresi)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait aplikasi (klasifikasi, regresi)" sebagai bekal masuk; tanpa bekal itu, aplikasi (klasifikasi, regresi) kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal pendalaman: aplikasi (klasifikasi, regresi) untuk dipakai pada bab berikutnya, "Model teoretis untuk gradient descent". Dalam susunan cabang Kecerdasan Artifisial dan Pembelajaran Mesin, subbab ini menempati simpul yang menghubungkan pendalaman: aplikasi (klasifikasi, regresi) dengan pakem aturan rantai menggerakkan backpropagation; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 14: Model teoretis untuk gradient descent</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Jaringan Saraf: Perceptron hingga Backpropagation" (Bidang Ilmu Komputer, cabang Kecerdasan Artifisial dan Pembelajaran Mesin, kelompok Deep Learning dan Jaringan Saraf). Isi bab bergerak melalui besaran penentu dan hubungan dasar gradient descent; Penerapan gradient descent pada kasus nyata; Salah tafsir yang lazim mengenai gradient descent; Sejarah singkat pemahaman tentang gradient descent. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan model teoretis untuk gradient descent sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar gradient descent</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan gradient descent secara tepat dalam rangkaian model teoretis untuk gradient descent. Pada akhir subbab, pembaca sanggup membedakan gradient descent dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam model teoretis untuk gradient descent.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam model teoretis untuk gradient descent</li>
    <li>Pokok hubungan dasar gradient descent pada subbab ini</li>
    <li>Kerangka: LSTM dan GRU menangani data berurutan; kerangka kerja terkait: bobot bersama CNN memangkas jumlah parameter</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: gradient descent dipahami mengikuti pakem kelompok Deep Learning dan Jaringan Saraf — aturan rantai menggerakkan backpropagation. Pembaca dikenalkan pada kosakata pokoknya — gradient descent — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di model teoretis untuk gradient descent, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada gradient descent bertumpu pada pakem kelompok ini: LSTM dan GRU menangani data berurutan. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal gradient descent dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi model teoretis untuk gradient descent diambil kasus yang memuat gradient descent, lalu gradient descent dikerjakan mengikuti pakem bobot bersama CNN memangkas jumlah parameter sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data gradient descent dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga gradient descent harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam model teoretis untuk gradient descent. Ruang subbab berikutnya ("Penerapan gradient descent pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, gradient descent meletakkan bekal bagi seluruh rangkaian model teoretis untuk gradient descent. Ke depan, hasilnya diteruskan ke "Penerapan gradient descent pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kecerdasan Artifisial dan Pembelajaran Mesin, subbab ini menempati simpul yang menghubungkan model teoretis untuk gradient descent dengan pakem Adam dan SGD adalah pengoptimal pelatihan jaringan; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada gradient descent, kekeliruan khas pembaca adalah tertukar antara gradient descent dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>B. Penerapan gradient descent pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan gradient descent secara tepat dalam rangkaian model teoretis untuk gradient descent. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai gradient descent — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan gradient descent pada kasus nyata dalam model teoretis untuk gradient descent</li>
    <li>Kerangka: aturan rantai menggerakkan backpropagation; kerangka kerja terkait: Adam dan SGD adalah pengoptimal pelatihan jaringan</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti gradient descent sebagaimana dirumuskan pakem kelompok Deep Learning dan Jaringan Saraf: Adam dan SGD adalah pengoptimal pelatihan jaringan. Istilah penyusunnya — gradient descent — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam model teoretis untuk gradient descent. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur gradient descent diringkas oleh pakem kelompok berikut: aturan rantai menggerakkan backpropagation. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi gradient descent pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus gradient descent dari awal sampai akhir: rumusan soal, penerapan pakem LSTM dan GRU menangani data berurutan pada gradient descent, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data gradient descent yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang gradient descent dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini model teoretis untuk gradient descent dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar gradient descent") dan subbab berikutnya ("Salah tafsir yang lazim mengenai gradient descent") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar gradient descent" sebagai bekal masuk; tanpa bekal itu, gradient descent kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai gradient descent", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kecerdasan Artifisial dan Pembelajaran Mesin ditopang oleh pakem bobot bersama CNN memangkas jumlah parameter; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil gradient descent sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada gradient descent rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam model teoretis untuk gradient descent. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem aturan rantai menggerakkan backpropagation, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>C. Salah tafsir yang lazim mengenai gradient descent</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan gradient descent secara tepat dalam rangkaian model teoretis untuk gradient descent. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil gradient descent dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai gradient descent dalam model teoretis untuk gradient descent</li>
    <li>Kerangka: Adam dan SGD adalah pengoptimal pelatihan jaringan; dimensi hitung terkait: fitur dipelajari hierarkis dari garis sampai objek</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah gradient descent, dibaca persis dalam pakem kelompok Deep Learning dan Jaringan Saraf: LSTM dan GRU menangani data berurutan. Pembaca dikenalkan pada kosakata pokoknya — gradient descent — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di model teoretis untuk gradient descent, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: aturan rantai menggerakkan backpropagation. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks gradient descent.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada gradient descent, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang model teoretis untuk gradient descent yang memuat gradient descent: diketahui dan ditanyakan ditulis lebih dulu, pakem dropout dan normalisasi batch menahan overfitting diterapkan pada gradient descent baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada gradient descent diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada gradient descent, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam model teoretis untuk gradient descent. Ruang subbab sebelumnya ("Penerapan gradient descent pada kasus nyata") dan subbab berikutnya ("Sejarah singkat pemahaman tentang gradient descent") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan gradient descent pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, gradient descent kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang gradient descent", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kecerdasan Artifisial dan Pembelajaran Mesin, pokok ini bertumpu pada pakem Adam dan SGD adalah pengoptimal pelatihan jaringan dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada gradient descent ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (aturan rantai menggerakkan backpropagation); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>D. Sejarah singkat pemahaman tentang gradient descent</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan gradient descent secara tepat dalam rangkaian model teoretis untuk gradient descent. Pada akhir subbab, pembaca sanggup membedakan gradient descent dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam model teoretis untuk gradient descent.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang gradient descent dalam model teoretis untuk gradient descent</li>
    <li>Kerangka: aturan rantai menggerakkan backpropagation; kerangka kerja terkait: Adam dan SGD adalah pengoptimal pelatihan jaringan</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah gradient descent, dibaca persis dalam pakem kelompok Deep Learning dan Jaringan Saraf: dropout dan normalisasi batch menahan overfitting. Pembaca dikenalkan pada kosakata pokoknya — gradient descent — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di model teoretis untuk gradient descent, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: aturan rantai menggerakkan backpropagation. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks gradient descent.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada gradient descent, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang model teoretis untuk gradient descent yang memuat gradient descent: diketahui dan ditanyakan ditulis lebih dulu, pakem bobot bersama CNN memangkas jumlah parameter diterapkan pada gradient descent baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada gradient descent diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada gradient descent, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam model teoretis untuk gradient descent. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai gradient descent") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam gradient descent") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai gradient descent" sebagai bekal masuk; tanpa bekal itu, gradient descent kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam gradient descent", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kecerdasan Artifisial dan Pembelajaran Mesin, pokok ini bertumpu pada pakem fitur dipelajari hierarkis dari garis sampai objek dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>E. Perbandingan dengan pendekatan lain dalam gradient descent</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan gradient descent secara tepat dalam rangkaian model teoretis untuk gradient descent. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok gradient descent tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam gradient descent dalam model teoretis untuk gradient descent</li>
    <li>Kerangka: LSTM dan GRU menangani data berurutan; kerangka kerja terkait: aturan rantai menggerakkan backpropagation</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah gradient descent, dibaca persis dalam pakem kelompok Deep Learning dan Jaringan Saraf: dropout dan normalisasi batch menahan overfitting. Pembaca dikenalkan pada kosakata pokoknya — gradient descent — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di model teoretis untuk gradient descent, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: Adam dan SGD adalah pengoptimal pelatihan jaringan. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks gradient descent.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada gradient descent, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang model teoretis untuk gradient descent yang memuat gradient descent: diketahui dan ditanyakan ditulis lebih dulu, pakem fitur dipelajari hierarkis dari garis sampai objek diterapkan pada gradient descent baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada gradient descent diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada gradient descent, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini model teoretis untuk gradient descent dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang gradient descent") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang gradient descent" sebagai bekal masuk; tanpa bekal itu, gradient descent kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal model teoretis untuk gradient descent untuk dipakai pada bab berikutnya, "Sejarah perkembangan pemahaman tentang overfitting, dropout)". Pada peta cabang Kecerdasan Artifisial dan Pembelajaran Mesin, pokok ini bertumpu pada pakem bobot bersama CNN memangkas jumlah parameter dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 15: Sejarah perkembangan pemahaman tentang overfitting, dropout)</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Jaringan Saraf: Perceptron hingga Backpropagation" (Bidang Ilmu Komputer, cabang Kecerdasan Artifisial dan Pembelajaran Mesin, kelompok Deep Learning dan Jaringan Saraf). Isi bab bergerak melalui pengertian overfitting, dropout) dan kedudukannya dalam bab ini; Batas keabsahan dan kegagalan model overfitting, dropout); Salah tafsir yang lazim mengenai overfitting, dropout); Sejarah singkat pemahaman tentang overfitting, dropout). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan sejarah perkembangan pemahaman tentang overfitting, dropout) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian overfitting, dropout) dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan overfitting, dropout) secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang overfitting, dropout). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok overfitting tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian overfitting dalam sejarah perkembangan pemahaman tentang overfitting, dropout)</li>
    <li>Pokok dropout) pada subbab ini</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: dropout dan normalisasi batch menahan overfitting; kerangka kerja terkait: bobot bersama CNN memangkas jumlah parameter</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah overfitting, dropout), dibaca persis dalam pakem kelompok Deep Learning dan Jaringan Saraf: dropout dan normalisasi batch menahan overfitting. Istilah penyusunnya — overfitting; dropout) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam sejarah perkembangan pemahaman tentang overfitting, dropout). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: Adam dan SGD adalah pengoptimal pelatihan jaringan. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks overfitting, dropout).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada overfitting, dropout), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang sejarah perkembangan pemahaman tentang overfitting, dropout) yang memuat overfitting: diketahui dan ditanyakan ditulis lebih dulu, pakem LSTM dan GRU menangani data berurutan diterapkan pada overfitting, dropout) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada overfitting diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada overfitting, dropout), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam sejarah perkembangan pemahaman tentang overfitting, dropout). Ruang subbab berikutnya ("Batas keabsahan dan kegagalan model overfitting, dropout)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, overfitting, dropout) meletakkan bekal bagi seluruh rangkaian sejarah perkembangan pemahaman tentang overfitting, dropout). Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model overfitting, dropout)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kecerdasan Artifisial dan Pembelajaran Mesin, pokok ini bertumpu pada pakem fitur dipelajari hierarkis dari garis sampai objek dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>B. Batas keabsahan dan kegagalan model overfitting, dropout)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan overfitting, dropout) secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang overfitting, dropout). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok overfitting tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam sejarah perkembangan pemahaman tentang overfitting, dropout)</li>
    <li>Pokok kegagalan model overfitting pada subbab ini</li>
    <li>Pokok dropout) pada subbab ini</li>
    <li>Kerangka: dropout dan normalisasi batch menahan overfitting; dimensi hitung terkait: bobot bersama CNN memangkas jumlah parameter</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti overfitting, dropout) sebagaimana dirumuskan pakem kelompok Deep Learning dan Jaringan Saraf: dropout dan normalisasi batch menahan overfitting. Pembaca dikenalkan pada kosakata pokoknya — overfitting; dropout) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di sejarah perkembangan pemahaman tentang overfitting, dropout), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur overfitting, dropout) diringkas oleh pakem kelompok berikut: aturan rantai menggerakkan backpropagation. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi overfitting, dropout) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus overfitting dari awal sampai akhir: rumusan soal, penerapan pakem fitur dipelajari hierarkis dari garis sampai objek pada overfitting, dropout), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data overfitting yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang overfitting, dropout) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam sejarah perkembangan pemahaman tentang overfitting, dropout). Ruang subbab sebelumnya ("Pengertian overfitting, dropout) dan kedudukannya dalam bab ini") dan subbab berikutnya ("Salah tafsir yang lazim mengenai overfitting, dropout)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian overfitting, dropout) dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, overfitting, dropout) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai overfitting, dropout)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kecerdasan Artifisial dan Pembelajaran Mesin ditopang oleh pakem LSTM dan GRU menangani data berurutan; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil overfitting, dropout) sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>C. Salah tafsir yang lazim mengenai overfitting, dropout)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan overfitting, dropout) secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang overfitting, dropout). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok overfitting tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai overfitting dalam sejarah perkembangan pemahaman tentang overfitting, dropout)</li>
    <li>Pokok dropout) pada subbab ini</li>
    <li>Kerangka: aturan rantai menggerakkan backpropagation; dimensi hitung terkait: LSTM dan GRU menangani data berurutan</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: overfitting, dropout) dipahami mengikuti pakem kelompok Deep Learning dan Jaringan Saraf — dropout dan normalisasi batch menahan overfitting. Unsur istilah yang menyusunnya (overfitting; dropout)) diurai lebih dulu, sebab kekeliruan pada sejarah perkembangan pemahaman tentang overfitting, dropout) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada overfitting, dropout) bertumpu pada pakem kelompok ini: Adam dan SGD adalah pengoptimal pelatihan jaringan. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal overfitting, dropout) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi sejarah perkembangan pemahaman tentang overfitting, dropout) diambil kasus yang memuat overfitting, lalu overfitting, dropout) dikerjakan mengikuti pakem fitur dipelajari hierarkis dari garis sampai objek sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data overfitting dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga overfitting, dropout) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam sejarah perkembangan pemahaman tentang overfitting, dropout). Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model overfitting, dropout)") dan subbab berikutnya ("Sejarah singkat pemahaman tentang overfitting, dropout)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model overfitting, dropout)" sebagai bekal masuk; tanpa bekal itu, overfitting, dropout) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang overfitting, dropout)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kecerdasan Artifisial dan Pembelajaran Mesin, subbab ini menempati simpul yang menghubungkan sejarah perkembangan pemahaman tentang overfitting, dropout) dengan pakem LSTM dan GRU menangani data berurutan; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada overfitting, dropout), kekeliruan khas pembaca adalah tertukar antara overfitting dan dropout), serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>D. Sejarah singkat pemahaman tentang overfitting, dropout)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan overfitting, dropout) secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang overfitting, dropout). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil overfitting dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang overfitting dalam sejarah perkembangan pemahaman tentang overfitting, dropout)</li>
    <li>Pokok dropout) pada subbab ini</li>
    <li>Kerangka: LSTM dan GRU menangani data berurutan; dimensi hitung terkait: Adam dan SGD adalah pengoptimal pelatihan jaringan</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti overfitting, dropout) sebagaimana dirumuskan pakem kelompok Deep Learning dan Jaringan Saraf: dropout dan normalisasi batch menahan overfitting. Istilah penyusunnya — overfitting; dropout) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam sejarah perkembangan pemahaman tentang overfitting, dropout). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur overfitting, dropout) diringkas oleh pakem kelompok berikut: Adam dan SGD adalah pengoptimal pelatihan jaringan. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi overfitting, dropout) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus overfitting dari awal sampai akhir: rumusan soal, penerapan pakem LSTM dan GRU menangani data berurutan pada overfitting, dropout), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data overfitting yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang overfitting, dropout) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam sejarah perkembangan pemahaman tentang overfitting, dropout). Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai overfitting, dropout)") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan overfitting, dropout)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai overfitting, dropout)" sebagai bekal masuk; tanpa bekal itu, overfitting, dropout) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan overfitting, dropout)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kecerdasan Artifisial dan Pembelajaran Mesin ditopang oleh pakem bobot bersama CNN memangkas jumlah parameter; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil overfitting, dropout) sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>E. Teknik pengukuran yang terkait dengan overfitting, dropout)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan overfitting, dropout) secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang overfitting, dropout). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok overfitting tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan overfitting dalam sejarah perkembangan pemahaman tentang overfitting, dropout)</li>
    <li>Pokok dropout) pada subbab ini</li>
    <li>Kerangka: Adam dan SGD adalah pengoptimal pelatihan jaringan; dimensi hitung terkait: aturan rantai menggerakkan backpropagation</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: overfitting, dropout) dipahami mengikuti pakem kelompok Deep Learning dan Jaringan Saraf — dropout dan normalisasi batch menahan overfitting. Unsur istilah yang menyusunnya (overfitting; dropout)) diurai lebih dulu, sebab kekeliruan pada sejarah perkembangan pemahaman tentang overfitting, dropout) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada overfitting, dropout) bertumpu pada pakem kelompok ini: bobot bersama CNN memangkas jumlah parameter. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal overfitting, dropout) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi sejarah perkembangan pemahaman tentang overfitting, dropout) diambil kasus yang memuat overfitting, lalu overfitting, dropout) dikerjakan mengikuti pakem fitur dipelajari hierarkis dari garis sampai objek sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data overfitting dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga overfitting, dropout) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam sejarah perkembangan pemahaman tentang overfitting, dropout). Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang overfitting, dropout)") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam overfitting, dropout)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang overfitting, dropout)" sebagai bekal masuk; tanpa bekal itu, overfitting, dropout) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam overfitting, dropout)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kecerdasan Artifisial dan Pembelajaran Mesin, subbab ini menempati simpul yang menghubungkan sejarah perkembangan pemahaman tentang overfitting, dropout) dengan pakem aturan rantai menggerakkan backpropagation; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada overfitting, dropout), kekeliruan khas pembaca adalah tertukar antara overfitting dan dropout), serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>F. Perbandingan dengan pendekatan lain dalam overfitting, dropout)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan overfitting, dropout) secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang overfitting, dropout). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok overfitting tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam overfitting dalam sejarah perkembangan pemahaman tentang overfitting, dropout)</li>
    <li>Pokok dropout) pada subbab ini</li>
    <li>Kerangka: dropout dan normalisasi batch menahan overfitting; dimensi hitung terkait: bobot bersama CNN memangkas jumlah parameter</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti overfitting, dropout) sebagaimana dirumuskan pakem kelompok Deep Learning dan Jaringan Saraf: dropout dan normalisasi batch menahan overfitting. Istilah penyusunnya — overfitting; dropout) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam sejarah perkembangan pemahaman tentang overfitting, dropout). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur overfitting, dropout) diringkas oleh pakem kelompok berikut: Adam dan SGD adalah pengoptimal pelatihan jaringan. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi overfitting, dropout) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus overfitting dari awal sampai akhir: rumusan soal, penerapan pakem bobot bersama CNN memangkas jumlah parameter pada overfitting, dropout), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data overfitting yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang overfitting, dropout) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam sejarah perkembangan pemahaman tentang overfitting, dropout). Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan overfitting, dropout)") dan subbab berikutnya ("Sintesis sementara mengenai overfitting, dropout)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan overfitting, dropout)" sebagai bekal masuk; tanpa bekal itu, overfitting, dropout) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai overfitting, dropout)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kecerdasan Artifisial dan Pembelajaran Mesin ditopang oleh pakem aturan rantai menggerakkan backpropagation; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil overfitting, dropout) sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>G. Sintesis sementara mengenai overfitting, dropout)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan overfitting, dropout) secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang overfitting, dropout). Pada akhir subbab, pembaca sanggup membedakan overfitting dari dropout) dan memilih pendekatan yang tepat untuk masing-masing di dalam sejarah perkembangan pemahaman tentang overfitting, dropout).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai overfitting dalam sejarah perkembangan pemahaman tentang overfitting, dropout)</li>
    <li>Pokok dropout) pada subbab ini</li>
    <li>Kerangka: fitur dipelajari hierarkis dari garis sampai objek; kerangka kerja terkait: bobot bersama CNN memangkas jumlah parameter</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: overfitting, dropout) dipahami mengikuti pakem kelompok Deep Learning dan Jaringan Saraf — dropout dan normalisasi batch menahan overfitting. Istilah penyusunnya — overfitting; dropout) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam sejarah perkembangan pemahaman tentang overfitting, dropout). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada overfitting, dropout) bertumpu pada pakem kelompok ini: fitur dipelajari hierarkis dari garis sampai objek. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal overfitting, dropout) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi sejarah perkembangan pemahaman tentang overfitting, dropout) diambil kasus yang memuat overfitting, lalu overfitting, dropout) dikerjakan mengikuti pakem Adam dan SGD adalah pengoptimal pelatihan jaringan sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data overfitting dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga overfitting, dropout) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini sejarah perkembangan pemahaman tentang overfitting, dropout) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam overfitting, dropout)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Perbandingan dengan pendekatan lain dalam overfitting, dropout)" sebagai bekal masuk; tanpa bekal itu, overfitting, dropout) kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal sejarah perkembangan pemahaman tentang overfitting, dropout) untuk dipakai pada bab berikutnya, "Parameter penentu dan sensitivitasnya pada jaringan saraf (perceptron, sigmoid, ReLU". Dalam susunan cabang Kecerdasan Artifisial dan Pembelajaran Mesin, subbab ini menempati simpul yang menghubungkan sejarah perkembangan pemahaman tentang overfitting, dropout) dengan pakem aturan rantai menggerakkan backpropagation; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 16: Parameter penentu dan sensitivitasnya pada jaringan saraf (perceptron, sigmoid, ReLU</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Jaringan Saraf: Perceptron hingga Backpropagation" (Bidang Ilmu Komputer, cabang Kecerdasan Artifisial dan Pembelajaran Mesin, kelompok Deep Learning dan Jaringan Saraf). Isi bab bergerak melalui pengertian jaringan saraf (perceptron, sigmoid, ReLU dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar jaringan saraf (perceptron, sigmoid, ReLU; Penerapan jaringan saraf (perceptron, sigmoid, ReLU pada kasus nyata; Batas keabsahan dan kegagalan model jaringan saraf (perceptron, sigmoid, ReLU. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan parameter penentu dan sensitivitasnya pada jaringan saraf (perceptron, sigmoid, ReLU sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian jaringan saraf (perceptron, sigmoid, ReLU dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan jaringan saraf (perceptron, sigmoid, ReLU secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada jaringan saraf (perceptron, sigmoid, ReLU. Pada akhir subbab, pembaca sanggup membedakan jaringan saraf (perceptron dari sigmoid dan memilih pendekatan yang tepat untuk masing-masing di dalam parameter penentu dan sensitivitasnya pada jaringan saraf (perceptron, sigmoid, ReLU.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian jaringan saraf (perceptron dalam parameter penentu dan sensitivitasnya pada jaringan saraf (perceptron, sigmoid, ReLU</li>
    <li>Pokok sigmoid pada subbab ini</li>
    <li>Pokok reLU pada subbab ini</li>
    <li>Kerangka: bobot bersama CNN memangkas jumlah parameter; dimensi hitung terkait: dropout dan normalisasi batch menahan overfitting</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah jaringan saraf (perceptron, sigmoid, ReLU, dibaca persis dalam pakem kelompok Deep Learning dan Jaringan Saraf: bobot bersama CNN memangkas jumlah parameter. Unsur istilah yang menyusunnya (jaringan saraf (perceptron; sigmoid; reLU) diurai lebih dulu, sebab kekeliruan pada parameter penentu dan sensitivitasnya pada jaringan saraf (perceptron, sigmoid, ReLU umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: Adam dan SGD adalah pengoptimal pelatihan jaringan. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks jaringan saraf (perceptron, sigmoid, ReLU.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada jaringan saraf (perceptron, sigmoid, ReLU, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang parameter penentu dan sensitivitasnya pada jaringan saraf (perceptron, sigmoid, ReLU yang memuat jaringan saraf (perceptron: diketahui dan ditanyakan ditulis lebih dulu, pakem fitur dipelajari hierarkis dari garis sampai objek diterapkan pada jaringan saraf (perceptron, sigmoid, ReLU baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada jaringan saraf (perceptron diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada jaringan saraf (perceptron, sigmoid, ReLU, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam parameter penentu dan sensitivitasnya pada jaringan saraf (perceptron, sigmoid, ReLU. Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar jaringan saraf (perceptron, sigmoid, ReLU") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, jaringan saraf (perceptron, sigmoid, ReLU meletakkan bekal bagi seluruh rangkaian parameter penentu dan sensitivitasnya pada jaringan saraf (perceptron, sigmoid, ReLU. Ke depan, hasilnya diteruskan ke "Besaran penentu dan hubungan dasar jaringan saraf (perceptron, sigmoid, ReLU", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kecerdasan Artifisial dan Pembelajaran Mesin, pokok ini bertumpu pada pakem dropout dan normalisasi batch menahan overfitting dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar jaringan saraf (perceptron, sigmoid, ReLU</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan jaringan saraf (perceptron, sigmoid, ReLU secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada jaringan saraf (perceptron, sigmoid, ReLU. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai jaringan saraf (perceptron — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam parameter penentu dan sensitivitasnya pada jaringan saraf (perceptron, sigmoid, ReLU</li>
    <li>Pokok hubungan dasar jaringan saraf (perceptron pada subbab ini</li>
    <li>Pokok sigmoid pada subbab ini</li>
    <li>Kerangka: dropout dan normalisasi batch menahan overfitting; dimensi hitung terkait: bobot bersama CNN memangkas jumlah parameter</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti jaringan saraf (perceptron, sigmoid, ReLU sebagaimana dirumuskan pakem kelompok Deep Learning dan Jaringan Saraf: Adam dan SGD adalah pengoptimal pelatihan jaringan. Pembaca dikenalkan pada kosakata pokoknya — jaringan saraf (perceptron; sigmoid; reLU — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di parameter penentu dan sensitivitasnya pada jaringan saraf (perceptron, sigmoid, ReLU, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur jaringan saraf (perceptron, sigmoid, ReLU diringkas oleh pakem kelompok berikut: bobot bersama CNN memangkas jumlah parameter. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi jaringan saraf (perceptron, sigmoid, ReLU pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus jaringan saraf (perceptron dari awal sampai akhir: rumusan soal, penerapan pakem LSTM dan GRU menangani data berurutan pada jaringan saraf (perceptron, sigmoid, ReLU, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data jaringan saraf (perceptron yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang jaringan saraf (perceptron, sigmoid, ReLU dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam parameter penentu dan sensitivitasnya pada jaringan saraf (perceptron, sigmoid, ReLU. Ruang subbab sebelumnya ("Pengertian jaringan saraf (perceptron, sigmoid, ReLU dan kedudukannya dalam bab ini") dan subbab berikutnya ("Penerapan jaringan saraf (perceptron, sigmoid, ReLU pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian jaringan saraf (perceptron, sigmoid, ReLU dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, jaringan saraf (perceptron, sigmoid, ReLU kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan jaringan saraf (perceptron, sigmoid, ReLU pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kecerdasan Artifisial dan Pembelajaran Mesin ditopang oleh pakem fitur dipelajari hierarkis dari garis sampai objek; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil jaringan saraf (perceptron, sigmoid, ReLU sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada jaringan saraf (perceptron, sigmoid, ReLU rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam parameter penentu dan sensitivitasnya pada jaringan saraf (perceptron, sigmoid, ReLU. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem bobot bersama CNN memangkas jumlah parameter, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>C. Penerapan jaringan saraf (perceptron, sigmoid, ReLU pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan jaringan saraf (perceptron, sigmoid, ReLU secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada jaringan saraf (perceptron, sigmoid, ReLU. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil jaringan saraf (perceptron dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan jaringan saraf (perceptron dalam parameter penentu dan sensitivitasnya pada jaringan saraf (perceptron, sigmoid, ReLU</li>
    <li>Pokok sigmoid pada subbab ini</li>
    <li>Pokok reLU pada kasus nyata pada subbab ini</li>
    <li>Kerangka: LSTM dan GRU menangani data berurutan; kerangka kerja terkait: aturan rantai menggerakkan backpropagation</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti jaringan saraf (perceptron, sigmoid, ReLU sebagaimana dirumuskan pakem kelompok Deep Learning dan Jaringan Saraf: Adam dan SGD adalah pengoptimal pelatihan jaringan. Pembaca dikenalkan pada kosakata pokoknya — jaringan saraf (perceptron; sigmoid; reLU — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di parameter penentu dan sensitivitasnya pada jaringan saraf (perceptron, sigmoid, ReLU, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur jaringan saraf (perceptron, sigmoid, ReLU diringkas oleh pakem kelompok berikut: bobot bersama CNN memangkas jumlah parameter. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi jaringan saraf (perceptron, sigmoid, ReLU pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus jaringan saraf (perceptron dari awal sampai akhir: rumusan soal, penerapan pakem dropout dan normalisasi batch menahan overfitting pada jaringan saraf (perceptron, sigmoid, ReLU, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data jaringan saraf (perceptron yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang jaringan saraf (perceptron, sigmoid, ReLU dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini parameter penentu dan sensitivitasnya pada jaringan saraf (perceptron, sigmoid, ReLU dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar jaringan saraf (perceptron, sigmoid, ReLU") dan subbab berikutnya ("Batas keabsahan dan kegagalan model jaringan saraf (perceptron, sigmoid, ReLU") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar jaringan saraf (perceptron, sigmoid, ReLU" sebagai bekal masuk; tanpa bekal itu, jaringan saraf (perceptron, sigmoid, ReLU kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model jaringan saraf (perceptron, sigmoid, ReLU", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kecerdasan Artifisial dan Pembelajaran Mesin ditopang oleh pakem aturan rantai menggerakkan backpropagation; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil jaringan saraf (perceptron, sigmoid, ReLU sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada jaringan saraf (perceptron, sigmoid, ReLU rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam parameter penentu dan sensitivitasnya pada jaringan saraf (perceptron, sigmoid, ReLU. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem bobot bersama CNN memangkas jumlah parameter, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>D. Batas keabsahan dan kegagalan model jaringan saraf (perceptron, sigmoid, ReLU</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan jaringan saraf (perceptron, sigmoid, ReLU secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada jaringan saraf (perceptron, sigmoid, ReLU. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai jaringan saraf (perceptron — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam parameter penentu dan sensitivitasnya pada jaringan saraf (perceptron, sigmoid, ReLU</li>
    <li>Pokok kegagalan model jaringan saraf (perceptron pada subbab ini</li>
    <li>Pokok sigmoid pada subbab ini</li>
    <li>Kerangka: bobot bersama CNN memangkas jumlah parameter; kerangka kerja terkait: fitur dipelajari hierarkis dari garis sampai objek</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti jaringan saraf (perceptron, sigmoid, ReLU sebagaimana dirumuskan pakem kelompok Deep Learning dan Jaringan Saraf: Adam dan SGD adalah pengoptimal pelatihan jaringan. Istilah penyusunnya — jaringan saraf (perceptron; sigmoid; reLU — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam parameter penentu dan sensitivitasnya pada jaringan saraf (perceptron, sigmoid, ReLU. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur jaringan saraf (perceptron, sigmoid, ReLU diringkas oleh pakem kelompok berikut: bobot bersama CNN memangkas jumlah parameter. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi jaringan saraf (perceptron, sigmoid, ReLU pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus jaringan saraf (perceptron dari awal sampai akhir: rumusan soal, penerapan pakem aturan rantai menggerakkan backpropagation pada jaringan saraf (perceptron, sigmoid, ReLU, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data jaringan saraf (perceptron yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang jaringan saraf (perceptron, sigmoid, ReLU dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam parameter penentu dan sensitivitasnya pada jaringan saraf (perceptron, sigmoid, ReLU. Ruang subbab sebelumnya ("Penerapan jaringan saraf (perceptron, sigmoid, ReLU pada kasus nyata") dan subbab berikutnya ("Sejarah singkat pemahaman tentang jaringan saraf (perceptron, sigmoid, ReLU") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan jaringan saraf (perceptron, sigmoid, ReLU pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, jaringan saraf (perceptron, sigmoid, ReLU kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang jaringan saraf (perceptron, sigmoid, ReLU", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kecerdasan Artifisial dan Pembelajaran Mesin ditopang oleh pakem LSTM dan GRU menangani data berurutan; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil jaringan saraf (perceptron, sigmoid, ReLU sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>E. Sejarah singkat pemahaman tentang jaringan saraf (perceptron, sigmoid, ReLU</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan jaringan saraf (perceptron, sigmoid, ReLU secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada jaringan saraf (perceptron, sigmoid, ReLU. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil jaringan saraf (perceptron dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang jaringan saraf (perceptron dalam parameter penentu dan sensitivitasnya pada jaringan saraf (perceptron, sigmoid, ReLU</li>
    <li>Pokok sigmoid pada subbab ini</li>
    <li>Pokok reLU pada subbab ini</li>
    <li>Kerangka: aturan rantai menggerakkan backpropagation; dimensi hitung terkait: LSTM dan GRU menangani data berurutan</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: jaringan saraf (perceptron, sigmoid, ReLU dipahami mengikuti pakem kelompok Deep Learning dan Jaringan Saraf — bobot bersama CNN memangkas jumlah parameter. Unsur istilah yang menyusunnya (jaringan saraf (perceptron; sigmoid; reLU) diurai lebih dulu, sebab kekeliruan pada parameter penentu dan sensitivitasnya pada jaringan saraf (perceptron, sigmoid, ReLU umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada jaringan saraf (perceptron, sigmoid, ReLU bertumpu pada pakem kelompok ini: Adam dan SGD adalah pengoptimal pelatihan jaringan. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal jaringan saraf (perceptron, sigmoid, ReLU dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi parameter penentu dan sensitivitasnya pada jaringan saraf (perceptron, sigmoid, ReLU diambil kasus yang memuat jaringan saraf (perceptron, lalu jaringan saraf (perceptron, sigmoid, ReLU dikerjakan mengikuti pakem fitur dipelajari hierarkis dari garis sampai objek sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data jaringan saraf (perceptron dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga jaringan saraf (perceptron, sigmoid, ReLU harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam parameter penentu dan sensitivitasnya pada jaringan saraf (perceptron, sigmoid, ReLU. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model jaringan saraf (perceptron, sigmoid, ReLU") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam jaringan saraf (perceptron, sigmoid, ReLU") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model jaringan saraf (perceptron, sigmoid, ReLU" sebagai bekal masuk; tanpa bekal itu, jaringan saraf (perceptron, sigmoid, ReLU kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam jaringan saraf (perceptron, sigmoid, ReLU", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kecerdasan Artifisial dan Pembelajaran Mesin, subbab ini menempati simpul yang menghubungkan parameter penentu dan sensitivitasnya pada jaringan saraf (perceptron, sigmoid, ReLU dengan pakem dropout dan normalisasi batch menahan overfitting; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>F. Perbandingan dengan pendekatan lain dalam jaringan saraf (perceptron, sigmoid, ReLU</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan jaringan saraf (perceptron, sigmoid, ReLU secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada jaringan saraf (perceptron, sigmoid, ReLU. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil jaringan saraf (perceptron dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam jaringan saraf (perceptron dalam parameter penentu dan sensitivitasnya pada jaringan saraf (perceptron, sigmoid, ReLU</li>
    <li>Pokok sigmoid pada subbab ini</li>
    <li>Pokok reLU pada subbab ini</li>
    <li>Kerangka: fitur dipelajari hierarkis dari garis sampai objek; dimensi hitung terkait: Adam dan SGD adalah pengoptimal pelatihan jaringan</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti jaringan saraf (perceptron, sigmoid, ReLU sebagaimana dirumuskan pakem kelompok Deep Learning dan Jaringan Saraf: bobot bersama CNN memangkas jumlah parameter. Istilah penyusunnya — jaringan saraf (perceptron; sigmoid; reLU — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam parameter penentu dan sensitivitasnya pada jaringan saraf (perceptron, sigmoid, ReLU. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur jaringan saraf (perceptron, sigmoid, ReLU diringkas oleh pakem kelompok berikut: Adam dan SGD adalah pengoptimal pelatihan jaringan. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi jaringan saraf (perceptron, sigmoid, ReLU pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus jaringan saraf (perceptron dari awal sampai akhir: rumusan soal, penerapan pakem fitur dipelajari hierarkis dari garis sampai objek pada jaringan saraf (perceptron, sigmoid, ReLU, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data jaringan saraf (perceptron yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang jaringan saraf (perceptron, sigmoid, ReLU dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini parameter penentu dan sensitivitasnya pada jaringan saraf (perceptron, sigmoid, ReLU dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang jaringan saraf (perceptron, sigmoid, ReLU") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang jaringan saraf (perceptron, sigmoid, ReLU" sebagai bekal masuk; tanpa bekal itu, jaringan saraf (perceptron, sigmoid, ReLU kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal parameter penentu dan sensitivitasnya pada jaringan saraf (perceptron, sigmoid, ReLU untuk dipakai pada bab berikutnya, "Bukti dan data mengenai forward/backward". Kedudukan subbab ini pada cabang Kecerdasan Artifisial dan Pembelajaran Mesin ditopang oleh pakem dropout dan normalisasi batch menahan overfitting; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil jaringan saraf (perceptron, sigmoid, ReLU sebagai bahan mentahnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 17: Bukti dan data mengenai forward/backward</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Jaringan Saraf: Perceptron hingga Backpropagation" (Bidang Ilmu Komputer, cabang Kecerdasan Artifisial dan Pembelajaran Mesin, kelompok Deep Learning dan Jaringan Saraf). Isi bab bergerak melalui mekanisme forward/backward langkah demi langkah; Pertanyaan terbuka terkait forward/backward; Sejarah singkat pemahaman tentang forward/backward; Teknik pengukuran yang terkait dengan forward/backward. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan bukti dan data mengenai forward/backward sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Mekanisme forward/backward langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan forward/backward secara tepat dalam rangkaian bukti dan data mengenai forward/backward. Pada akhir subbab, pembaca sanggup membedakan forward/backward dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam bukti dan data mengenai forward/backward.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme forward/backward langkah demi langkah dalam bukti dan data mengenai forward/backward</li>
    <li>Kerangka: aturan rantai menggerakkan backpropagation; dimensi hitung terkait: bobot bersama CNN memangkas jumlah parameter</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: forward/backward dipahami mengikuti pakem kelompok Deep Learning dan Jaringan Saraf — LSTM dan GRU menangani data berurutan. Pembaca dikenalkan pada kosakata pokoknya — forward/backward — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di bukti dan data mengenai forward/backward, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada forward/backward bertumpu pada pakem kelompok ini: fitur dipelajari hierarkis dari garis sampai objek. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal forward/backward dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi bukti dan data mengenai forward/backward diambil kasus yang memuat forward/backward, lalu forward/backward dikerjakan mengikuti pakem dropout dan normalisasi batch menahan overfitting sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data forward/backward dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga forward/backward harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini bukti dan data mengenai forward/backward dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Pertanyaan terbuka terkait forward/backward") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, forward/backward meletakkan bekal bagi seluruh rangkaian bukti dan data mengenai forward/backward. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait forward/backward", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kecerdasan Artifisial dan Pembelajaran Mesin, subbab ini menempati simpul yang menghubungkan bukti dan data mengenai forward/backward dengan pakem aturan rantai menggerakkan backpropagation; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada forward/backward, kekeliruan khas pembaca adalah tertukar antara forward/backward dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>B. Pertanyaan terbuka terkait forward/backward</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan forward/backward secara tepat dalam rangkaian bukti dan data mengenai forward/backward. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil forward/backward dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait forward/backward dalam bukti dan data mengenai forward/backward</li>
    <li>Kerangka: bobot bersama CNN memangkas jumlah parameter; kerangka kerja terkait: Adam dan SGD adalah pengoptimal pelatihan jaringan</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah forward/backward, dibaca persis dalam pakem kelompok Deep Learning dan Jaringan Saraf: LSTM dan GRU menangani data berurutan. Unsur istilah yang menyusunnya (forward/backward) diurai lebih dulu, sebab kekeliruan pada bukti dan data mengenai forward/backward umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: bobot bersama CNN memangkas jumlah parameter. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks forward/backward.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada forward/backward, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang bukti dan data mengenai forward/backward yang memuat forward/backward: diketahui dan ditanyakan ditulis lebih dulu, pakem aturan rantai menggerakkan backpropagation diterapkan pada forward/backward baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada forward/backward diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada forward/backward, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini bukti dan data mengenai forward/backward dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Mekanisme forward/backward langkah demi langkah") dan subbab berikutnya ("Sejarah singkat pemahaman tentang forward/backward") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme forward/backward langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, forward/backward kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang forward/backward", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kecerdasan Artifisial dan Pembelajaran Mesin, pokok ini bertumpu pada pakem dropout dan normalisasi batch menahan overfitting dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>C. Sejarah singkat pemahaman tentang forward/backward</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan forward/backward secara tepat dalam rangkaian bukti dan data mengenai forward/backward. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil forward/backward dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang forward/backward dalam bukti dan data mengenai forward/backward</li>
    <li>Kerangka: Adam dan SGD adalah pengoptimal pelatihan jaringan; dimensi hitung terkait: dropout dan normalisasi batch menahan overfitting</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti forward/backward sebagaimana dirumuskan pakem kelompok Deep Learning dan Jaringan Saraf: LSTM dan GRU menangani data berurutan. Pembaca dikenalkan pada kosakata pokoknya — forward/backward — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di bukti dan data mengenai forward/backward, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur forward/backward diringkas oleh pakem kelompok berikut: bobot bersama CNN memangkas jumlah parameter. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi forward/backward pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus forward/backward dari awal sampai akhir: rumusan soal, penerapan pakem dropout dan normalisasi batch menahan overfitting pada forward/backward, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data forward/backward yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang forward/backward dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam bukti dan data mengenai forward/backward. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait forward/backward") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan forward/backward") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait forward/backward" sebagai bekal masuk; tanpa bekal itu, forward/backward kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan forward/backward", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kecerdasan Artifisial dan Pembelajaran Mesin ditopang oleh pakem Adam dan SGD adalah pengoptimal pelatihan jaringan; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil forward/backward sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>D. Teknik pengukuran yang terkait dengan forward/backward</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan forward/backward secara tepat dalam rangkaian bukti dan data mengenai forward/backward. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok forward/backward tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan forward/backward dalam bukti dan data mengenai forward/backward</li>
    <li>Kerangka: bobot bersama CNN memangkas jumlah parameter; kerangka kerja terkait: fitur dipelajari hierarkis dari garis sampai objek</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: forward/backward dipahami mengikuti pakem kelompok Deep Learning dan Jaringan Saraf — LSTM dan GRU menangani data berurutan. Pembaca dikenalkan pada kosakata pokoknya — forward/backward — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di bukti dan data mengenai forward/backward, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada forward/backward bertumpu pada pakem kelompok ini: dropout dan normalisasi batch menahan overfitting. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal forward/backward dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi bukti dan data mengenai forward/backward diambil kasus yang memuat forward/backward, lalu forward/backward dikerjakan mengikuti pakem aturan rantai menggerakkan backpropagation sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data forward/backward dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga forward/backward harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam bukti dan data mengenai forward/backward. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang forward/backward") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam forward/backward") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang forward/backward" sebagai bekal masuk; tanpa bekal itu, forward/backward kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam forward/backward", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kecerdasan Artifisial dan Pembelajaran Mesin, subbab ini menempati simpul yang menghubungkan bukti dan data mengenai forward/backward dengan pakem Adam dan SGD adalah pengoptimal pelatihan jaringan; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada forward/backward, kekeliruan khas pembaca adalah tertukar antara forward/backward dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>E. Perbandingan dengan pendekatan lain dalam forward/backward</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan forward/backward secara tepat dalam rangkaian bukti dan data mengenai forward/backward. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok forward/backward tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam forward/backward dalam bukti dan data mengenai forward/backward</li>
    <li>Kerangka: aturan rantai menggerakkan backpropagation; dimensi hitung terkait: LSTM dan GRU menangani data berurutan</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: forward/backward dipahami mengikuti pakem kelompok Deep Learning dan Jaringan Saraf — LSTM dan GRU menangani data berurutan. Pembaca dikenalkan pada kosakata pokoknya — forward/backward — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di bukti dan data mengenai forward/backward, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada forward/backward bertumpu pada pakem kelompok ini: bobot bersama CNN memangkas jumlah parameter. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal forward/backward dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi bukti dan data mengenai forward/backward diambil kasus yang memuat forward/backward, lalu forward/backward dikerjakan mengikuti pakem dropout dan normalisasi batch menahan overfitting sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data forward/backward dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga forward/backward harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam bukti dan data mengenai forward/backward. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan forward/backward") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan forward/backward" sebagai bekal masuk; tanpa bekal itu, forward/backward kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal bukti dan data mengenai forward/backward untuk dipakai pada bab berikutnya, "Studi kasus: jaringan saraf (perceptron, sigmoid, ReLU pada sistem nyata". Dalam susunan cabang Kecerdasan Artifisial dan Pembelajaran Mesin, subbab ini menempati simpul yang menghubungkan bukti dan data mengenai forward/backward dengan pakem aturan rantai menggerakkan backpropagation; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 18: Studi kasus: jaringan saraf (perceptron, sigmoid, ReLU pada sistem nyata</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Jaringan Saraf: Perceptron hingga Backpropagation" (Bidang Ilmu Komputer, cabang Kecerdasan Artifisial dan Pembelajaran Mesin, kelompok Deep Learning dan Jaringan Saraf). Isi bab bergerak melalui pengertian jaringan saraf (perceptron, sigmoid, ReLU dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar jaringan saraf (perceptron, sigmoid, ReLU; Bukti, data, dan contoh pendukung jaringan saraf (perceptron, sigmoid, ReLU; Batas keabsahan dan kegagalan model jaringan saraf (perceptron, sigmoid, ReLU. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan studi kasus: jaringan saraf (perceptron, sigmoid, ReLU pada sistem nyata sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian jaringan saraf (perceptron, sigmoid, ReLU dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan jaringan saraf (perceptron, sigmoid, ReLU secara tepat dalam rangkaian studi kasus: jaringan saraf (perceptron, sigmoid, ReLU pada sistem nyata. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok jaringan saraf (perceptron tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian jaringan saraf (perceptron dalam studi kasus: jaringan saraf (perceptron, sigmoid, ReLU pada sistem nyata</li>
    <li>Pokok sigmoid pada subbab ini</li>
    <li>Pokok reLU pada subbab ini</li>
    <li>Kerangka: aturan rantai menggerakkan backpropagation; dimensi hitung terkait: LSTM dan GRU menangani data berurutan</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah jaringan saraf (perceptron, sigmoid, ReLU, dibaca persis dalam pakem kelompok Deep Learning dan Jaringan Saraf: Adam dan SGD adalah pengoptimal pelatihan jaringan. Istilah penyusunnya — jaringan saraf (perceptron; sigmoid; reLU — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam studi kasus: jaringan saraf (perceptron, sigmoid, ReLU pada sistem nyata. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: LSTM dan GRU menangani data berurutan. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks jaringan saraf (perceptron, sigmoid, ReLU.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada jaringan saraf (perceptron, sigmoid, ReLU, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang studi kasus: jaringan saraf (perceptron, sigmoid, ReLU pada sistem nyata yang memuat jaringan saraf (perceptron: diketahui dan ditanyakan ditulis lebih dulu, pakem bobot bersama CNN memangkas jumlah parameter diterapkan pada jaringan saraf (perceptron, sigmoid, ReLU baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada jaringan saraf (perceptron diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada jaringan saraf (perceptron, sigmoid, ReLU, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini studi kasus: jaringan saraf (perceptron, sigmoid, ReLU pada sistem nyata dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar jaringan saraf (perceptron, sigmoid, ReLU") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, jaringan saraf (perceptron, sigmoid, ReLU meletakkan bekal bagi seluruh rangkaian studi kasus: jaringan saraf (perceptron, sigmoid, ReLU pada sistem nyata. Ke depan, hasilnya diteruskan ke "Besaran penentu dan hubungan dasar jaringan saraf (perceptron, sigmoid, ReLU", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kecerdasan Artifisial dan Pembelajaran Mesin, pokok ini bertumpu pada pakem fitur dipelajari hierarkis dari garis sampai objek dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar jaringan saraf (perceptron, sigmoid, ReLU</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan jaringan saraf (perceptron, sigmoid, ReLU secara tepat dalam rangkaian studi kasus: jaringan saraf (perceptron, sigmoid, ReLU pada sistem nyata. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil jaringan saraf (perceptron dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam studi kasus: jaringan saraf (perceptron, sigmoid, ReLU pada sistem nyata</li>
    <li>Pokok hubungan dasar jaringan saraf (perceptron pada subbab ini</li>
    <li>Pokok sigmoid pada subbab ini</li>
    <li>Kerangka: bobot bersama CNN memangkas jumlah parameter; kerangka kerja terkait: fitur dipelajari hierarkis dari garis sampai objek</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: jaringan saraf (perceptron, sigmoid, ReLU dipahami mengikuti pakem kelompok Deep Learning dan Jaringan Saraf — Adam dan SGD adalah pengoptimal pelatihan jaringan. Pembaca dikenalkan pada kosakata pokoknya — jaringan saraf (perceptron; sigmoid; reLU — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di studi kasus: jaringan saraf (perceptron, sigmoid, ReLU pada sistem nyata, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada jaringan saraf (perceptron, sigmoid, ReLU bertumpu pada pakem kelompok ini: dropout dan normalisasi batch menahan overfitting. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal jaringan saraf (perceptron, sigmoid, ReLU dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi studi kasus: jaringan saraf (perceptron, sigmoid, ReLU pada sistem nyata diambil kasus yang memuat jaringan saraf (perceptron, lalu jaringan saraf (perceptron, sigmoid, ReLU dikerjakan mengikuti pakem fitur dipelajari hierarkis dari garis sampai objek sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data jaringan saraf (perceptron dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga jaringan saraf (perceptron, sigmoid, ReLU harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam studi kasus: jaringan saraf (perceptron, sigmoid, ReLU pada sistem nyata. Ruang subbab sebelumnya ("Pengertian jaringan saraf (perceptron, sigmoid, ReLU dan kedudukannya dalam bab ini") dan subbab berikutnya ("Bukti, data, dan contoh pendukung jaringan saraf (perceptron, sigmoid, ReLU") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian jaringan saraf (perceptron, sigmoid, ReLU dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, jaringan saraf (perceptron, sigmoid, ReLU kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung jaringan saraf (perceptron, sigmoid, ReLU", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kecerdasan Artifisial dan Pembelajaran Mesin, subbab ini menempati simpul yang menghubungkan studi kasus: jaringan saraf (perceptron, sigmoid, ReLU pada sistem nyata dengan pakem LSTM dan GRU menangani data berurutan; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada jaringan saraf (perceptron, sigmoid, ReLU, kekeliruan khas pembaca adalah tertukar antara jaringan saraf (perceptron dan sigmoid, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>C. Bukti, data, dan contoh pendukung jaringan saraf (perceptron, sigmoid, ReLU</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan jaringan saraf (perceptron, sigmoid, ReLU secara tepat dalam rangkaian studi kasus: jaringan saraf (perceptron, sigmoid, ReLU pada sistem nyata. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil jaringan saraf (perceptron dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam studi kasus: jaringan saraf (perceptron, sigmoid, ReLU pada sistem nyata</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung jaringan saraf (perceptron pada subbab ini</li>
    <li>Kerangka: LSTM dan GRU menangani data berurutan; kerangka kerja terkait: aturan rantai menggerakkan backpropagation</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: jaringan saraf (perceptron, sigmoid, ReLU dipahami mengikuti pakem kelompok Deep Learning dan Jaringan Saraf — Adam dan SGD adalah pengoptimal pelatihan jaringan. Istilah penyusunnya — jaringan saraf (perceptron; sigmoid; reLU — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam studi kasus: jaringan saraf (perceptron, sigmoid, ReLU pada sistem nyata. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada jaringan saraf (perceptron, sigmoid, ReLU bertumpu pada pakem kelompok ini: LSTM dan GRU menangani data berurutan. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal jaringan saraf (perceptron, sigmoid, ReLU dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi studi kasus: jaringan saraf (perceptron, sigmoid, ReLU pada sistem nyata diambil kasus yang memuat jaringan saraf (perceptron, lalu jaringan saraf (perceptron, sigmoid, ReLU dikerjakan mengikuti pakem bobot bersama CNN memangkas jumlah parameter sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data jaringan saraf (perceptron dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga jaringan saraf (perceptron, sigmoid, ReLU harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam studi kasus: jaringan saraf (perceptron, sigmoid, ReLU pada sistem nyata. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar jaringan saraf (perceptron, sigmoid, ReLU") dan subbab berikutnya ("Batas keabsahan dan kegagalan model jaringan saraf (perceptron, sigmoid, ReLU") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar jaringan saraf (perceptron, sigmoid, ReLU" sebagai bekal masuk; tanpa bekal itu, jaringan saraf (perceptron, sigmoid, ReLU kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model jaringan saraf (perceptron, sigmoid, ReLU", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kecerdasan Artifisial dan Pembelajaran Mesin, subbab ini menempati simpul yang menghubungkan studi kasus: jaringan saraf (perceptron, sigmoid, ReLU pada sistem nyata dengan pakem fitur dipelajari hierarkis dari garis sampai objek; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>D. Batas keabsahan dan kegagalan model jaringan saraf (perceptron, sigmoid, ReLU</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan jaringan saraf (perceptron, sigmoid, ReLU secara tepat dalam rangkaian studi kasus: jaringan saraf (perceptron, sigmoid, ReLU pada sistem nyata. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai jaringan saraf (perceptron — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam studi kasus: jaringan saraf (perceptron, sigmoid, ReLU pada sistem nyata</li>
    <li>Pokok kegagalan model jaringan saraf (perceptron pada subbab ini</li>
    <li>Pokok sigmoid pada subbab ini</li>
    <li>Kerangka: Adam dan SGD adalah pengoptimal pelatihan jaringan; kerangka kerja terkait: fitur dipelajari hierarkis dari garis sampai objek</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah jaringan saraf (perceptron, sigmoid, ReLU, dibaca persis dalam pakem kelompok Deep Learning dan Jaringan Saraf: Adam dan SGD adalah pengoptimal pelatihan jaringan. Unsur istilah yang menyusunnya (jaringan saraf (perceptron; sigmoid; reLU) diurai lebih dulu, sebab kekeliruan pada studi kasus: jaringan saraf (perceptron, sigmoid, ReLU pada sistem nyata umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: dropout dan normalisasi batch menahan overfitting. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks jaringan saraf (perceptron, sigmoid, ReLU.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada jaringan saraf (perceptron, sigmoid, ReLU, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang studi kasus: jaringan saraf (perceptron, sigmoid, ReLU pada sistem nyata yang memuat jaringan saraf (perceptron: diketahui dan ditanyakan ditulis lebih dulu, pakem bobot bersama CNN memangkas jumlah parameter diterapkan pada jaringan saraf (perceptron, sigmoid, ReLU baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada jaringan saraf (perceptron diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada jaringan saraf (perceptron, sigmoid, ReLU, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam studi kasus: jaringan saraf (perceptron, sigmoid, ReLU pada sistem nyata. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung jaringan saraf (perceptron, sigmoid, ReLU") dan subbab berikutnya ("Sejarah singkat pemahaman tentang jaringan saraf (perceptron, sigmoid, ReLU") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung jaringan saraf (perceptron, sigmoid, ReLU" sebagai bekal masuk; tanpa bekal itu, jaringan saraf (perceptron, sigmoid, ReLU kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang jaringan saraf (perceptron, sigmoid, ReLU", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kecerdasan Artifisial dan Pembelajaran Mesin, pokok ini bertumpu pada pakem LSTM dan GRU menangani data berurutan dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>E. Sejarah singkat pemahaman tentang jaringan saraf (perceptron, sigmoid, ReLU</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan jaringan saraf (perceptron, sigmoid, ReLU secara tepat dalam rangkaian studi kasus: jaringan saraf (perceptron, sigmoid, ReLU pada sistem nyata. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai jaringan saraf (perceptron — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang jaringan saraf (perceptron dalam studi kasus: jaringan saraf (perceptron, sigmoid, ReLU pada sistem nyata</li>
    <li>Pokok sigmoid pada subbab ini</li>
    <li>Pokok reLU pada subbab ini</li>
    <li>Kerangka: LSTM dan GRU menangani data berurutan; kerangka kerja terkait: fitur dipelajari hierarkis dari garis sampai objek</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti jaringan saraf (perceptron, sigmoid, ReLU sebagaimana dirumuskan pakem kelompok Deep Learning dan Jaringan Saraf: Adam dan SGD adalah pengoptimal pelatihan jaringan. Unsur istilah yang menyusunnya (jaringan saraf (perceptron; sigmoid; reLU) diurai lebih dulu, sebab kekeliruan pada studi kasus: jaringan saraf (perceptron, sigmoid, ReLU pada sistem nyata umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur jaringan saraf (perceptron, sigmoid, ReLU diringkas oleh pakem kelompok berikut: dropout dan normalisasi batch menahan overfitting. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi jaringan saraf (perceptron, sigmoid, ReLU pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus jaringan saraf (perceptron dari awal sampai akhir: rumusan soal, penerapan pakem aturan rantai menggerakkan backpropagation pada jaringan saraf (perceptron, sigmoid, ReLU, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data jaringan saraf (perceptron yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang jaringan saraf (perceptron, sigmoid, ReLU dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini studi kasus: jaringan saraf (perceptron, sigmoid, ReLU pada sistem nyata dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model jaringan saraf (perceptron, sigmoid, ReLU") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan jaringan saraf (perceptron, sigmoid, ReLU") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model jaringan saraf (perceptron, sigmoid, ReLU" sebagai bekal masuk; tanpa bekal itu, jaringan saraf (perceptron, sigmoid, ReLU kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan jaringan saraf (perceptron, sigmoid, ReLU", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kecerdasan Artifisial dan Pembelajaran Mesin ditopang oleh pakem fitur dipelajari hierarkis dari garis sampai objek; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil jaringan saraf (perceptron, sigmoid, ReLU sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>F. Teknik pengukuran yang terkait dengan jaringan saraf (perceptron, sigmoid, ReLU</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan jaringan saraf (perceptron, sigmoid, ReLU secara tepat dalam rangkaian studi kasus: jaringan saraf (perceptron, sigmoid, ReLU pada sistem nyata. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok jaringan saraf (perceptron tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan jaringan saraf (perceptron dalam studi kasus: jaringan saraf (perceptron, sigmoid, ReLU pada sistem nyata</li>
    <li>Pokok sigmoid pada subbab ini</li>
    <li>Pokok reLU pada subbab ini</li>
    <li>Kerangka: bobot bersama CNN memangkas jumlah parameter; kerangka kerja terkait: fitur dipelajari hierarkis dari garis sampai objek</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: jaringan saraf (perceptron, sigmoid, ReLU dipahami mengikuti pakem kelompok Deep Learning dan Jaringan Saraf — Adam dan SGD adalah pengoptimal pelatihan jaringan. Istilah penyusunnya — jaringan saraf (perceptron; sigmoid; reLU — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam studi kasus: jaringan saraf (perceptron, sigmoid, ReLU pada sistem nyata. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada jaringan saraf (perceptron, sigmoid, ReLU bertumpu pada pakem kelompok ini: dropout dan normalisasi batch menahan overfitting. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal jaringan saraf (perceptron, sigmoid, ReLU dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi studi kasus: jaringan saraf (perceptron, sigmoid, ReLU pada sistem nyata diambil kasus yang memuat jaringan saraf (perceptron, lalu jaringan saraf (perceptron, sigmoid, ReLU dikerjakan mengikuti pakem aturan rantai menggerakkan backpropagation sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data jaringan saraf (perceptron dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga jaringan saraf (perceptron, sigmoid, ReLU harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam studi kasus: jaringan saraf (perceptron, sigmoid, ReLU pada sistem nyata. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang jaringan saraf (perceptron, sigmoid, ReLU") dan subbab berikutnya ("Sintesis sementara mengenai jaringan saraf (perceptron, sigmoid, ReLU") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang jaringan saraf (perceptron, sigmoid, ReLU" sebagai bekal masuk; tanpa bekal itu, jaringan saraf (perceptron, sigmoid, ReLU kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai jaringan saraf (perceptron, sigmoid, ReLU", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kecerdasan Artifisial dan Pembelajaran Mesin, subbab ini menempati simpul yang menghubungkan studi kasus: jaringan saraf (perceptron, sigmoid, ReLU pada sistem nyata dengan pakem fitur dipelajari hierarkis dari garis sampai objek; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada jaringan saraf (perceptron, sigmoid, ReLU, kekeliruan khas pembaca adalah tertukar antara jaringan saraf (perceptron dan sigmoid, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>G. Sintesis sementara mengenai jaringan saraf (perceptron, sigmoid, ReLU</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan jaringan saraf (perceptron, sigmoid, ReLU secara tepat dalam rangkaian studi kasus: jaringan saraf (perceptron, sigmoid, ReLU pada sistem nyata. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok jaringan saraf (perceptron tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai jaringan saraf (perceptron dalam studi kasus: jaringan saraf (perceptron, sigmoid, ReLU pada sistem nyata</li>
    <li>Pokok sigmoid pada subbab ini</li>
    <li>Pokok reLU pada subbab ini</li>
    <li>Kerangka: Adam dan SGD adalah pengoptimal pelatihan jaringan; dimensi hitung terkait: LSTM dan GRU menangani data berurutan</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: jaringan saraf (perceptron, sigmoid, ReLU dipahami mengikuti pakem kelompok Deep Learning dan Jaringan Saraf — Adam dan SGD adalah pengoptimal pelatihan jaringan. Pembaca dikenalkan pada kosakata pokoknya — jaringan saraf (perceptron; sigmoid; reLU — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di studi kasus: jaringan saraf (perceptron, sigmoid, ReLU pada sistem nyata, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada jaringan saraf (perceptron, sigmoid, ReLU bertumpu pada pakem kelompok ini: LSTM dan GRU menangani data berurutan. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal jaringan saraf (perceptron, sigmoid, ReLU dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi studi kasus: jaringan saraf (perceptron, sigmoid, ReLU pada sistem nyata diambil kasus yang memuat jaringan saraf (perceptron, lalu jaringan saraf (perceptron, sigmoid, ReLU dikerjakan mengikuti pakem bobot bersama CNN memangkas jumlah parameter sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data jaringan saraf (perceptron dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga jaringan saraf (perceptron, sigmoid, ReLU harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam studi kasus: jaringan saraf (perceptron, sigmoid, ReLU pada sistem nyata. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan jaringan saraf (perceptron, sigmoid, ReLU") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan jaringan saraf (perceptron, sigmoid, ReLU" sebagai bekal masuk; tanpa bekal itu, jaringan saraf (perceptron, sigmoid, ReLU kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal studi kasus: jaringan saraf (perceptron, sigmoid, ReLU pada sistem nyata untuk dipakai pada bab berikutnya, "Perbandingan pendekatan dalam memahami jaringan saraf (perceptron, sigmoid, ReLU". Dalam susunan cabang Kecerdasan Artifisial dan Pembelajaran Mesin, subbab ini menempati simpul yang menghubungkan studi kasus: jaringan saraf (perceptron, sigmoid, ReLU pada sistem nyata dengan pakem aturan rantai menggerakkan backpropagation; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 19: Perbandingan pendekatan dalam memahami jaringan saraf (perceptron, sigmoid, ReLU</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Jaringan Saraf: Perceptron hingga Backpropagation" (Bidang Ilmu Komputer, cabang Kecerdasan Artifisial dan Pembelajaran Mesin, kelompok Deep Learning dan Jaringan Saraf). Isi bab bergerak melalui pengertian jaringan saraf (perceptron, sigmoid, ReLU dan kedudukannya dalam bab ini; Mekanisme jaringan saraf (perceptron, sigmoid, ReLU langkah demi langkah; Penerapan jaringan saraf (perceptron, sigmoid, ReLU pada kasus nyata; Batas keabsahan dan kegagalan model jaringan saraf (perceptron, sigmoid, ReLU. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan perbandingan pendekatan dalam memahami jaringan saraf (perceptron, sigmoid, ReLU sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian jaringan saraf (perceptron, sigmoid, ReLU dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan jaringan saraf (perceptron, sigmoid, ReLU secara tepat dalam rangkaian perbandingan pendekatan dalam memahami jaringan saraf (perceptron, sigmoid, ReLU. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai jaringan saraf (perceptron — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian jaringan saraf (perceptron dalam perbandingan pendekatan dalam memahami jaringan saraf (perceptron, sigmoid, ReLU</li>
    <li>Pokok sigmoid pada subbab ini</li>
    <li>Pokok reLU pada subbab ini</li>
    <li>Kerangka: aturan rantai menggerakkan backpropagation; dimensi hitung terkait: dropout dan normalisasi batch menahan overfitting</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti jaringan saraf (perceptron, sigmoid, ReLU sebagaimana dirumuskan pakem kelompok Deep Learning dan Jaringan Saraf: Adam dan SGD adalah pengoptimal pelatihan jaringan. Unsur istilah yang menyusunnya (jaringan saraf (perceptron; sigmoid; reLU) diurai lebih dulu, sebab kekeliruan pada perbandingan pendekatan dalam memahami jaringan saraf (perceptron, sigmoid, ReLU umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur jaringan saraf (perceptron, sigmoid, ReLU diringkas oleh pakem kelompok berikut: fitur dipelajari hierarkis dari garis sampai objek. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi jaringan saraf (perceptron, sigmoid, ReLU pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus jaringan saraf (perceptron dari awal sampai akhir: rumusan soal, penerapan pakem LSTM dan GRU menangani data berurutan pada jaringan saraf (perceptron, sigmoid, ReLU, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data jaringan saraf (perceptron yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang jaringan saraf (perceptron, sigmoid, ReLU dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam perbandingan pendekatan dalam memahami jaringan saraf (perceptron, sigmoid, ReLU. Ruang subbab berikutnya ("Mekanisme jaringan saraf (perceptron, sigmoid, ReLU langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, jaringan saraf (perceptron, sigmoid, ReLU meletakkan bekal bagi seluruh rangkaian perbandingan pendekatan dalam memahami jaringan saraf (perceptron, sigmoid, ReLU. Ke depan, hasilnya diteruskan ke "Mekanisme jaringan saraf (perceptron, sigmoid, ReLU langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kecerdasan Artifisial dan Pembelajaran Mesin ditopang oleh pakem bobot bersama CNN memangkas jumlah parameter; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil jaringan saraf (perceptron, sigmoid, ReLU sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>B. Mekanisme jaringan saraf (perceptron, sigmoid, ReLU langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan jaringan saraf (perceptron, sigmoid, ReLU secara tepat dalam rangkaian perbandingan pendekatan dalam memahami jaringan saraf (perceptron, sigmoid, ReLU. Pada akhir subbab, pembaca sanggup membedakan jaringan saraf (perceptron dari sigmoid dan memilih pendekatan yang tepat untuk masing-masing di dalam perbandingan pendekatan dalam memahami jaringan saraf (perceptron, sigmoid, ReLU.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme jaringan saraf (perceptron dalam perbandingan pendekatan dalam memahami jaringan saraf (perceptron, sigmoid, ReLU</li>
    <li>Pokok sigmoid pada subbab ini</li>
    <li>Pokok reLU langkah demi langkah pada subbab ini</li>
    <li>Kerangka: Adam dan SGD adalah pengoptimal pelatihan jaringan; kerangka kerja terkait: LSTM dan GRU menangani data berurutan</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: jaringan saraf (perceptron, sigmoid, ReLU dipahami mengikuti pakem kelompok Deep Learning dan Jaringan Saraf — Adam dan SGD adalah pengoptimal pelatihan jaringan. Unsur istilah yang menyusunnya (jaringan saraf (perceptron; sigmoid; reLU) diurai lebih dulu, sebab kekeliruan pada perbandingan pendekatan dalam memahami jaringan saraf (perceptron, sigmoid, ReLU umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada jaringan saraf (perceptron, sigmoid, ReLU bertumpu pada pakem kelompok ini: fitur dipelajari hierarkis dari garis sampai objek. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal jaringan saraf (perceptron, sigmoid, ReLU dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi perbandingan pendekatan dalam memahami jaringan saraf (perceptron, sigmoid, ReLU diambil kasus yang memuat jaringan saraf (perceptron, lalu jaringan saraf (perceptron, sigmoid, ReLU dikerjakan mengikuti pakem aturan rantai menggerakkan backpropagation sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data jaringan saraf (perceptron dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga jaringan saraf (perceptron, sigmoid, ReLU harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini perbandingan pendekatan dalam memahami jaringan saraf (perceptron, sigmoid, ReLU dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pengertian jaringan saraf (perceptron, sigmoid, ReLU dan kedudukannya dalam bab ini") dan subbab berikutnya ("Penerapan jaringan saraf (perceptron, sigmoid, ReLU pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian jaringan saraf (perceptron, sigmoid, ReLU dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, jaringan saraf (perceptron, sigmoid, ReLU kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan jaringan saraf (perceptron, sigmoid, ReLU pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kecerdasan Artifisial dan Pembelajaran Mesin, subbab ini menempati simpul yang menghubungkan perbandingan pendekatan dalam memahami jaringan saraf (perceptron, sigmoid, ReLU dengan pakem bobot bersama CNN memangkas jumlah parameter; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada jaringan saraf (perceptron, sigmoid, ReLU, kekeliruan khas pembaca adalah tertukar antara jaringan saraf (perceptron dan sigmoid, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>C. Penerapan jaringan saraf (perceptron, sigmoid, ReLU pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan jaringan saraf (perceptron, sigmoid, ReLU secara tepat dalam rangkaian perbandingan pendekatan dalam memahami jaringan saraf (perceptron, sigmoid, ReLU. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil jaringan saraf (perceptron dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan jaringan saraf (perceptron dalam perbandingan pendekatan dalam memahami jaringan saraf (perceptron, sigmoid, ReLU</li>
    <li>Pokok sigmoid pada subbab ini</li>
    <li>Pokok reLU pada kasus nyata pada subbab ini</li>
    <li>Kerangka: Adam dan SGD adalah pengoptimal pelatihan jaringan; dimensi hitung terkait: LSTM dan GRU menangani data berurutan</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: jaringan saraf (perceptron, sigmoid, ReLU dipahami mengikuti pakem kelompok Deep Learning dan Jaringan Saraf — Adam dan SGD adalah pengoptimal pelatihan jaringan. Istilah penyusunnya — jaringan saraf (perceptron; sigmoid; reLU — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam perbandingan pendekatan dalam memahami jaringan saraf (perceptron, sigmoid, ReLU. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada jaringan saraf (perceptron, sigmoid, ReLU bertumpu pada pakem kelompok ini: fitur dipelajari hierarkis dari garis sampai objek. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal jaringan saraf (perceptron, sigmoid, ReLU dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi perbandingan pendekatan dalam memahami jaringan saraf (perceptron, sigmoid, ReLU diambil kasus yang memuat jaringan saraf (perceptron, lalu jaringan saraf (perceptron, sigmoid, ReLU dikerjakan mengikuti pakem aturan rantai menggerakkan backpropagation sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data jaringan saraf (perceptron dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga jaringan saraf (perceptron, sigmoid, ReLU harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam perbandingan pendekatan dalam memahami jaringan saraf (perceptron, sigmoid, ReLU. Ruang subbab sebelumnya ("Mekanisme jaringan saraf (perceptron, sigmoid, ReLU langkah demi langkah") dan subbab berikutnya ("Batas keabsahan dan kegagalan model jaringan saraf (perceptron, sigmoid, ReLU") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme jaringan saraf (perceptron, sigmoid, ReLU langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, jaringan saraf (perceptron, sigmoid, ReLU kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model jaringan saraf (perceptron, sigmoid, ReLU", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kecerdasan Artifisial dan Pembelajaran Mesin, subbab ini menempati simpul yang menghubungkan perbandingan pendekatan dalam memahami jaringan saraf (perceptron, sigmoid, ReLU dengan pakem LSTM dan GRU menangani data berurutan; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada jaringan saraf (perceptron, sigmoid, ReLU, kekeliruan khas pembaca adalah tertukar antara jaringan saraf (perceptron dan sigmoid, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>D. Batas keabsahan dan kegagalan model jaringan saraf (perceptron, sigmoid, ReLU</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan jaringan saraf (perceptron, sigmoid, ReLU secara tepat dalam rangkaian perbandingan pendekatan dalam memahami jaringan saraf (perceptron, sigmoid, ReLU. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok jaringan saraf (perceptron tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam perbandingan pendekatan dalam memahami jaringan saraf (perceptron, sigmoid, ReLU</li>
    <li>Pokok kegagalan model jaringan saraf (perceptron pada subbab ini</li>
    <li>Pokok sigmoid pada subbab ini</li>
    <li>Kerangka: Adam dan SGD adalah pengoptimal pelatihan jaringan; kerangka kerja terkait: LSTM dan GRU menangani data berurutan</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah jaringan saraf (perceptron, sigmoid, ReLU, dibaca persis dalam pakem kelompok Deep Learning dan Jaringan Saraf: Adam dan SGD adalah pengoptimal pelatihan jaringan. Pembaca dikenalkan pada kosakata pokoknya — jaringan saraf (perceptron; sigmoid; reLU — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di perbandingan pendekatan dalam memahami jaringan saraf (perceptron, sigmoid, ReLU, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: dropout dan normalisasi batch menahan overfitting. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks jaringan saraf (perceptron, sigmoid, ReLU.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada jaringan saraf (perceptron, sigmoid, ReLU, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang perbandingan pendekatan dalam memahami jaringan saraf (perceptron, sigmoid, ReLU yang memuat jaringan saraf (perceptron: diketahui dan ditanyakan ditulis lebih dulu, pakem bobot bersama CNN memangkas jumlah parameter diterapkan pada jaringan saraf (perceptron, sigmoid, ReLU baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada jaringan saraf (perceptron diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada jaringan saraf (perceptron, sigmoid, ReLU, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam perbandingan pendekatan dalam memahami jaringan saraf (perceptron, sigmoid, ReLU. Ruang subbab sebelumnya ("Penerapan jaringan saraf (perceptron, sigmoid, ReLU pada kasus nyata") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam jaringan saraf (perceptron, sigmoid, ReLU") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan jaringan saraf (perceptron, sigmoid, ReLU pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, jaringan saraf (perceptron, sigmoid, ReLU kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam jaringan saraf (perceptron, sigmoid, ReLU", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kecerdasan Artifisial dan Pembelajaran Mesin, pokok ini bertumpu pada pakem LSTM dan GRU menangani data berurutan dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>E. Perbandingan dengan pendekatan lain dalam jaringan saraf (perceptron, sigmoid, ReLU</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan jaringan saraf (perceptron, sigmoid, ReLU secara tepat dalam rangkaian perbandingan pendekatan dalam memahami jaringan saraf (perceptron, sigmoid, ReLU. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok jaringan saraf (perceptron tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam jaringan saraf (perceptron dalam perbandingan pendekatan dalam memahami jaringan saraf (perceptron, sigmoid, ReLU</li>
    <li>Pokok sigmoid pada subbab ini</li>
    <li>Pokok reLU pada subbab ini</li>
    <li>Kerangka: LSTM dan GRU menangani data berurutan; kerangka kerja terkait: dropout dan normalisasi batch menahan overfitting</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: jaringan saraf (perceptron, sigmoid, ReLU dipahami mengikuti pakem kelompok Deep Learning dan Jaringan Saraf — Adam dan SGD adalah pengoptimal pelatihan jaringan. Istilah penyusunnya — jaringan saraf (perceptron; sigmoid; reLU — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam perbandingan pendekatan dalam memahami jaringan saraf (perceptron, sigmoid, ReLU. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada jaringan saraf (perceptron, sigmoid, ReLU bertumpu pada pakem kelompok ini: LSTM dan GRU menangani data berurutan. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal jaringan saraf (perceptron, sigmoid, ReLU dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi perbandingan pendekatan dalam memahami jaringan saraf (perceptron, sigmoid, ReLU diambil kasus yang memuat jaringan saraf (perceptron, lalu jaringan saraf (perceptron, sigmoid, ReLU dikerjakan mengikuti pakem bobot bersama CNN memangkas jumlah parameter sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data jaringan saraf (perceptron dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga jaringan saraf (perceptron, sigmoid, ReLU harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam perbandingan pendekatan dalam memahami jaringan saraf (perceptron, sigmoid, ReLU. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model jaringan saraf (perceptron, sigmoid, ReLU") dan subbab berikutnya ("Sintesis sementara mengenai jaringan saraf (perceptron, sigmoid, ReLU") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model jaringan saraf (perceptron, sigmoid, ReLU" sebagai bekal masuk; tanpa bekal itu, jaringan saraf (perceptron, sigmoid, ReLU kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai jaringan saraf (perceptron, sigmoid, ReLU", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kecerdasan Artifisial dan Pembelajaran Mesin, subbab ini menempati simpul yang menghubungkan perbandingan pendekatan dalam memahami jaringan saraf (perceptron, sigmoid, ReLU dengan pakem aturan rantai menggerakkan backpropagation; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>F. Sintesis sementara mengenai jaringan saraf (perceptron, sigmoid, ReLU</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan jaringan saraf (perceptron, sigmoid, ReLU secara tepat dalam rangkaian perbandingan pendekatan dalam memahami jaringan saraf (perceptron, sigmoid, ReLU. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok jaringan saraf (perceptron tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai jaringan saraf (perceptron dalam perbandingan pendekatan dalam memahami jaringan saraf (perceptron, sigmoid, ReLU</li>
    <li>Pokok sigmoid pada subbab ini</li>
    <li>Pokok reLU pada subbab ini</li>
    <li>Kerangka: LSTM dan GRU menangani data berurutan; dimensi hitung terkait: bobot bersama CNN memangkas jumlah parameter</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah jaringan saraf (perceptron, sigmoid, ReLU, dibaca persis dalam pakem kelompok Deep Learning dan Jaringan Saraf: Adam dan SGD adalah pengoptimal pelatihan jaringan. Istilah penyusunnya — jaringan saraf (perceptron; sigmoid; reLU — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam perbandingan pendekatan dalam memahami jaringan saraf (perceptron, sigmoid, ReLU. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: bobot bersama CNN memangkas jumlah parameter. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks jaringan saraf (perceptron, sigmoid, ReLU.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada jaringan saraf (perceptron, sigmoid, ReLU, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang perbandingan pendekatan dalam memahami jaringan saraf (perceptron, sigmoid, ReLU yang memuat jaringan saraf (perceptron: diketahui dan ditanyakan ditulis lebih dulu, pakem LSTM dan GRU menangani data berurutan diterapkan pada jaringan saraf (perceptron, sigmoid, ReLU baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada jaringan saraf (perceptron diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada jaringan saraf (perceptron, sigmoid, ReLU, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam perbandingan pendekatan dalam memahami jaringan saraf (perceptron, sigmoid, ReLU. Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam jaringan saraf (perceptron, sigmoid, ReLU") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Perbandingan dengan pendekatan lain dalam jaringan saraf (perceptron, sigmoid, ReLU" sebagai bekal masuk; tanpa bekal itu, jaringan saraf (perceptron, sigmoid, ReLU kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal perbandingan pendekatan dalam memahami jaringan saraf (perceptron, sigmoid, ReLU untuk dipakai pada bab berikutnya, "Contoh penerapan gagasan aplikasi (klasifikasi, regresi)". Pada peta cabang Kecerdasan Artifisial dan Pembelajaran Mesin, pokok ini bertumpu pada pakem dropout dan normalisasi batch menahan overfitting dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 20: Contoh penerapan gagasan aplikasi (klasifikasi, regresi)</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Jaringan Saraf: Perceptron hingga Backpropagation" (Bidang Ilmu Komputer, cabang Kecerdasan Artifisial dan Pembelajaran Mesin, kelompok Deep Learning dan Jaringan Saraf). Isi bab bergerak melalui pengertian aplikasi (klasifikasi, regresi) dan kedudukannya dalam bab ini; Mekanisme aplikasi (klasifikasi, regresi) langkah demi langkah; Penerapan aplikasi (klasifikasi, regresi) pada kasus nyata; Batas keabsahan dan kegagalan model aplikasi (klasifikasi, regresi). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan contoh penerapan gagasan aplikasi (klasifikasi, regresi) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian aplikasi (klasifikasi, regresi) dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (klasifikasi, regresi) secara tepat dalam rangkaian contoh penerapan gagasan aplikasi (klasifikasi, regresi). Pada akhir subbab, pembaca sanggup membedakan aplikasi (klasifikasi dari regresi) dan memilih pendekatan yang tepat untuk masing-masing di dalam contoh penerapan gagasan aplikasi (klasifikasi, regresi).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian aplikasi (klasifikasi dalam contoh penerapan gagasan aplikasi (klasifikasi, regresi)</li>
    <li>Pokok regresi) pada subbab ini</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: LSTM dan GRU menangani data berurutan; kerangka kerja terkait: aturan rantai menggerakkan backpropagation</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi (klasifikasi, regresi), dibaca persis dalam pakem kelompok Deep Learning dan Jaringan Saraf: LSTM dan GRU menangani data berurutan. Pembaca dikenalkan pada kosakata pokoknya — aplikasi (klasifikasi; regresi) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di contoh penerapan gagasan aplikasi (klasifikasi, regresi), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: dropout dan normalisasi batch menahan overfitting. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi (klasifikasi, regresi).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi (klasifikasi, regresi), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang contoh penerapan gagasan aplikasi (klasifikasi, regresi) yang memuat aplikasi (klasifikasi: diketahui dan ditanyakan ditulis lebih dulu, pakem aturan rantai menggerakkan backpropagation diterapkan pada aplikasi (klasifikasi, regresi) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi (klasifikasi diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi (klasifikasi, regresi), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini contoh penerapan gagasan aplikasi (klasifikasi, regresi) dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Mekanisme aplikasi (klasifikasi, regresi) langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, aplikasi (klasifikasi, regresi) meletakkan bekal bagi seluruh rangkaian contoh penerapan gagasan aplikasi (klasifikasi, regresi). Ke depan, hasilnya diteruskan ke "Mekanisme aplikasi (klasifikasi, regresi) langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kecerdasan Artifisial dan Pembelajaran Mesin, pokok ini bertumpu pada pakem Adam dan SGD adalah pengoptimal pelatihan jaringan dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>B. Mekanisme aplikasi (klasifikasi, regresi) langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (klasifikasi, regresi) secara tepat dalam rangkaian contoh penerapan gagasan aplikasi (klasifikasi, regresi). Pada akhir subbab, pembaca sanggup membedakan aplikasi (klasifikasi dari regresi) dan memilih pendekatan yang tepat untuk masing-masing di dalam contoh penerapan gagasan aplikasi (klasifikasi, regresi).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme aplikasi (klasifikasi dalam contoh penerapan gagasan aplikasi (klasifikasi, regresi)</li>
    <li>Pokok regresi) langkah demi langkah pada subbab ini</li>
    <li>Kerangka: bobot bersama CNN memangkas jumlah parameter; kerangka kerja terkait: Adam dan SGD adalah pengoptimal pelatihan jaringan</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aplikasi (klasifikasi, regresi) sebagaimana dirumuskan pakem kelompok Deep Learning dan Jaringan Saraf: Adam dan SGD adalah pengoptimal pelatihan jaringan. Istilah penyusunnya — aplikasi (klasifikasi; regresi) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam contoh penerapan gagasan aplikasi (klasifikasi, regresi). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aplikasi (klasifikasi, regresi) diringkas oleh pakem kelompok berikut: aturan rantai menggerakkan backpropagation. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aplikasi (klasifikasi, regresi) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aplikasi (klasifikasi dari awal sampai akhir: rumusan soal, penerapan pakem LSTM dan GRU menangani data berurutan pada aplikasi (klasifikasi, regresi), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aplikasi (klasifikasi yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aplikasi (klasifikasi, regresi) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam contoh penerapan gagasan aplikasi (klasifikasi, regresi). Ruang subbab sebelumnya ("Pengertian aplikasi (klasifikasi, regresi) dan kedudukannya dalam bab ini") dan subbab berikutnya ("Penerapan aplikasi (klasifikasi, regresi) pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian aplikasi (klasifikasi, regresi) dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, aplikasi (klasifikasi, regresi) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan aplikasi (klasifikasi, regresi) pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kecerdasan Artifisial dan Pembelajaran Mesin ditopang oleh pakem dropout dan normalisasi batch menahan overfitting; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aplikasi (klasifikasi, regresi) sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada aplikasi (klasifikasi, regresi) rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam contoh penerapan gagasan aplikasi (klasifikasi, regresi). Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem aturan rantai menggerakkan backpropagation, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>C. Penerapan aplikasi (klasifikasi, regresi) pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (klasifikasi, regresi) secara tepat dalam rangkaian contoh penerapan gagasan aplikasi (klasifikasi, regresi). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil aplikasi (klasifikasi dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan aplikasi (klasifikasi dalam contoh penerapan gagasan aplikasi (klasifikasi, regresi)</li>
    <li>Pokok regresi) pada kasus nyata pada subbab ini</li>
    <li>Kerangka: fitur dipelajari hierarkis dari garis sampai objek; kerangka kerja terkait: aturan rantai menggerakkan backpropagation</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi (klasifikasi, regresi) dipahami mengikuti pakem kelompok Deep Learning dan Jaringan Saraf — fitur dipelajari hierarkis dari garis sampai objek. Unsur istilah yang menyusunnya (aplikasi (klasifikasi; regresi)) diurai lebih dulu, sebab kekeliruan pada contoh penerapan gagasan aplikasi (klasifikasi, regresi) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi (klasifikasi, regresi) bertumpu pada pakem kelompok ini: bobot bersama CNN memangkas jumlah parameter. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi (klasifikasi, regresi) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi contoh penerapan gagasan aplikasi (klasifikasi, regresi) diambil kasus yang memuat aplikasi (klasifikasi, lalu aplikasi (klasifikasi, regresi) dikerjakan mengikuti pakem LSTM dan GRU menangani data berurutan sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi (klasifikasi dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi (klasifikasi, regresi) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam contoh penerapan gagasan aplikasi (klasifikasi, regresi). Ruang subbab sebelumnya ("Mekanisme aplikasi (klasifikasi, regresi) langkah demi langkah") dan subbab berikutnya ("Batas keabsahan dan kegagalan model aplikasi (klasifikasi, regresi)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme aplikasi (klasifikasi, regresi) langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, aplikasi (klasifikasi, regresi) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model aplikasi (klasifikasi, regresi)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kecerdasan Artifisial dan Pembelajaran Mesin, subbab ini menempati simpul yang menghubungkan contoh penerapan gagasan aplikasi (klasifikasi, regresi) dengan pakem Adam dan SGD adalah pengoptimal pelatihan jaringan; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada aplikasi (klasifikasi, regresi), kekeliruan khas pembaca adalah tertukar antara aplikasi (klasifikasi dan regresi), serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>D. Batas keabsahan dan kegagalan model aplikasi (klasifikasi, regresi)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (klasifikasi, regresi) secara tepat dalam rangkaian contoh penerapan gagasan aplikasi (klasifikasi, regresi). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai aplikasi (klasifikasi — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam contoh penerapan gagasan aplikasi (klasifikasi, regresi)</li>
    <li>Pokok kegagalan model aplikasi (klasifikasi pada subbab ini</li>
    <li>Pokok regresi) pada subbab ini</li>
    <li>Kerangka: Adam dan SGD adalah pengoptimal pelatihan jaringan; kerangka kerja terkait: dropout dan normalisasi batch menahan overfitting</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi (klasifikasi, regresi) dipahami mengikuti pakem kelompok Deep Learning dan Jaringan Saraf — LSTM dan GRU menangani data berurutan. Istilah penyusunnya — aplikasi (klasifikasi; regresi) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam contoh penerapan gagasan aplikasi (klasifikasi, regresi). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi (klasifikasi, regresi) bertumpu pada pakem kelompok ini: dropout dan normalisasi batch menahan overfitting. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi (klasifikasi, regresi) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi contoh penerapan gagasan aplikasi (klasifikasi, regresi) diambil kasus yang memuat aplikasi (klasifikasi, lalu aplikasi (klasifikasi, regresi) dikerjakan mengikuti pakem bobot bersama CNN memangkas jumlah parameter sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi (klasifikasi dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi (klasifikasi, regresi) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini contoh penerapan gagasan aplikasi (klasifikasi, regresi) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Penerapan aplikasi (klasifikasi, regresi) pada kasus nyata") dan subbab berikutnya ("Pertanyaan terbuka terkait aplikasi (klasifikasi, regresi)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan aplikasi (klasifikasi, regresi) pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, aplikasi (klasifikasi, regresi) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait aplikasi (klasifikasi, regresi)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kecerdasan Artifisial dan Pembelajaran Mesin, subbab ini menempati simpul yang menghubungkan contoh penerapan gagasan aplikasi (klasifikasi, regresi) dengan pakem aturan rantai menggerakkan backpropagation; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>E. Pertanyaan terbuka terkait aplikasi (klasifikasi, regresi)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (klasifikasi, regresi) secara tepat dalam rangkaian contoh penerapan gagasan aplikasi (klasifikasi, regresi). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai aplikasi (klasifikasi — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait aplikasi (klasifikasi dalam contoh penerapan gagasan aplikasi (klasifikasi, regresi)</li>
    <li>Pokok regresi) pada subbab ini</li>
    <li>Kerangka: LSTM dan GRU menangani data berurutan; kerangka kerja terkait: aturan rantai menggerakkan backpropagation</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aplikasi (klasifikasi, regresi) sebagaimana dirumuskan pakem kelompok Deep Learning dan Jaringan Saraf: dropout dan normalisasi batch menahan overfitting. Pembaca dikenalkan pada kosakata pokoknya — aplikasi (klasifikasi; regresi) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di contoh penerapan gagasan aplikasi (klasifikasi, regresi), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aplikasi (klasifikasi, regresi) diringkas oleh pakem kelompok berikut: Adam dan SGD adalah pengoptimal pelatihan jaringan. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aplikasi (klasifikasi, regresi) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aplikasi (klasifikasi dari awal sampai akhir: rumusan soal, penerapan pakem LSTM dan GRU menangani data berurutan pada aplikasi (klasifikasi, regresi), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aplikasi (klasifikasi yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aplikasi (klasifikasi, regresi) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam contoh penerapan gagasan aplikasi (klasifikasi, regresi). Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model aplikasi (klasifikasi, regresi)") dan subbab berikutnya ("Sejarah singkat pemahaman tentang aplikasi (klasifikasi, regresi)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model aplikasi (klasifikasi, regresi)" sebagai bekal masuk; tanpa bekal itu, aplikasi (klasifikasi, regresi) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang aplikasi (klasifikasi, regresi)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kecerdasan Artifisial dan Pembelajaran Mesin ditopang oleh pakem aturan rantai menggerakkan backpropagation; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aplikasi (klasifikasi, regresi) sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>F. Sejarah singkat pemahaman tentang aplikasi (klasifikasi, regresi)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (klasifikasi, regresi) secara tepat dalam rangkaian contoh penerapan gagasan aplikasi (klasifikasi, regresi). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok aplikasi (klasifikasi tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang aplikasi (klasifikasi dalam contoh penerapan gagasan aplikasi (klasifikasi, regresi)</li>
    <li>Pokok regresi) pada subbab ini</li>
    <li>Kerangka: dropout dan normalisasi batch menahan overfitting; dimensi hitung terkait: LSTM dan GRU menangani data berurutan</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi (klasifikasi, regresi) dipahami mengikuti pakem kelompok Deep Learning dan Jaringan Saraf — LSTM dan GRU menangani data berurutan. Istilah penyusunnya — aplikasi (klasifikasi; regresi) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam contoh penerapan gagasan aplikasi (klasifikasi, regresi). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi (klasifikasi, regresi) bertumpu pada pakem kelompok ini: dropout dan normalisasi batch menahan overfitting. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi (klasifikasi, regresi) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi contoh penerapan gagasan aplikasi (klasifikasi, regresi) diambil kasus yang memuat aplikasi (klasifikasi, lalu aplikasi (klasifikasi, regresi) dikerjakan mengikuti pakem Adam dan SGD adalah pengoptimal pelatihan jaringan sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi (klasifikasi dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi (klasifikasi, regresi) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam contoh penerapan gagasan aplikasi (klasifikasi, regresi). Ruang subbab sebelumnya ("Pertanyaan terbuka terkait aplikasi (klasifikasi, regresi)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait aplikasi (klasifikasi, regresi)" sebagai bekal masuk; tanpa bekal itu, aplikasi (klasifikasi, regresi) kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal contoh penerapan gagasan aplikasi (klasifikasi, regresi) untuk dipakai pada bab berikutnya, "Batas keabsahan uraian tentang forward/backward". Dalam susunan cabang Kecerdasan Artifisial dan Pembelajaran Mesin, subbab ini menempati simpul yang menghubungkan contoh penerapan gagasan aplikasi (klasifikasi, regresi) dengan pakem bobot bersama CNN memangkas jumlah parameter; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 21: Batas keabsahan uraian tentang forward/backward</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Jaringan Saraf: Perceptron hingga Backpropagation" (Bidang Ilmu Komputer, cabang Kecerdasan Artifisial dan Pembelajaran Mesin, kelompok Deep Learning dan Jaringan Saraf). Isi bab bergerak melalui pengertian forward/backward dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar forward/backward; Pertanyaan terbuka terkait forward/backward; Sejarah singkat pemahaman tentang forward/backward. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan batas keabsahan uraian tentang forward/backward sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian forward/backward dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan forward/backward secara tepat dalam rangkaian batas keabsahan uraian tentang forward/backward. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok forward/backward tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian forward/backward dalam batas keabsahan uraian tentang forward/backward</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: fitur dipelajari hierarkis dari garis sampai objek; kerangka kerja terkait: dropout dan normalisasi batch menahan overfitting</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti forward/backward sebagaimana dirumuskan pakem kelompok Deep Learning dan Jaringan Saraf: aturan rantai menggerakkan backpropagation. Unsur istilah yang menyusunnya (forward/backward) diurai lebih dulu, sebab kekeliruan pada batas keabsahan uraian tentang forward/backward umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur forward/backward diringkas oleh pakem kelompok berikut: LSTM dan GRU menangani data berurutan. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi forward/backward pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus forward/backward dari awal sampai akhir: rumusan soal, penerapan pakem Adam dan SGD adalah pengoptimal pelatihan jaringan pada forward/backward, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data forward/backward yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang forward/backward dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam batas keabsahan uraian tentang forward/backward. Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar forward/backward") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, forward/backward meletakkan bekal bagi seluruh rangkaian batas keabsahan uraian tentang forward/backward. Ke depan, hasilnya diteruskan ke "Besaran penentu dan hubungan dasar forward/backward", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kecerdasan Artifisial dan Pembelajaran Mesin ditopang oleh pakem bobot bersama CNN memangkas jumlah parameter; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil forward/backward sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar forward/backward</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan forward/backward secara tepat dalam rangkaian batas keabsahan uraian tentang forward/backward. Pada akhir subbab, pembaca sanggup membedakan forward/backward dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam batas keabsahan uraian tentang forward/backward.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam batas keabsahan uraian tentang forward/backward</li>
    <li>Pokok hubungan dasar forward/backward pada subbab ini</li>
    <li>Kerangka: LSTM dan GRU menangani data berurutan; dimensi hitung terkait: aturan rantai menggerakkan backpropagation</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti forward/backward sebagaimana dirumuskan pakem kelompok Deep Learning dan Jaringan Saraf: LSTM dan GRU menangani data berurutan. Pembaca dikenalkan pada kosakata pokoknya — forward/backward — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di batas keabsahan uraian tentang forward/backward, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur forward/backward diringkas oleh pakem kelompok berikut: fitur dipelajari hierarkis dari garis sampai objek. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi forward/backward pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus forward/backward dari awal sampai akhir: rumusan soal, penerapan pakem aturan rantai menggerakkan backpropagation pada forward/backward, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data forward/backward yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang forward/backward dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam batas keabsahan uraian tentang forward/backward. Ruang subbab sebelumnya ("Pengertian forward/backward dan kedudukannya dalam bab ini") dan subbab berikutnya ("Pertanyaan terbuka terkait forward/backward") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian forward/backward dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, forward/backward kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait forward/backward", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kecerdasan Artifisial dan Pembelajaran Mesin ditopang oleh pakem dropout dan normalisasi batch menahan overfitting; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil forward/backward sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada forward/backward rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam batas keabsahan uraian tentang forward/backward. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem fitur dipelajari hierarkis dari garis sampai objek, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>C. Pertanyaan terbuka terkait forward/backward</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan forward/backward secara tepat dalam rangkaian batas keabsahan uraian tentang forward/backward. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai forward/backward — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait forward/backward dalam batas keabsahan uraian tentang forward/backward</li>
    <li>Kerangka: aturan rantai menggerakkan backpropagation; dimensi hitung terkait: fitur dipelajari hierarkis dari garis sampai objek</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: forward/backward dipahami mengikuti pakem kelompok Deep Learning dan Jaringan Saraf — bobot bersama CNN memangkas jumlah parameter. Istilah penyusunnya — forward/backward — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam batas keabsahan uraian tentang forward/backward. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada forward/backward bertumpu pada pakem kelompok ini: dropout dan normalisasi batch menahan overfitting. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal forward/backward dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi batas keabsahan uraian tentang forward/backward diambil kasus yang memuat forward/backward, lalu forward/backward dikerjakan mengikuti pakem fitur dipelajari hierarkis dari garis sampai objek sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data forward/backward dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga forward/backward harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam batas keabsahan uraian tentang forward/backward. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar forward/backward") dan subbab berikutnya ("Sejarah singkat pemahaman tentang forward/backward") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar forward/backward" sebagai bekal masuk; tanpa bekal itu, forward/backward kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang forward/backward", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kecerdasan Artifisial dan Pembelajaran Mesin, subbab ini menempati simpul yang menghubungkan batas keabsahan uraian tentang forward/backward dengan pakem aturan rantai menggerakkan backpropagation; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>D. Sejarah singkat pemahaman tentang forward/backward</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan forward/backward secara tepat dalam rangkaian batas keabsahan uraian tentang forward/backward. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok forward/backward tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang forward/backward dalam batas keabsahan uraian tentang forward/backward</li>
    <li>Kerangka: dropout dan normalisasi batch menahan overfitting; dimensi hitung terkait: bobot bersama CNN memangkas jumlah parameter</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: forward/backward dipahami mengikuti pakem kelompok Deep Learning dan Jaringan Saraf — fitur dipelajari hierarkis dari garis sampai objek. Istilah penyusunnya — forward/backward — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam batas keabsahan uraian tentang forward/backward. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada forward/backward bertumpu pada pakem kelompok ini: bobot bersama CNN memangkas jumlah parameter. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal forward/backward dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi batas keabsahan uraian tentang forward/backward diambil kasus yang memuat forward/backward, lalu forward/backward dikerjakan mengikuti pakem dropout dan normalisasi batch menahan overfitting sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data forward/backward dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga forward/backward harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam batas keabsahan uraian tentang forward/backward. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait forward/backward") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam forward/backward") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait forward/backward" sebagai bekal masuk; tanpa bekal itu, forward/backward kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam forward/backward", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kecerdasan Artifisial dan Pembelajaran Mesin, subbab ini menempati simpul yang menghubungkan batas keabsahan uraian tentang forward/backward dengan pakem LSTM dan GRU menangani data berurutan; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>E. Perbandingan dengan pendekatan lain dalam forward/backward</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan forward/backward secara tepat dalam rangkaian batas keabsahan uraian tentang forward/backward. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok forward/backward tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam forward/backward dalam batas keabsahan uraian tentang forward/backward</li>
    <li>Kerangka: LSTM dan GRU menangani data berurutan; kerangka kerja terkait: aturan rantai menggerakkan backpropagation</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah forward/backward, dibaca persis dalam pakem kelompok Deep Learning dan Jaringan Saraf: bobot bersama CNN memangkas jumlah parameter. Istilah penyusunnya — forward/backward — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam batas keabsahan uraian tentang forward/backward. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: aturan rantai menggerakkan backpropagation. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks forward/backward.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada forward/backward, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang batas keabsahan uraian tentang forward/backward yang memuat forward/backward: diketahui dan ditanyakan ditulis lebih dulu, pakem dropout dan normalisasi batch menahan overfitting diterapkan pada forward/backward baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada forward/backward diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada forward/backward, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini batas keabsahan uraian tentang forward/backward dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang forward/backward") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang forward/backward" sebagai bekal masuk; tanpa bekal itu, forward/backward kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal batas keabsahan uraian tentang forward/backward untuk dipakai pada bab berikutnya, "Batas keabsahan uraian tentang aplikasi (klasifikasi, regresi)". Pada peta cabang Kecerdasan Artifisial dan Pembelajaran Mesin, pokok ini bertumpu pada pakem Adam dan SGD adalah pengoptimal pelatihan jaringan dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 22: Batas keabsahan uraian tentang aplikasi (klasifikasi, regresi)</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Jaringan Saraf: Perceptron hingga Backpropagation" (Bidang Ilmu Komputer, cabang Kecerdasan Artifisial dan Pembelajaran Mesin, kelompok Deep Learning dan Jaringan Saraf). Isi bab bergerak melalui besaran penentu dan hubungan dasar aplikasi (klasifikasi, regresi); Bukti, data, dan contoh pendukung aplikasi (klasifikasi, regresi); Penerapan aplikasi (klasifikasi, regresi) pada kasus nyata; Batas keabsahan dan kegagalan model aplikasi (klasifikasi, regresi). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan batas keabsahan uraian tentang aplikasi (klasifikasi, regresi) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar aplikasi (klasifikasi, regresi)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (klasifikasi, regresi) secara tepat dalam rangkaian batas keabsahan uraian tentang aplikasi (klasifikasi, regresi). Pada akhir subbab, pembaca sanggup membedakan aplikasi (klasifikasi dari regresi) dan memilih pendekatan yang tepat untuk masing-masing di dalam batas keabsahan uraian tentang aplikasi (klasifikasi, regresi).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam batas keabsahan uraian tentang aplikasi (klasifikasi, regresi)</li>
    <li>Pokok hubungan dasar aplikasi (klasifikasi pada subbab ini</li>
    <li>Pokok regresi) pada subbab ini</li>
    <li>Kerangka: aturan rantai menggerakkan backpropagation; dimensi hitung terkait: fitur dipelajari hierarkis dari garis sampai objek</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aplikasi (klasifikasi, regresi) sebagaimana dirumuskan pakem kelompok Deep Learning dan Jaringan Saraf: dropout dan normalisasi batch menahan overfitting. Istilah penyusunnya — aplikasi (klasifikasi; regresi) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam batas keabsahan uraian tentang aplikasi (klasifikasi, regresi). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aplikasi (klasifikasi, regresi) diringkas oleh pakem kelompok berikut: aturan rantai menggerakkan backpropagation. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aplikasi (klasifikasi, regresi) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aplikasi (klasifikasi dari awal sampai akhir: rumusan soal, penerapan pakem fitur dipelajari hierarkis dari garis sampai objek pada aplikasi (klasifikasi, regresi), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aplikasi (klasifikasi yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aplikasi (klasifikasi, regresi) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini batas keabsahan uraian tentang aplikasi (klasifikasi, regresi) dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung aplikasi (klasifikasi, regresi)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, aplikasi (klasifikasi, regresi) meletakkan bekal bagi seluruh rangkaian batas keabsahan uraian tentang aplikasi (klasifikasi, regresi). Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung aplikasi (klasifikasi, regresi)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kecerdasan Artifisial dan Pembelajaran Mesin ditopang oleh pakem bobot bersama CNN memangkas jumlah parameter; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aplikasi (klasifikasi, regresi) sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada aplikasi (klasifikasi, regresi) rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam batas keabsahan uraian tentang aplikasi (klasifikasi, regresi). Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem aturan rantai menggerakkan backpropagation, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung aplikasi (klasifikasi, regresi)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (klasifikasi, regresi) secara tepat dalam rangkaian batas keabsahan uraian tentang aplikasi (klasifikasi, regresi). Pada akhir subbab, pembaca sanggup membedakan aplikasi (klasifikasi dari regresi) dan memilih pendekatan yang tepat untuk masing-masing di dalam batas keabsahan uraian tentang aplikasi (klasifikasi, regresi).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam batas keabsahan uraian tentang aplikasi (klasifikasi, regresi)</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung aplikasi (klasifikasi pada subbab ini</li>
    <li>Kerangka: LSTM dan GRU menangani data berurutan; dimensi hitung terkait: aturan rantai menggerakkan backpropagation</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi (klasifikasi, regresi), dibaca persis dalam pakem kelompok Deep Learning dan Jaringan Saraf: Adam dan SGD adalah pengoptimal pelatihan jaringan. Unsur istilah yang menyusunnya (aplikasi (klasifikasi; regresi)) diurai lebih dulu, sebab kekeliruan pada batas keabsahan uraian tentang aplikasi (klasifikasi, regresi) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: dropout dan normalisasi batch menahan overfitting. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi (klasifikasi, regresi).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi (klasifikasi, regresi), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang batas keabsahan uraian tentang aplikasi (klasifikasi, regresi) yang memuat aplikasi (klasifikasi: diketahui dan ditanyakan ditulis lebih dulu, pakem aturan rantai menggerakkan backpropagation diterapkan pada aplikasi (klasifikasi, regresi) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi (klasifikasi diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi (klasifikasi, regresi), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam batas keabsahan uraian tentang aplikasi (klasifikasi, regresi). Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar aplikasi (klasifikasi, regresi)") dan subbab berikutnya ("Penerapan aplikasi (klasifikasi, regresi) pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar aplikasi (klasifikasi, regresi)" sebagai bekal masuk; tanpa bekal itu, aplikasi (klasifikasi, regresi) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan aplikasi (klasifikasi, regresi) pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kecerdasan Artifisial dan Pembelajaran Mesin, pokok ini bertumpu pada pakem bobot bersama CNN memangkas jumlah parameter dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>C. Penerapan aplikasi (klasifikasi, regresi) pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (klasifikasi, regresi) secara tepat dalam rangkaian batas keabsahan uraian tentang aplikasi (klasifikasi, regresi). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok aplikasi (klasifikasi tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan aplikasi (klasifikasi dalam batas keabsahan uraian tentang aplikasi (klasifikasi, regresi)</li>
    <li>Pokok regresi) pada kasus nyata pada subbab ini</li>
    <li>Kerangka: dropout dan normalisasi batch menahan overfitting; kerangka kerja terkait: bobot bersama CNN memangkas jumlah parameter</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aplikasi (klasifikasi, regresi) sebagaimana dirumuskan pakem kelompok Deep Learning dan Jaringan Saraf: aturan rantai menggerakkan backpropagation. Pembaca dikenalkan pada kosakata pokoknya — aplikasi (klasifikasi; regresi) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di batas keabsahan uraian tentang aplikasi (klasifikasi, regresi), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aplikasi (klasifikasi, regresi) diringkas oleh pakem kelompok berikut: Adam dan SGD adalah pengoptimal pelatihan jaringan. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aplikasi (klasifikasi, regresi) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aplikasi (klasifikasi dari awal sampai akhir: rumusan soal, penerapan pakem dropout dan normalisasi batch menahan overfitting pada aplikasi (klasifikasi, regresi), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aplikasi (klasifikasi yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aplikasi (klasifikasi, regresi) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam batas keabsahan uraian tentang aplikasi (klasifikasi, regresi). Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung aplikasi (klasifikasi, regresi)") dan subbab berikutnya ("Batas keabsahan dan kegagalan model aplikasi (klasifikasi, regresi)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung aplikasi (klasifikasi, regresi)" sebagai bekal masuk; tanpa bekal itu, aplikasi (klasifikasi, regresi) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model aplikasi (klasifikasi, regresi)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kecerdasan Artifisial dan Pembelajaran Mesin ditopang oleh pakem bobot bersama CNN memangkas jumlah parameter; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aplikasi (klasifikasi, regresi) sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada aplikasi (klasifikasi, regresi) rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam batas keabsahan uraian tentang aplikasi (klasifikasi, regresi). Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem Adam dan SGD adalah pengoptimal pelatihan jaringan, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>D. Batas keabsahan dan kegagalan model aplikasi (klasifikasi, regresi)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (klasifikasi, regresi) secara tepat dalam rangkaian batas keabsahan uraian tentang aplikasi (klasifikasi, regresi). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai aplikasi (klasifikasi — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam batas keabsahan uraian tentang aplikasi (klasifikasi, regresi)</li>
    <li>Pokok kegagalan model aplikasi (klasifikasi pada subbab ini</li>
    <li>Pokok regresi) pada subbab ini</li>
    <li>Kerangka: aturan rantai menggerakkan backpropagation; kerangka kerja terkait: LSTM dan GRU menangani data berurutan</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aplikasi (klasifikasi, regresi) sebagaimana dirumuskan pakem kelompok Deep Learning dan Jaringan Saraf: bobot bersama CNN memangkas jumlah parameter. Pembaca dikenalkan pada kosakata pokoknya — aplikasi (klasifikasi; regresi) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di batas keabsahan uraian tentang aplikasi (klasifikasi, regresi), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aplikasi (klasifikasi, regresi) diringkas oleh pakem kelompok berikut: aturan rantai menggerakkan backpropagation. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aplikasi (klasifikasi, regresi) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aplikasi (klasifikasi dari awal sampai akhir: rumusan soal, penerapan pakem dropout dan normalisasi batch menahan overfitting pada aplikasi (klasifikasi, regresi), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aplikasi (klasifikasi yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aplikasi (klasifikasi, regresi) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini batas keabsahan uraian tentang aplikasi (klasifikasi, regresi) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Penerapan aplikasi (klasifikasi, regresi) pada kasus nyata") dan subbab berikutnya ("Salah tafsir yang lazim mengenai aplikasi (klasifikasi, regresi)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan aplikasi (klasifikasi, regresi) pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, aplikasi (klasifikasi, regresi) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai aplikasi (klasifikasi, regresi)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kecerdasan Artifisial dan Pembelajaran Mesin ditopang oleh pakem LSTM dan GRU menangani data berurutan; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aplikasi (klasifikasi, regresi) sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>E. Salah tafsir yang lazim mengenai aplikasi (klasifikasi, regresi)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (klasifikasi, regresi) secara tepat dalam rangkaian batas keabsahan uraian tentang aplikasi (klasifikasi, regresi). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok aplikasi (klasifikasi tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai aplikasi (klasifikasi dalam batas keabsahan uraian tentang aplikasi (klasifikasi, regresi)</li>
    <li>Pokok regresi) pada subbab ini</li>
    <li>Kerangka: LSTM dan GRU menangani data berurutan; kerangka kerja terkait: Adam dan SGD adalah pengoptimal pelatihan jaringan</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aplikasi (klasifikasi, regresi) sebagaimana dirumuskan pakem kelompok Deep Learning dan Jaringan Saraf: Adam dan SGD adalah pengoptimal pelatihan jaringan. Pembaca dikenalkan pada kosakata pokoknya — aplikasi (klasifikasi; regresi) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di batas keabsahan uraian tentang aplikasi (klasifikasi, regresi), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aplikasi (klasifikasi, regresi) diringkas oleh pakem kelompok berikut: fitur dipelajari hierarkis dari garis sampai objek. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aplikasi (klasifikasi, regresi) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aplikasi (klasifikasi dari awal sampai akhir: rumusan soal, penerapan pakem aturan rantai menggerakkan backpropagation pada aplikasi (klasifikasi, regresi), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aplikasi (klasifikasi yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aplikasi (klasifikasi, regresi) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam batas keabsahan uraian tentang aplikasi (klasifikasi, regresi). Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model aplikasi (klasifikasi, regresi)") dan subbab berikutnya ("Sejarah singkat pemahaman tentang aplikasi (klasifikasi, regresi)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model aplikasi (klasifikasi, regresi)" sebagai bekal masuk; tanpa bekal itu, aplikasi (klasifikasi, regresi) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang aplikasi (klasifikasi, regresi)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kecerdasan Artifisial dan Pembelajaran Mesin ditopang oleh pakem dropout dan normalisasi batch menahan overfitting; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aplikasi (klasifikasi, regresi) sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada aplikasi (klasifikasi, regresi) rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam batas keabsahan uraian tentang aplikasi (klasifikasi, regresi). Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem fitur dipelajari hierarkis dari garis sampai objek, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>F. Sejarah singkat pemahaman tentang aplikasi (klasifikasi, regresi)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (klasifikasi, regresi) secara tepat dalam rangkaian batas keabsahan uraian tentang aplikasi (klasifikasi, regresi). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok aplikasi (klasifikasi tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang aplikasi (klasifikasi dalam batas keabsahan uraian tentang aplikasi (klasifikasi, regresi)</li>
    <li>Pokok regresi) pada subbab ini</li>
    <li>Kerangka: dropout dan normalisasi batch menahan overfitting; dimensi hitung terkait: Adam dan SGD adalah pengoptimal pelatihan jaringan</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi (klasifikasi, regresi), dibaca persis dalam pakem kelompok Deep Learning dan Jaringan Saraf: bobot bersama CNN memangkas jumlah parameter. Istilah penyusunnya — aplikasi (klasifikasi; regresi) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam batas keabsahan uraian tentang aplikasi (klasifikasi, regresi). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: aturan rantai menggerakkan backpropagation. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi (klasifikasi, regresi).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi (klasifikasi, regresi), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang batas keabsahan uraian tentang aplikasi (klasifikasi, regresi) yang memuat aplikasi (klasifikasi: diketahui dan ditanyakan ditulis lebih dulu, pakem dropout dan normalisasi batch menahan overfitting diterapkan pada aplikasi (klasifikasi, regresi) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi (klasifikasi diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi (klasifikasi, regresi), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini batas keabsahan uraian tentang aplikasi (klasifikasi, regresi) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai aplikasi (klasifikasi, regresi)") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam aplikasi (klasifikasi, regresi)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai aplikasi (klasifikasi, regresi)" sebagai bekal masuk; tanpa bekal itu, aplikasi (klasifikasi, regresi) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam aplikasi (klasifikasi, regresi)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kecerdasan Artifisial dan Pembelajaran Mesin, pokok ini bertumpu pada pakem LSTM dan GRU menangani data berurutan dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>G. Perbandingan dengan pendekatan lain dalam aplikasi (klasifikasi, regresi)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (klasifikasi, regresi) secara tepat dalam rangkaian batas keabsahan uraian tentang aplikasi (klasifikasi, regresi). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai aplikasi (klasifikasi — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam aplikasi (klasifikasi dalam batas keabsahan uraian tentang aplikasi (klasifikasi, regresi)</li>
    <li>Pokok regresi) pada subbab ini</li>
    <li>Kerangka: fitur dipelajari hierarkis dari garis sampai objek; kerangka kerja terkait: bobot bersama CNN memangkas jumlah parameter</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi (klasifikasi, regresi) dipahami mengikuti pakem kelompok Deep Learning dan Jaringan Saraf — aturan rantai menggerakkan backpropagation. Pembaca dikenalkan pada kosakata pokoknya — aplikasi (klasifikasi; regresi) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di batas keabsahan uraian tentang aplikasi (klasifikasi, regresi), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi (klasifikasi, regresi) bertumpu pada pakem kelompok ini: dropout dan normalisasi batch menahan overfitting. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi (klasifikasi, regresi) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi batas keabsahan uraian tentang aplikasi (klasifikasi, regresi) diambil kasus yang memuat aplikasi (klasifikasi, lalu aplikasi (klasifikasi, regresi) dikerjakan mengikuti pakem Adam dan SGD adalah pengoptimal pelatihan jaringan sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi (klasifikasi dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi (klasifikasi, regresi) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam batas keabsahan uraian tentang aplikasi (klasifikasi, regresi). Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang aplikasi (klasifikasi, regresi)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang aplikasi (klasifikasi, regresi)" sebagai bekal masuk; tanpa bekal itu, aplikasi (klasifikasi, regresi) kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal batas keabsahan uraian tentang aplikasi (klasifikasi, regresi) untuk dipakai pada bab berikutnya, "Batas keabsahan uraian tentang jaringan saraf (perceptron, sigmoid, ReLU". Dalam susunan cabang Kecerdasan Artifisial dan Pembelajaran Mesin, subbab ini menempati simpul yang menghubungkan batas keabsahan uraian tentang aplikasi (klasifikasi, regresi) dengan pakem LSTM dan GRU menangani data berurutan; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 23: Batas keabsahan uraian tentang jaringan saraf (perceptron, sigmoid, ReLU</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Jaringan Saraf: Perceptron hingga Backpropagation" (Bidang Ilmu Komputer, cabang Kecerdasan Artifisial dan Pembelajaran Mesin, kelompok Deep Learning dan Jaringan Saraf). Isi bab bergerak melalui besaran penentu dan hubungan dasar jaringan saraf (perceptron, sigmoid, ReLU; Penerapan jaringan saraf (perceptron, sigmoid, ReLU pada kasus nyata; Batas keabsahan dan kegagalan model jaringan saraf (perceptron, sigmoid, ReLU; Salah tafsir yang lazim mengenai jaringan saraf (perceptron, sigmoid, ReLU. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan batas keabsahan uraian tentang jaringan saraf (perceptron, sigmoid, ReLU sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar jaringan saraf (perceptron, sigmoid, ReLU</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan jaringan saraf (perceptron, sigmoid, ReLU secara tepat dalam rangkaian batas keabsahan uraian tentang jaringan saraf (perceptron, sigmoid, ReLU. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai jaringan saraf (perceptron — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam batas keabsahan uraian tentang jaringan saraf (perceptron, sigmoid, ReLU</li>
    <li>Pokok hubungan dasar jaringan saraf (perceptron pada subbab ini</li>
    <li>Pokok sigmoid pada subbab ini</li>
    <li>Kerangka: dropout dan normalisasi batch menahan overfitting; kerangka kerja terkait: fitur dipelajari hierarkis dari garis sampai objek</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: jaringan saraf (perceptron, sigmoid, ReLU dipahami mengikuti pakem kelompok Deep Learning dan Jaringan Saraf — Adam dan SGD adalah pengoptimal pelatihan jaringan. Unsur istilah yang menyusunnya (jaringan saraf (perceptron; sigmoid; reLU) diurai lebih dulu, sebab kekeliruan pada batas keabsahan uraian tentang jaringan saraf (perceptron, sigmoid, ReLU umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada jaringan saraf (perceptron, sigmoid, ReLU bertumpu pada pakem kelompok ini: dropout dan normalisasi batch menahan overfitting. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal jaringan saraf (perceptron, sigmoid, ReLU dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi batas keabsahan uraian tentang jaringan saraf (perceptron, sigmoid, ReLU diambil kasus yang memuat jaringan saraf (perceptron, lalu jaringan saraf (perceptron, sigmoid, ReLU dikerjakan mengikuti pakem LSTM dan GRU menangani data berurutan sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data jaringan saraf (perceptron dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga jaringan saraf (perceptron, sigmoid, ReLU harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam batas keabsahan uraian tentang jaringan saraf (perceptron, sigmoid, ReLU. Ruang subbab berikutnya ("Penerapan jaringan saraf (perceptron, sigmoid, ReLU pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, jaringan saraf (perceptron, sigmoid, ReLU meletakkan bekal bagi seluruh rangkaian batas keabsahan uraian tentang jaringan saraf (perceptron, sigmoid, ReLU. Ke depan, hasilnya diteruskan ke "Penerapan jaringan saraf (perceptron, sigmoid, ReLU pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kecerdasan Artifisial dan Pembelajaran Mesin, subbab ini menempati simpul yang menghubungkan batas keabsahan uraian tentang jaringan saraf (perceptron, sigmoid, ReLU dengan pakem fitur dipelajari hierarkis dari garis sampai objek; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada jaringan saraf (perceptron, sigmoid, ReLU, kekeliruan khas pembaca adalah tertukar antara jaringan saraf (perceptron dan sigmoid, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>B. Penerapan jaringan saraf (perceptron, sigmoid, ReLU pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan jaringan saraf (perceptron, sigmoid, ReLU secara tepat dalam rangkaian batas keabsahan uraian tentang jaringan saraf (perceptron, sigmoid, ReLU. Pada akhir subbab, pembaca sanggup membedakan jaringan saraf (perceptron dari sigmoid dan memilih pendekatan yang tepat untuk masing-masing di dalam batas keabsahan uraian tentang jaringan saraf (perceptron, sigmoid, ReLU.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan jaringan saraf (perceptron dalam batas keabsahan uraian tentang jaringan saraf (perceptron, sigmoid, ReLU</li>
    <li>Pokok sigmoid pada subbab ini</li>
    <li>Pokok reLU pada kasus nyata pada subbab ini</li>
    <li>Kerangka: fitur dipelajari hierarkis dari garis sampai objek; dimensi hitung terkait: bobot bersama CNN memangkas jumlah parameter</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah jaringan saraf (perceptron, sigmoid, ReLU, dibaca persis dalam pakem kelompok Deep Learning dan Jaringan Saraf: Adam dan SGD adalah pengoptimal pelatihan jaringan. Istilah penyusunnya — jaringan saraf (perceptron; sigmoid; reLU — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam batas keabsahan uraian tentang jaringan saraf (perceptron, sigmoid, ReLU. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: aturan rantai menggerakkan backpropagation. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks jaringan saraf (perceptron, sigmoid, ReLU.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada jaringan saraf (perceptron, sigmoid, ReLU, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang batas keabsahan uraian tentang jaringan saraf (perceptron, sigmoid, ReLU yang memuat jaringan saraf (perceptron: diketahui dan ditanyakan ditulis lebih dulu, pakem fitur dipelajari hierarkis dari garis sampai objek diterapkan pada jaringan saraf (perceptron, sigmoid, ReLU baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada jaringan saraf (perceptron diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada jaringan saraf (perceptron, sigmoid, ReLU, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini batas keabsahan uraian tentang jaringan saraf (perceptron, sigmoid, ReLU dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar jaringan saraf (perceptron, sigmoid, ReLU") dan subbab berikutnya ("Batas keabsahan dan kegagalan model jaringan saraf (perceptron, sigmoid, ReLU") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar jaringan saraf (perceptron, sigmoid, ReLU" sebagai bekal masuk; tanpa bekal itu, jaringan saraf (perceptron, sigmoid, ReLU kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model jaringan saraf (perceptron, sigmoid, ReLU", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kecerdasan Artifisial dan Pembelajaran Mesin, pokok ini bertumpu pada pakem dropout dan normalisasi batch menahan overfitting dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada jaringan saraf (perceptron, sigmoid, ReLU ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (aturan rantai menggerakkan backpropagation); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>C. Batas keabsahan dan kegagalan model jaringan saraf (perceptron, sigmoid, ReLU</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan jaringan saraf (perceptron, sigmoid, ReLU secara tepat dalam rangkaian batas keabsahan uraian tentang jaringan saraf (perceptron, sigmoid, ReLU. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok jaringan saraf (perceptron tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam batas keabsahan uraian tentang jaringan saraf (perceptron, sigmoid, ReLU</li>
    <li>Pokok kegagalan model jaringan saraf (perceptron pada subbab ini</li>
    <li>Pokok sigmoid pada subbab ini</li>
    <li>Kerangka: bobot bersama CNN memangkas jumlah parameter; dimensi hitung terkait: fitur dipelajari hierarkis dari garis sampai objek</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: jaringan saraf (perceptron, sigmoid, ReLU dipahami mengikuti pakem kelompok Deep Learning dan Jaringan Saraf — Adam dan SGD adalah pengoptimal pelatihan jaringan. Istilah penyusunnya — jaringan saraf (perceptron; sigmoid; reLU — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam batas keabsahan uraian tentang jaringan saraf (perceptron, sigmoid, ReLU. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada jaringan saraf (perceptron, sigmoid, ReLU bertumpu pada pakem kelompok ini: bobot bersama CNN memangkas jumlah parameter. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal jaringan saraf (perceptron, sigmoid, ReLU dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi batas keabsahan uraian tentang jaringan saraf (perceptron, sigmoid, ReLU diambil kasus yang memuat jaringan saraf (perceptron, lalu jaringan saraf (perceptron, sigmoid, ReLU dikerjakan mengikuti pakem fitur dipelajari hierarkis dari garis sampai objek sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data jaringan saraf (perceptron dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga jaringan saraf (perceptron, sigmoid, ReLU harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam batas keabsahan uraian tentang jaringan saraf (perceptron, sigmoid, ReLU. Ruang subbab sebelumnya ("Penerapan jaringan saraf (perceptron, sigmoid, ReLU pada kasus nyata") dan subbab berikutnya ("Salah tafsir yang lazim mengenai jaringan saraf (perceptron, sigmoid, ReLU") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan jaringan saraf (perceptron, sigmoid, ReLU pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, jaringan saraf (perceptron, sigmoid, ReLU kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai jaringan saraf (perceptron, sigmoid, ReLU", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kecerdasan Artifisial dan Pembelajaran Mesin, subbab ini menempati simpul yang menghubungkan batas keabsahan uraian tentang jaringan saraf (perceptron, sigmoid, ReLU dengan pakem aturan rantai menggerakkan backpropagation; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>D. Salah tafsir yang lazim mengenai jaringan saraf (perceptron, sigmoid, ReLU</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan jaringan saraf (perceptron, sigmoid, ReLU secara tepat dalam rangkaian batas keabsahan uraian tentang jaringan saraf (perceptron, sigmoid, ReLU. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil jaringan saraf (perceptron dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai jaringan saraf (perceptron dalam batas keabsahan uraian tentang jaringan saraf (perceptron, sigmoid, ReLU</li>
    <li>Pokok sigmoid pada subbab ini</li>
    <li>Pokok reLU pada subbab ini</li>
    <li>Kerangka: aturan rantai menggerakkan backpropagation; kerangka kerja terkait: fitur dipelajari hierarkis dari garis sampai objek</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah jaringan saraf (perceptron, sigmoid, ReLU, dibaca persis dalam pakem kelompok Deep Learning dan Jaringan Saraf: Adam dan SGD adalah pengoptimal pelatihan jaringan. Unsur istilah yang menyusunnya (jaringan saraf (perceptron; sigmoid; reLU) diurai lebih dulu, sebab kekeliruan pada batas keabsahan uraian tentang jaringan saraf (perceptron, sigmoid, ReLU umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: dropout dan normalisasi batch menahan overfitting. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks jaringan saraf (perceptron, sigmoid, ReLU.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada jaringan saraf (perceptron, sigmoid, ReLU, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang batas keabsahan uraian tentang jaringan saraf (perceptron, sigmoid, ReLU yang memuat jaringan saraf (perceptron: diketahui dan ditanyakan ditulis lebih dulu, pakem aturan rantai menggerakkan backpropagation diterapkan pada jaringan saraf (perceptron, sigmoid, ReLU baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada jaringan saraf (perceptron diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada jaringan saraf (perceptron, sigmoid, ReLU, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam batas keabsahan uraian tentang jaringan saraf (perceptron, sigmoid, ReLU. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model jaringan saraf (perceptron, sigmoid, ReLU") dan subbab berikutnya ("Sejarah singkat pemahaman tentang jaringan saraf (perceptron, sigmoid, ReLU") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model jaringan saraf (perceptron, sigmoid, ReLU" sebagai bekal masuk; tanpa bekal itu, jaringan saraf (perceptron, sigmoid, ReLU kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang jaringan saraf (perceptron, sigmoid, ReLU", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kecerdasan Artifisial dan Pembelajaran Mesin, pokok ini bertumpu pada pakem LSTM dan GRU menangani data berurutan dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada jaringan saraf (perceptron, sigmoid, ReLU ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (dropout dan normalisasi batch menahan overfitting); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>E. Sejarah singkat pemahaman tentang jaringan saraf (perceptron, sigmoid, ReLU</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan jaringan saraf (perceptron, sigmoid, ReLU secara tepat dalam rangkaian batas keabsahan uraian tentang jaringan saraf (perceptron, sigmoid, ReLU. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok jaringan saraf (perceptron tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang jaringan saraf (perceptron dalam batas keabsahan uraian tentang jaringan saraf (perceptron, sigmoid, ReLU</li>
    <li>Pokok sigmoid pada subbab ini</li>
    <li>Pokok reLU pada subbab ini</li>
    <li>Kerangka: LSTM dan GRU menangani data berurutan; kerangka kerja terkait: dropout dan normalisasi batch menahan overfitting</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: jaringan saraf (perceptron, sigmoid, ReLU dipahami mengikuti pakem kelompok Deep Learning dan Jaringan Saraf — Adam dan SGD adalah pengoptimal pelatihan jaringan. Istilah penyusunnya — jaringan saraf (perceptron; sigmoid; reLU — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam batas keabsahan uraian tentang jaringan saraf (perceptron, sigmoid, ReLU. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada jaringan saraf (perceptron, sigmoid, ReLU bertumpu pada pakem kelompok ini: fitur dipelajari hierarkis dari garis sampai objek. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal jaringan saraf (perceptron, sigmoid, ReLU dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi batas keabsahan uraian tentang jaringan saraf (perceptron, sigmoid, ReLU diambil kasus yang memuat jaringan saraf (perceptron, lalu jaringan saraf (perceptron, sigmoid, ReLU dikerjakan mengikuti pakem aturan rantai menggerakkan backpropagation sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data jaringan saraf (perceptron dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga jaringan saraf (perceptron, sigmoid, ReLU harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini batas keabsahan uraian tentang jaringan saraf (perceptron, sigmoid, ReLU dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai jaringan saraf (perceptron, sigmoid, ReLU") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan jaringan saraf (perceptron, sigmoid, ReLU") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai jaringan saraf (perceptron, sigmoid, ReLU" sebagai bekal masuk; tanpa bekal itu, jaringan saraf (perceptron, sigmoid, ReLU kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan jaringan saraf (perceptron, sigmoid, ReLU", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kecerdasan Artifisial dan Pembelajaran Mesin, subbab ini menempati simpul yang menghubungkan batas keabsahan uraian tentang jaringan saraf (perceptron, sigmoid, ReLU dengan pakem bobot bersama CNN memangkas jumlah parameter; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>F. Teknik pengukuran yang terkait dengan jaringan saraf (perceptron, sigmoid, ReLU</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan jaringan saraf (perceptron, sigmoid, ReLU secara tepat dalam rangkaian batas keabsahan uraian tentang jaringan saraf (perceptron, sigmoid, ReLU. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok jaringan saraf (perceptron tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan jaringan saraf (perceptron dalam batas keabsahan uraian tentang jaringan saraf (perceptron, sigmoid, ReLU</li>
    <li>Pokok sigmoid pada subbab ini</li>
    <li>Pokok reLU pada subbab ini</li>
    <li>Kerangka: Adam dan SGD adalah pengoptimal pelatihan jaringan; kerangka kerja terkait: fitur dipelajari hierarkis dari garis sampai objek</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah jaringan saraf (perceptron, sigmoid, ReLU, dibaca persis dalam pakem kelompok Deep Learning dan Jaringan Saraf: Adam dan SGD adalah pengoptimal pelatihan jaringan. Pembaca dikenalkan pada kosakata pokoknya — jaringan saraf (perceptron; sigmoid; reLU — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di batas keabsahan uraian tentang jaringan saraf (perceptron, sigmoid, ReLU, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: dropout dan normalisasi batch menahan overfitting. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks jaringan saraf (perceptron, sigmoid, ReLU.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada jaringan saraf (perceptron, sigmoid, ReLU, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang batas keabsahan uraian tentang jaringan saraf (perceptron, sigmoid, ReLU yang memuat jaringan saraf (perceptron: diketahui dan ditanyakan ditulis lebih dulu, pakem aturan rantai menggerakkan backpropagation diterapkan pada jaringan saraf (perceptron, sigmoid, ReLU baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada jaringan saraf (perceptron diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada jaringan saraf (perceptron, sigmoid, ReLU, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini batas keabsahan uraian tentang jaringan saraf (perceptron, sigmoid, ReLU dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang jaringan saraf (perceptron, sigmoid, ReLU") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang jaringan saraf (perceptron, sigmoid, ReLU" sebagai bekal masuk; tanpa bekal itu, jaringan saraf (perceptron, sigmoid, ReLU kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal batas keabsahan uraian tentang jaringan saraf (perceptron, sigmoid, ReLU untuk dipakai pada bab berikutnya, "Sintesis dan pertanyaan terbuka: jaringan Saraf: Perceptron hingga Backpropagation". Pada peta cabang Kecerdasan Artifisial dan Pembelajaran Mesin, pokok ini bertumpu pada pakem bobot bersama CNN memangkas jumlah parameter dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada jaringan saraf (perceptron, sigmoid, ReLU ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (dropout dan normalisasi batch menahan overfitting); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

</details>

<details>
<summary><h2>Bab 24: Sintesis dan pertanyaan terbuka: jaringan Saraf: Perceptron hingga Backpropagation</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Jaringan Saraf: Perceptron hingga Backpropagation" (Bidang Ilmu Komputer, cabang Kecerdasan Artifisial dan Pembelajaran Mesin, kelompok Deep Learning dan Jaringan Saraf). Isi bab bergerak melalui pengertian sintesis dan pertanyaan terbuka buku ini dan kedudukannya dalam bab ini; Bukti, data, dan contoh pendukung sintesis dan pertanyaan terbuka buku ini; Penerapan sintesis dan pertanyaan terbuka buku ini pada kasus nyata; Batas keabsahan dan kegagalan model sintesis dan pertanyaan terbuka buku ini. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan sintesis dan pertanyaan terbuka: jaringan Saraf: Perceptron hingga Backpropagation sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian sintesis dan pertanyaan terbuka buku ini dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: jaringan Saraf: Perceptron hingga Backpropagation. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil sintesis dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian sintesis dalam sintesis dan pertanyaan terbuka: jaringan Saraf: Perceptron hingga Backpropagation</li>
    <li>Pokok pertanyaan terbuka buku ini pada subbab ini</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: fitur dipelajari hierarkis dari garis sampai objek; kerangka kerja terkait: dropout dan normalisasi batch menahan overfitting</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti sintesis dan pertanyaan terbuka buku ini sebagaimana dirumuskan pakem kelompok Deep Learning dan Jaringan Saraf: Adam dan SGD adalah pengoptimal pelatihan jaringan. Unsur istilah yang menyusunnya (sintesis; pertanyaan terbuka buku ini) diurai lebih dulu, sebab kekeliruan pada sintesis dan pertanyaan terbuka: jaringan Saraf: Perceptron hingga Backpropagation umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur sintesis dan pertanyaan terbuka buku ini diringkas oleh pakem kelompok berikut: aturan rantai menggerakkan backpropagation. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi sintesis dan pertanyaan terbuka buku ini pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus sintesis dari awal sampai akhir: rumusan soal, penerapan pakem LSTM dan GRU menangani data berurutan pada sintesis dan pertanyaan terbuka buku ini, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data sintesis yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang sintesis dan pertanyaan terbuka buku ini dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam sintesis dan pertanyaan terbuka: jaringan Saraf: Perceptron hingga Backpropagation. Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, sintesis dan pertanyaan terbuka buku ini meletakkan bekal bagi seluruh rangkaian sintesis dan pertanyaan terbuka: jaringan Saraf: Perceptron hingga Backpropagation. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung sintesis dan pertanyaan terbuka buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kecerdasan Artifisial dan Pembelajaran Mesin ditopang oleh pakem dropout dan normalisasi batch menahan overfitting; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil sintesis dan pertanyaan terbuka buku ini sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung sintesis dan pertanyaan terbuka buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: jaringan Saraf: Perceptron hingga Backpropagation. Pada akhir subbab, pembaca sanggup membedakan sintesis dari pertanyaan terbuka buku ini dan memilih pendekatan yang tepat untuk masing-masing di dalam sintesis dan pertanyaan terbuka: jaringan Saraf: Perceptron hingga Backpropagation.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam sintesis dan pertanyaan terbuka: jaringan Saraf: Perceptron hingga Backpropagation</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung sintesis pada subbab ini</li>
    <li>Kerangka: bobot bersama CNN memangkas jumlah parameter; kerangka kerja terkait: LSTM dan GRU menangani data berurutan</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti sintesis dan pertanyaan terbuka buku ini sebagaimana dirumuskan pakem kelompok Deep Learning dan Jaringan Saraf: Adam dan SGD adalah pengoptimal pelatihan jaringan. Pembaca dikenalkan pada kosakata pokoknya — sintesis; pertanyaan terbuka buku ini — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di sintesis dan pertanyaan terbuka: jaringan Saraf: Perceptron hingga Backpropagation, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur sintesis dan pertanyaan terbuka buku ini diringkas oleh pakem kelompok berikut: aturan rantai menggerakkan backpropagation. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi sintesis dan pertanyaan terbuka buku ini pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus sintesis dari awal sampai akhir: rumusan soal, penerapan pakem dropout dan normalisasi batch menahan overfitting pada sintesis dan pertanyaan terbuka buku ini, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data sintesis yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang sintesis dan pertanyaan terbuka buku ini dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam sintesis dan pertanyaan terbuka: jaringan Saraf: Perceptron hingga Backpropagation. Ruang subbab sebelumnya ("Pengertian sintesis dan pertanyaan terbuka buku ini dan kedudukannya dalam bab ini") dan subbab berikutnya ("Penerapan sintesis dan pertanyaan terbuka buku ini pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian sintesis dan pertanyaan terbuka buku ini dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, sintesis dan pertanyaan terbuka buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan sintesis dan pertanyaan terbuka buku ini pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kecerdasan Artifisial dan Pembelajaran Mesin ditopang oleh pakem LSTM dan GRU menangani data berurutan; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil sintesis dan pertanyaan terbuka buku ini sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>C. Penerapan sintesis dan pertanyaan terbuka buku ini pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: jaringan Saraf: Perceptron hingga Backpropagation. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok sintesis tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan sintesis dalam sintesis dan pertanyaan terbuka: jaringan Saraf: Perceptron hingga Backpropagation</li>
    <li>Pokok pertanyaan terbuka buku ini pada kasus nyata pada subbab ini</li>
    <li>Kerangka: LSTM dan GRU menangani data berurutan; kerangka kerja terkait: Adam dan SGD adalah pengoptimal pelatihan jaringan</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah sintesis dan pertanyaan terbuka buku ini, dibaca persis dalam pakem kelompok Deep Learning dan Jaringan Saraf: aturan rantai menggerakkan backpropagation. Pembaca dikenalkan pada kosakata pokoknya — sintesis; pertanyaan terbuka buku ini — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di sintesis dan pertanyaan terbuka: jaringan Saraf: Perceptron hingga Backpropagation, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: Adam dan SGD adalah pengoptimal pelatihan jaringan. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks sintesis dan pertanyaan terbuka buku ini.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada sintesis dan pertanyaan terbuka buku ini, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang sintesis dan pertanyaan terbuka: jaringan Saraf: Perceptron hingga Backpropagation yang memuat sintesis: diketahui dan ditanyakan ditulis lebih dulu, pakem fitur dipelajari hierarkis dari garis sampai objek diterapkan pada sintesis dan pertanyaan terbuka buku ini baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada sintesis diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada sintesis dan pertanyaan terbuka buku ini, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam sintesis dan pertanyaan terbuka: jaringan Saraf: Perceptron hingga Backpropagation. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung sintesis dan pertanyaan terbuka buku ini") dan subbab berikutnya ("Batas keabsahan dan kegagalan model sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung sintesis dan pertanyaan terbuka buku ini" sebagai bekal masuk; tanpa bekal itu, sintesis dan pertanyaan terbuka buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model sintesis dan pertanyaan terbuka buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kecerdasan Artifisial dan Pembelajaran Mesin, pokok ini bertumpu pada pakem dropout dan normalisasi batch menahan overfitting dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada sintesis dan pertanyaan terbuka buku ini ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (Adam dan SGD adalah pengoptimal pelatihan jaringan); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>D. Batas keabsahan dan kegagalan model sintesis dan pertanyaan terbuka buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: jaringan Saraf: Perceptron hingga Backpropagation. Pada akhir subbab, pembaca sanggup membedakan sintesis dari pertanyaan terbuka buku ini dan memilih pendekatan yang tepat untuk masing-masing di dalam sintesis dan pertanyaan terbuka: jaringan Saraf: Perceptron hingga Backpropagation.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam sintesis dan pertanyaan terbuka: jaringan Saraf: Perceptron hingga Backpropagation</li>
    <li>Pokok kegagalan model sintesis pada subbab ini</li>
    <li>Pokok pertanyaan terbuka buku ini pada subbab ini</li>
    <li>Kerangka: fitur dipelajari hierarkis dari garis sampai objek; dimensi hitung terkait: bobot bersama CNN memangkas jumlah parameter</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: sintesis dan pertanyaan terbuka buku ini dipahami mengikuti pakem kelompok Deep Learning dan Jaringan Saraf — aturan rantai menggerakkan backpropagation. Istilah penyusunnya — sintesis; pertanyaan terbuka buku ini — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam sintesis dan pertanyaan terbuka: jaringan Saraf: Perceptron hingga Backpropagation. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada sintesis dan pertanyaan terbuka buku ini bertumpu pada pakem kelompok ini: Adam dan SGD adalah pengoptimal pelatihan jaringan. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal sintesis dan pertanyaan terbuka buku ini dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi sintesis dan pertanyaan terbuka: jaringan Saraf: Perceptron hingga Backpropagation diambil kasus yang memuat sintesis, lalu sintesis dan pertanyaan terbuka buku ini dikerjakan mengikuti pakem bobot bersama CNN memangkas jumlah parameter sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data sintesis dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga sintesis dan pertanyaan terbuka buku ini harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam sintesis dan pertanyaan terbuka: jaringan Saraf: Perceptron hingga Backpropagation. Ruang subbab sebelumnya ("Penerapan sintesis dan pertanyaan terbuka buku ini pada kasus nyata") dan subbab berikutnya ("Pertanyaan terbuka terkait sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan sintesis dan pertanyaan terbuka buku ini pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, sintesis dan pertanyaan terbuka buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait sintesis dan pertanyaan terbuka buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kecerdasan Artifisial dan Pembelajaran Mesin, subbab ini menempati simpul yang menghubungkan sintesis dan pertanyaan terbuka: jaringan Saraf: Perceptron hingga Backpropagation dengan pakem LSTM dan GRU menangani data berurutan; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>E. Pertanyaan terbuka terkait sintesis dan pertanyaan terbuka buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: jaringan Saraf: Perceptron hingga Backpropagation. Pada akhir subbab, pembaca sanggup membedakan sintesis dari pertanyaan terbuka buku ini dan memilih pendekatan yang tepat untuk masing-masing di dalam sintesis dan pertanyaan terbuka: jaringan Saraf: Perceptron hingga Backpropagation.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait sintesis dalam sintesis dan pertanyaan terbuka: jaringan Saraf: Perceptron hingga Backpropagation</li>
    <li>Pokok pertanyaan terbuka buku ini pada subbab ini</li>
    <li>Kerangka: fitur dipelajari hierarkis dari garis sampai objek; kerangka kerja terkait: Adam dan SGD adalah pengoptimal pelatihan jaringan</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah sintesis dan pertanyaan terbuka buku ini, dibaca persis dalam pakem kelompok Deep Learning dan Jaringan Saraf: aturan rantai menggerakkan backpropagation. Pembaca dikenalkan pada kosakata pokoknya — sintesis; pertanyaan terbuka buku ini — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di sintesis dan pertanyaan terbuka: jaringan Saraf: Perceptron hingga Backpropagation, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: Adam dan SGD adalah pengoptimal pelatihan jaringan. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks sintesis dan pertanyaan terbuka buku ini.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada sintesis dan pertanyaan terbuka buku ini, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang sintesis dan pertanyaan terbuka: jaringan Saraf: Perceptron hingga Backpropagation yang memuat sintesis: diketahui dan ditanyakan ditulis lebih dulu, pakem fitur dipelajari hierarkis dari garis sampai objek diterapkan pada sintesis dan pertanyaan terbuka buku ini baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada sintesis diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada sintesis dan pertanyaan terbuka buku ini, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam sintesis dan pertanyaan terbuka: jaringan Saraf: Perceptron hingga Backpropagation. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model sintesis dan pertanyaan terbuka buku ini") dan subbab berikutnya ("Sejarah singkat pemahaman tentang sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model sintesis dan pertanyaan terbuka buku ini" sebagai bekal masuk; tanpa bekal itu, sintesis dan pertanyaan terbuka buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang sintesis dan pertanyaan terbuka buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kecerdasan Artifisial dan Pembelajaran Mesin, pokok ini bertumpu pada pakem dropout dan normalisasi batch menahan overfitting dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>F. Sejarah singkat pemahaman tentang sintesis dan pertanyaan terbuka buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: jaringan Saraf: Perceptron hingga Backpropagation. Pada akhir subbab, pembaca sanggup membedakan sintesis dari pertanyaan terbuka buku ini dan memilih pendekatan yang tepat untuk masing-masing di dalam sintesis dan pertanyaan terbuka: jaringan Saraf: Perceptron hingga Backpropagation.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang sintesis dalam sintesis dan pertanyaan terbuka: jaringan Saraf: Perceptron hingga Backpropagation</li>
    <li>Pokok pertanyaan terbuka buku ini pada subbab ini</li>
    <li>Kerangka: aturan rantai menggerakkan backpropagation; kerangka kerja terkait: Adam dan SGD adalah pengoptimal pelatihan jaringan</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti sintesis dan pertanyaan terbuka buku ini sebagaimana dirumuskan pakem kelompok Deep Learning dan Jaringan Saraf: aturan rantai menggerakkan backpropagation. Pembaca dikenalkan pada kosakata pokoknya — sintesis; pertanyaan terbuka buku ini — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di sintesis dan pertanyaan terbuka: jaringan Saraf: Perceptron hingga Backpropagation, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur sintesis dan pertanyaan terbuka buku ini diringkas oleh pakem kelompok berikut: Adam dan SGD adalah pengoptimal pelatihan jaringan. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi sintesis dan pertanyaan terbuka buku ini pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus sintesis dari awal sampai akhir: rumusan soal, penerapan pakem LSTM dan GRU menangani data berurutan pada sintesis dan pertanyaan terbuka buku ini, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data sintesis yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang sintesis dan pertanyaan terbuka buku ini dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam sintesis dan pertanyaan terbuka: jaringan Saraf: Perceptron hingga Backpropagation. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait sintesis dan pertanyaan terbuka buku ini") dan subbab berikutnya ("Sintesis sementara mengenai sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait sintesis dan pertanyaan terbuka buku ini" sebagai bekal masuk; tanpa bekal itu, sintesis dan pertanyaan terbuka buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai sintesis dan pertanyaan terbuka buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kecerdasan Artifisial dan Pembelajaran Mesin ditopang oleh pakem dropout dan normalisasi batch menahan overfitting; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil sintesis dan pertanyaan terbuka buku ini sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>G. Sintesis sementara mengenai sintesis dan pertanyaan terbuka buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: jaringan Saraf: Perceptron hingga Backpropagation. Pada akhir subbab, pembaca sanggup membedakan sintesis dari pertanyaan terbuka buku ini dan memilih pendekatan yang tepat untuk masing-masing di dalam sintesis dan pertanyaan terbuka: jaringan Saraf: Perceptron hingga Backpropagation.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai sintesis dalam sintesis dan pertanyaan terbuka: jaringan Saraf: Perceptron hingga Backpropagation</li>
    <li>Pokok pertanyaan terbuka buku ini pada subbab ini</li>
    <li>Kerangka: aturan rantai menggerakkan backpropagation; dimensi hitung terkait: Adam dan SGD adalah pengoptimal pelatihan jaringan</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti sintesis dan pertanyaan terbuka buku ini sebagaimana dirumuskan pakem kelompok Deep Learning dan Jaringan Saraf: aturan rantai menggerakkan backpropagation. Istilah penyusunnya — sintesis; pertanyaan terbuka buku ini — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam sintesis dan pertanyaan terbuka: jaringan Saraf: Perceptron hingga Backpropagation. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur sintesis dan pertanyaan terbuka buku ini diringkas oleh pakem kelompok berikut: Adam dan SGD adalah pengoptimal pelatihan jaringan. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi sintesis dan pertanyaan terbuka buku ini pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus sintesis dari awal sampai akhir: rumusan soal, penerapan pakem LSTM dan GRU menangani data berurutan pada sintesis dan pertanyaan terbuka buku ini, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data sintesis yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang sintesis dan pertanyaan terbuka buku ini dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini sintesis dan pertanyaan terbuka: jaringan Saraf: Perceptron hingga Backpropagation dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang sintesis dan pertanyaan terbuka buku ini" sebagai bekal masuk; tanpa bekal itu, sintesis dan pertanyaan terbuka buku ini kehilangan titik berangkatnya. Sebagai subbab penutup, pokok ini menjadi bekal akhir buku dan jembatan ke buku lain dalam kelompok Deep Learning dan Jaringan Saraf. Kedudukan subbab ini pada cabang Kecerdasan Artifisial dan Pembelajaran Mesin ditopang oleh pakem bobot bersama CNN memangkas jumlah parameter; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil sintesis dan pertanyaan terbuka buku ini sebagai bahan mentahnya.</p>

  </details>

</details>
