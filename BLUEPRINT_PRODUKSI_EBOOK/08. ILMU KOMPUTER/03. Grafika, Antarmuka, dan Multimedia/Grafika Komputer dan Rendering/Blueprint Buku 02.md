<h1>Grafika 3D: Vertex, Matrix, dan Pipeline</h1>

<h2>Daftar Bab Buku 02</h2>

<p><strong>Batas Cakupan:</strong> Grafika 3D (vertex, matrix 4x4: model, view, projection; rasterization pipeline; depth buffer; z-buffer); aplikasi (game, CAD, visualisasi). TIDAK membahas rendering (dibahas di Buku 05)</p>

<details>
<summary><h2>Bab 1: Peta dan kedudukan bahasan: grafika 3D: Vertex, Matrix, dan Pipeline</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Grafika 3D: Vertex, Matrix, dan Pipeline" (Bidang Ilmu Komputer, cabang Grafika, Antarmuka, dan Multimedia, kelompok Grafika Komputer dan Rendering). Isi bab bergerak melalui pengertian peta dan kedudukan bahasan buku ini dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar peta dan kedudukan bahasan buku ini; Bukti, data, dan contoh pendukung peta dan kedudukan bahasan buku ini; Penerapan peta dan kedudukan bahasan buku ini pada kasus nyata. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan peta dan kedudukan bahasan: grafika 3D: Vertex, Matrix, dan Pipeline sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian peta dan kedudukan bahasan buku ini dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: grafika 3D: Vertex, Matrix, dan Pipeline. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil peta dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian peta dalam peta dan kedudukan bahasan: grafika 3D: Vertex, Matrix, dan Pipeline</li>
    <li>Pokok kedudukan bahasan buku ini pada subbab ini</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: rendering tertunda memisahkan geometri dan pencahayaan (G-buffer); dimensi hitung terkait: RT Cores Turing 2018 mempercepat ray tracing</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: peta dan kedudukan bahasan buku ini dipahami mengikuti pakem kelompok Grafika Komputer dan Rendering — pipeline hibrida meraster visibilitas utama, meray efek pilihan. Unsur istilah yang menyusunnya (peta; kedudukan bahasan buku ini) diurai lebih dulu, sebab kekeliruan pada peta dan kedudukan bahasan: grafika 3D: Vertex, Matrix, dan Pipeline umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada peta dan kedudukan bahasan buku ini bertumpu pada pakem kelompok ini: anggaran 16,7 milidetik per bingkai untuk 60 fps. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal peta dan kedudukan bahasan buku ini dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi peta dan kedudukan bahasan: grafika 3D: Vertex, Matrix, dan Pipeline diambil kasus yang memuat peta, lalu peta dan kedudukan bahasan buku ini dikerjakan mengikuti pakem RT Cores Turing 2018 mempercepat ray tracing sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data peta dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga peta dan kedudukan bahasan buku ini harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini peta dan kedudukan bahasan: grafika 3D: Vertex, Matrix, dan Pipeline dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, peta dan kedudukan bahasan buku ini meletakkan bekal bagi seluruh rangkaian peta dan kedudukan bahasan: grafika 3D: Vertex, Matrix, dan Pipeline. Ke depan, hasilnya diteruskan ke "Besaran penentu dan hubungan dasar peta dan kedudukan bahasan buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Grafika, Antarmuka, dan Multimedia, subbab ini menempati simpul yang menghubungkan peta dan kedudukan bahasan: grafika 3D: Vertex, Matrix, dan Pipeline dengan pakem Phong menaungi per piksel; Gouraud per verteks; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar peta dan kedudukan bahasan buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: grafika 3D: Vertex, Matrix, dan Pipeline. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok peta tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam peta dan kedudukan bahasan: grafika 3D: Vertex, Matrix, dan Pipeline</li>
    <li>Pokok hubungan dasar peta pada subbab ini</li>
    <li>Pokok kedudukan bahasan buku ini pada subbab ini</li>
    <li>Kerangka: Lumen Unreal Engine 5 mendekati iluminasi global; kerangka kerja terkait: Phong menaungi per piksel; Gouraud per verteks</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: peta dan kedudukan bahasan buku ini dipahami mengikuti pakem kelompok Grafika Komputer dan Rendering — pipeline hibrida meraster visibilitas utama, meray efek pilihan. Unsur istilah yang menyusunnya (peta; kedudukan bahasan buku ini) diurai lebih dulu, sebab kekeliruan pada peta dan kedudukan bahasan: grafika 3D: Vertex, Matrix, dan Pipeline umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada peta dan kedudukan bahasan buku ini bertumpu pada pakem kelompok ini: rendering tertunda memisahkan geometri dan pencahayaan (G-buffer). Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal peta dan kedudukan bahasan buku ini dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi peta dan kedudukan bahasan: grafika 3D: Vertex, Matrix, dan Pipeline diambil kasus yang memuat peta, lalu peta dan kedudukan bahasan buku ini dikerjakan mengikuti pakem Phong menaungi per piksel; Gouraud per verteks sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data peta dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga peta dan kedudukan bahasan buku ini harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam peta dan kedudukan bahasan: grafika 3D: Vertex, Matrix, dan Pipeline. Ruang subbab sebelumnya ("Pengertian peta dan kedudukan bahasan buku ini dan kedudukannya dalam bab ini") dan subbab berikutnya ("Bukti, data, dan contoh pendukung peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian peta dan kedudukan bahasan buku ini dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, peta dan kedudukan bahasan buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung peta dan kedudukan bahasan buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Grafika, Antarmuka, dan Multimedia, subbab ini menempati simpul yang menghubungkan peta dan kedudukan bahasan: grafika 3D: Vertex, Matrix, dan Pipeline dengan pakem Lumen Unreal Engine 5 mendekati iluminasi global; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada peta dan kedudukan bahasan buku ini, kekeliruan khas pembaca adalah tertukar antara peta dan kedudukan bahasan buku ini, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>C. Bukti, data, dan contoh pendukung peta dan kedudukan bahasan buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: grafika 3D: Vertex, Matrix, dan Pipeline. Pada akhir subbab, pembaca sanggup membedakan peta dari kedudukan bahasan buku ini dan memilih pendekatan yang tepat untuk masing-masing di dalam peta dan kedudukan bahasan: grafika 3D: Vertex, Matrix, dan Pipeline.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam peta dan kedudukan bahasan: grafika 3D: Vertex, Matrix, dan Pipeline</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung peta pada subbab ini</li>
    <li>Kerangka: Phong menaungi per piksel; Gouraud per verteks; kerangka kerja terkait: Lumen Unreal Engine 5 mendekati iluminasi global</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah peta dan kedudukan bahasan buku ini, dibaca persis dalam pakem kelompok Grafika Komputer dan Rendering: pipeline hibrida meraster visibilitas utama, meray efek pilihan. Istilah penyusunnya — peta; kedudukan bahasan buku ini — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam peta dan kedudukan bahasan: grafika 3D: Vertex, Matrix, dan Pipeline. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: RT Cores Turing 2018 mempercepat ray tracing. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks peta dan kedudukan bahasan buku ini.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada peta dan kedudukan bahasan buku ini, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang peta dan kedudukan bahasan: grafika 3D: Vertex, Matrix, dan Pipeline yang memuat peta: diketahui dan ditanyakan ditulis lebih dulu, pakem Lumen Unreal Engine 5 mendekati iluminasi global diterapkan pada peta dan kedudukan bahasan buku ini baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada peta diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada peta dan kedudukan bahasan buku ini, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam peta dan kedudukan bahasan: grafika 3D: Vertex, Matrix, dan Pipeline. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar peta dan kedudukan bahasan buku ini") dan subbab berikutnya ("Penerapan peta dan kedudukan bahasan buku ini pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar peta dan kedudukan bahasan buku ini" sebagai bekal masuk; tanpa bekal itu, peta dan kedudukan bahasan buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan peta dan kedudukan bahasan buku ini pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Grafika, Antarmuka, dan Multimedia, pokok ini bertumpu pada pakem Phong menaungi per piksel; Gouraud per verteks dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>D. Penerapan peta dan kedudukan bahasan buku ini pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: grafika 3D: Vertex, Matrix, dan Pipeline. Pada akhir subbab, pembaca sanggup membedakan peta dari kedudukan bahasan buku ini dan memilih pendekatan yang tepat untuk masing-masing di dalam peta dan kedudukan bahasan: grafika 3D: Vertex, Matrix, dan Pipeline.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan peta dalam peta dan kedudukan bahasan: grafika 3D: Vertex, Matrix, dan Pipeline</li>
    <li>Pokok kedudukan bahasan buku ini pada kasus nyata pada subbab ini</li>
    <li>Kerangka: rendering tertunda memisahkan geometri dan pencahayaan (G-buffer); kerangka kerja terkait: Phong menaungi per piksel; Gouraud per verteks</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti peta dan kedudukan bahasan buku ini sebagaimana dirumuskan pakem kelompok Grafika Komputer dan Rendering: pipeline hibrida meraster visibilitas utama, meray efek pilihan. Unsur istilah yang menyusunnya (peta; kedudukan bahasan buku ini) diurai lebih dulu, sebab kekeliruan pada peta dan kedudukan bahasan: grafika 3D: Vertex, Matrix, dan Pipeline umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur peta dan kedudukan bahasan buku ini diringkas oleh pakem kelompok berikut: Lumen Unreal Engine 5 mendekati iluminasi global. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi peta dan kedudukan bahasan buku ini pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus peta dari awal sampai akhir: rumusan soal, penerapan pakem anggaran 16,7 milidetik per bingkai untuk 60 fps pada peta dan kedudukan bahasan buku ini, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data peta yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang peta dan kedudukan bahasan buku ini dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam peta dan kedudukan bahasan: grafika 3D: Vertex, Matrix, dan Pipeline. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung peta dan kedudukan bahasan buku ini") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung peta dan kedudukan bahasan buku ini" sebagai bekal masuk; tanpa bekal itu, peta dan kedudukan bahasan buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan peta dan kedudukan bahasan buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Grafika, Antarmuka, dan Multimedia ditopang oleh pakem rendering tertunda memisahkan geometri dan pencahayaan (G-buffer); dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil peta dan kedudukan bahasan buku ini sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada peta dan kedudukan bahasan buku ini rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam peta dan kedudukan bahasan: grafika 3D: Vertex, Matrix, dan Pipeline. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem Lumen Unreal Engine 5 mendekati iluminasi global, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>E. Teknik pengukuran yang terkait dengan peta dan kedudukan bahasan buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: grafika 3D: Vertex, Matrix, dan Pipeline. Pada akhir subbab, pembaca sanggup membedakan peta dari kedudukan bahasan buku ini dan memilih pendekatan yang tepat untuk masing-masing di dalam peta dan kedudukan bahasan: grafika 3D: Vertex, Matrix, dan Pipeline.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan peta dalam peta dan kedudukan bahasan: grafika 3D: Vertex, Matrix, dan Pipeline</li>
    <li>Pokok kedudukan bahasan buku ini pada subbab ini</li>
    <li>Kerangka: RT Cores Turing 2018 mempercepat ray tracing; kerangka kerja terkait: rendering tertunda memisahkan geometri dan pencahayaan (G-buffer)</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti peta dan kedudukan bahasan buku ini sebagaimana dirumuskan pakem kelompok Grafika Komputer dan Rendering: pipeline hibrida meraster visibilitas utama, meray efek pilihan. Istilah penyusunnya — peta; kedudukan bahasan buku ini — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam peta dan kedudukan bahasan: grafika 3D: Vertex, Matrix, dan Pipeline. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur peta dan kedudukan bahasan buku ini diringkas oleh pakem kelompok berikut: Phong menaungi per piksel; Gouraud per verteks. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi peta dan kedudukan bahasan buku ini pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus peta dari awal sampai akhir: rumusan soal, penerapan pakem anggaran 16,7 milidetik per bingkai untuk 60 fps pada peta dan kedudukan bahasan buku ini, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data peta yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang peta dan kedudukan bahasan buku ini dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam peta dan kedudukan bahasan: grafika 3D: Vertex, Matrix, dan Pipeline. Ruang subbab sebelumnya ("Penerapan peta dan kedudukan bahasan buku ini pada kasus nyata") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan peta dan kedudukan bahasan buku ini pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, peta dan kedudukan bahasan buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam peta dan kedudukan bahasan buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Grafika, Antarmuka, dan Multimedia ditopang oleh pakem RT Cores Turing 2018 mempercepat ray tracing; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil peta dan kedudukan bahasan buku ini sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada peta dan kedudukan bahasan buku ini rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam peta dan kedudukan bahasan: grafika 3D: Vertex, Matrix, dan Pipeline. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem Phong menaungi per piksel; Gouraud per verteks, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>F. Perbandingan dengan pendekatan lain dalam peta dan kedudukan bahasan buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: grafika 3D: Vertex, Matrix, dan Pipeline. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai peta — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam peta dalam peta dan kedudukan bahasan: grafika 3D: Vertex, Matrix, dan Pipeline</li>
    <li>Pokok kedudukan bahasan buku ini pada subbab ini</li>
    <li>Kerangka: RT Cores Turing 2018 mempercepat ray tracing; dimensi hitung terkait: pipeline hibrida meraster visibilitas utama, meray efek pilihan</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: peta dan kedudukan bahasan buku ini dipahami mengikuti pakem kelompok Grafika Komputer dan Rendering — pipeline hibrida meraster visibilitas utama, meray efek pilihan. Istilah penyusunnya — peta; kedudukan bahasan buku ini — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam peta dan kedudukan bahasan: grafika 3D: Vertex, Matrix, dan Pipeline. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada peta dan kedudukan bahasan buku ini bertumpu pada pakem kelompok ini: rendering tertunda memisahkan geometri dan pencahayaan (G-buffer). Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal peta dan kedudukan bahasan buku ini dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi peta dan kedudukan bahasan: grafika 3D: Vertex, Matrix, dan Pipeline diambil kasus yang memuat peta, lalu peta dan kedudukan bahasan buku ini dikerjakan mengikuti pakem RT Cores Turing 2018 mempercepat ray tracing sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data peta dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga peta dan kedudukan bahasan buku ini harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam peta dan kedudukan bahasan: grafika 3D: Vertex, Matrix, dan Pipeline. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan peta dan kedudukan bahasan buku ini" sebagai bekal masuk; tanpa bekal itu, peta dan kedudukan bahasan buku ini kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal peta dan kedudukan bahasan: grafika 3D: Vertex, Matrix, dan Pipeline untuk dipakai pada bab berikutnya, "Perbandingan pendekatan dalam memahami z-buffer)". Dalam susunan cabang Grafika, Antarmuka, dan Multimedia, subbab ini menempati simpul yang menghubungkan peta dan kedudukan bahasan: grafika 3D: Vertex, Matrix, dan Pipeline dengan pakem Phong menaungi per piksel; Gouraud per verteks; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 2: Perbandingan pendekatan dalam memahami z-buffer)</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Grafika 3D: Vertex, Matrix, dan Pipeline" (Bidang Ilmu Komputer, cabang Grafika, Antarmuka, dan Multimedia, kelompok Grafika Komputer dan Rendering). Isi bab bergerak melalui mekanisme z-buffer) langkah demi langkah; Bukti, data, dan contoh pendukung z-buffer); Penerapan z-buffer) pada kasus nyata; Batas keabsahan dan kegagalan model z-buffer). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan perbandingan pendekatan dalam memahami z-buffer) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Mekanisme z-buffer) langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan z-buffer) secara tepat dalam rangkaian perbandingan pendekatan dalam memahami z-buffer). Pada akhir subbab, pembaca sanggup membedakan z-buffer) dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam perbandingan pendekatan dalam memahami z-buffer).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme z-buffer) langkah demi langkah dalam perbandingan pendekatan dalam memahami z-buffer)</li>
    <li>Kerangka: RT Cores Turing 2018 mempercepat ray tracing; kerangka kerja terkait: rendering tertunda memisahkan geometri dan pencahayaan (G-buffer)</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: z-buffer) dipahami mengikuti pakem kelompok Grafika Komputer dan Rendering — Phong menaungi per piksel; Gouraud per verteks. Istilah penyusunnya — z-buffer) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam perbandingan pendekatan dalam memahami z-buffer). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada z-buffer) bertumpu pada pakem kelompok ini: pipeline hibrida meraster visibilitas utama, meray efek pilihan. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal z-buffer) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi perbandingan pendekatan dalam memahami z-buffer) diambil kasus yang memuat z-buffer), lalu z-buffer) dikerjakan mengikuti pakem anggaran 16,7 milidetik per bingkai untuk 60 fps sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data z-buffer) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga z-buffer) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam perbandingan pendekatan dalam memahami z-buffer). Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung z-buffer)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, z-buffer) meletakkan bekal bagi seluruh rangkaian perbandingan pendekatan dalam memahami z-buffer). Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung z-buffer)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Grafika, Antarmuka, dan Multimedia, subbab ini menempati simpul yang menghubungkan perbandingan pendekatan dalam memahami z-buffer) dengan pakem RT Cores Turing 2018 mempercepat ray tracing; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada z-buffer), kekeliruan khas pembaca adalah tertukar antara z-buffer) dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung z-buffer)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan z-buffer) secara tepat dalam rangkaian perbandingan pendekatan dalam memahami z-buffer). Pada akhir subbab, pembaca sanggup membedakan z-buffer) dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam perbandingan pendekatan dalam memahami z-buffer).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam perbandingan pendekatan dalam memahami z-buffer)</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung z-buffer) pada subbab ini</li>
    <li>Kerangka: RT Cores Turing 2018 mempercepat ray tracing; dimensi hitung terkait: pipeline hibrida meraster visibilitas utama, meray efek pilihan</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah z-buffer), dibaca persis dalam pakem kelompok Grafika Komputer dan Rendering: RT Cores Turing 2018 mempercepat ray tracing. Pembaca dikenalkan pada kosakata pokoknya — z-buffer) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di perbandingan pendekatan dalam memahami z-buffer), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: anggaran 16,7 milidetik per bingkai untuk 60 fps. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks z-buffer).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada z-buffer), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang perbandingan pendekatan dalam memahami z-buffer) yang memuat z-buffer): diketahui dan ditanyakan ditulis lebih dulu, pakem pipeline hibrida meraster visibilitas utama, meray efek pilihan diterapkan pada z-buffer) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada z-buffer) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada z-buffer), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam perbandingan pendekatan dalam memahami z-buffer). Ruang subbab sebelumnya ("Mekanisme z-buffer) langkah demi langkah") dan subbab berikutnya ("Penerapan z-buffer) pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme z-buffer) langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, z-buffer) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan z-buffer) pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Grafika, Antarmuka, dan Multimedia, pokok ini bertumpu pada pakem Lumen Unreal Engine 5 mendekati iluminasi global dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>C. Penerapan z-buffer) pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan z-buffer) secara tepat dalam rangkaian perbandingan pendekatan dalam memahami z-buffer). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai z-buffer) — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan z-buffer) pada kasus nyata dalam perbandingan pendekatan dalam memahami z-buffer)</li>
    <li>Kerangka: rendering tertunda memisahkan geometri dan pencahayaan (G-buffer); dimensi hitung terkait: Lumen Unreal Engine 5 mendekati iluminasi global</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah z-buffer), dibaca persis dalam pakem kelompok Grafika Komputer dan Rendering: Phong menaungi per piksel; Gouraud per verteks. Unsur istilah yang menyusunnya (z-buffer)) diurai lebih dulu, sebab kekeliruan pada perbandingan pendekatan dalam memahami z-buffer) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: pipeline hibrida meraster visibilitas utama, meray efek pilihan. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks z-buffer).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada z-buffer), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang perbandingan pendekatan dalam memahami z-buffer) yang memuat z-buffer): diketahui dan ditanyakan ditulis lebih dulu, pakem Lumen Unreal Engine 5 mendekati iluminasi global diterapkan pada z-buffer) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada z-buffer) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada z-buffer), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini perbandingan pendekatan dalam memahami z-buffer) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung z-buffer)") dan subbab berikutnya ("Batas keabsahan dan kegagalan model z-buffer)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung z-buffer)" sebagai bekal masuk; tanpa bekal itu, z-buffer) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model z-buffer)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Grafika, Antarmuka, dan Multimedia, pokok ini bertumpu pada pakem anggaran 16,7 milidetik per bingkai untuk 60 fps dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada z-buffer) ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (pipeline hibrida meraster visibilitas utama, meray efek pilihan); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>D. Batas keabsahan dan kegagalan model z-buffer)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan z-buffer) secara tepat dalam rangkaian perbandingan pendekatan dalam memahami z-buffer). Pada akhir subbab, pembaca sanggup membedakan z-buffer) dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam perbandingan pendekatan dalam memahami z-buffer).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam perbandingan pendekatan dalam memahami z-buffer)</li>
    <li>Pokok kegagalan model z-buffer) pada subbab ini</li>
    <li>Kerangka: pipeline hibrida meraster visibilitas utama, meray efek pilihan; dimensi hitung terkait: anggaran 16,7 milidetik per bingkai untuk 60 fps</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah z-buffer), dibaca persis dalam pakem kelompok Grafika Komputer dan Rendering: Phong menaungi per piksel; Gouraud per verteks. Pembaca dikenalkan pada kosakata pokoknya — z-buffer) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di perbandingan pendekatan dalam memahami z-buffer), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: rendering tertunda memisahkan geometri dan pencahayaan (G-buffer). Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks z-buffer).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada z-buffer), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang perbandingan pendekatan dalam memahami z-buffer) yang memuat z-buffer): diketahui dan ditanyakan ditulis lebih dulu, pakem Lumen Unreal Engine 5 mendekati iluminasi global diterapkan pada z-buffer) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada z-buffer) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada z-buffer), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam perbandingan pendekatan dalam memahami z-buffer). Ruang subbab sebelumnya ("Penerapan z-buffer) pada kasus nyata") dan subbab berikutnya ("Pertanyaan terbuka terkait z-buffer)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan z-buffer) pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, z-buffer) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait z-buffer)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Grafika, Antarmuka, dan Multimedia, pokok ini bertumpu pada pakem RT Cores Turing 2018 mempercepat ray tracing dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>E. Pertanyaan terbuka terkait z-buffer)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan z-buffer) secara tepat dalam rangkaian perbandingan pendekatan dalam memahami z-buffer). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok z-buffer) tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait z-buffer) dalam perbandingan pendekatan dalam memahami z-buffer)</li>
    <li>Kerangka: anggaran 16,7 milidetik per bingkai untuk 60 fps; dimensi hitung terkait: RT Cores Turing 2018 mempercepat ray tracing</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: z-buffer) dipahami mengikuti pakem kelompok Grafika Komputer dan Rendering — Lumen Unreal Engine 5 mendekati iluminasi global. Istilah penyusunnya — z-buffer) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam perbandingan pendekatan dalam memahami z-buffer). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada z-buffer) bertumpu pada pakem kelompok ini: rendering tertunda memisahkan geometri dan pencahayaan (G-buffer). Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal z-buffer) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi perbandingan pendekatan dalam memahami z-buffer) diambil kasus yang memuat z-buffer), lalu z-buffer) dikerjakan mengikuti pakem Phong menaungi per piksel; Gouraud per verteks sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data z-buffer) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga z-buffer) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam perbandingan pendekatan dalam memahami z-buffer). Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model z-buffer)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model z-buffer)" sebagai bekal masuk; tanpa bekal itu, z-buffer) kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal perbandingan pendekatan dalam memahami z-buffer) untuk dipakai pada bab berikutnya, "Bukti dan data mengenai depth buffer". Dalam susunan cabang Grafika, Antarmuka, dan Multimedia, subbab ini menempati simpul yang menghubungkan perbandingan pendekatan dalam memahami z-buffer) dengan pakem RT Cores Turing 2018 mempercepat ray tracing; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 3: Bukti dan data mengenai depth buffer</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Grafika 3D: Vertex, Matrix, dan Pipeline" (Bidang Ilmu Komputer, cabang Grafika, Antarmuka, dan Multimedia, kelompok Grafika Komputer dan Rendering). Isi bab bergerak melalui pertanyaan terbuka terkait depth buffer; Sejarah singkat pemahaman tentang depth buffer; Teknik pengukuran yang terkait dengan depth buffer; Perbandingan dengan pendekatan lain dalam depth buffer. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan bukti dan data mengenai depth buffer sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pertanyaan terbuka terkait depth buffer</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan depth buffer secara tepat dalam rangkaian bukti dan data mengenai depth buffer. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil depth buffer dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait depth buffer dalam bukti dan data mengenai depth buffer</li>
    <li>Kerangka: pipeline hibrida meraster visibilitas utama, meray efek pilihan; kerangka kerja terkait: Lumen Unreal Engine 5 mendekati iluminasi global</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah depth buffer, dibaca persis dalam pakem kelompok Grafika Komputer dan Rendering: anggaran 16,7 milidetik per bingkai untuk 60 fps. Istilah penyusunnya — depth buffer — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam bukti dan data mengenai depth buffer. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: rendering tertunda memisahkan geometri dan pencahayaan (G-buffer). Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks depth buffer.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada depth buffer, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang bukti dan data mengenai depth buffer yang memuat depth buffer: diketahui dan ditanyakan ditulis lebih dulu, pakem RT Cores Turing 2018 mempercepat ray tracing diterapkan pada depth buffer baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada depth buffer diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada depth buffer, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam bukti dan data mengenai depth buffer. Ruang subbab berikutnya ("Sejarah singkat pemahaman tentang depth buffer") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, depth buffer meletakkan bekal bagi seluruh rangkaian bukti dan data mengenai depth buffer. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang depth buffer", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Grafika, Antarmuka, dan Multimedia, pokok ini bertumpu pada pakem pipeline hibrida meraster visibilitas utama, meray efek pilihan dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>B. Sejarah singkat pemahaman tentang depth buffer</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan depth buffer secara tepat dalam rangkaian bukti dan data mengenai depth buffer. Pada akhir subbab, pembaca sanggup membedakan depth buffer dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam bukti dan data mengenai depth buffer.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang depth buffer dalam bukti dan data mengenai depth buffer</li>
    <li>Kerangka: Phong menaungi per piksel; Gouraud per verteks; dimensi hitung terkait: pipeline hibrida meraster visibilitas utama, meray efek pilihan</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: depth buffer dipahami mengikuti pakem kelompok Grafika Komputer dan Rendering — pipeline hibrida meraster visibilitas utama, meray efek pilihan. Unsur istilah yang menyusunnya (depth buffer) diurai lebih dulu, sebab kekeliruan pada bukti dan data mengenai depth buffer umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada depth buffer bertumpu pada pakem kelompok ini: RT Cores Turing 2018 mempercepat ray tracing. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal depth buffer dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi bukti dan data mengenai depth buffer diambil kasus yang memuat depth buffer, lalu depth buffer dikerjakan mengikuti pakem Phong menaungi per piksel; Gouraud per verteks sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data depth buffer dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga depth buffer harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam bukti dan data mengenai depth buffer. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait depth buffer") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan depth buffer") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait depth buffer" sebagai bekal masuk; tanpa bekal itu, depth buffer kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan depth buffer", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Grafika, Antarmuka, dan Multimedia, subbab ini menempati simpul yang menghubungkan bukti dan data mengenai depth buffer dengan pakem rendering tertunda memisahkan geometri dan pencahayaan (G-buffer); menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>C. Teknik pengukuran yang terkait dengan depth buffer</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan depth buffer secara tepat dalam rangkaian bukti dan data mengenai depth buffer. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai depth buffer — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan depth buffer dalam bukti dan data mengenai depth buffer</li>
    <li>Kerangka: Lumen Unreal Engine 5 mendekati iluminasi global; dimensi hitung terkait: rendering tertunda memisahkan geometri dan pencahayaan (G-buffer)</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti depth buffer sebagaimana dirumuskan pakem kelompok Grafika Komputer dan Rendering: rendering tertunda memisahkan geometri dan pencahayaan (G-buffer). Pembaca dikenalkan pada kosakata pokoknya — depth buffer — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di bukti dan data mengenai depth buffer, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur depth buffer diringkas oleh pakem kelompok berikut: pipeline hibrida meraster visibilitas utama, meray efek pilihan. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi depth buffer pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus depth buffer dari awal sampai akhir: rumusan soal, penerapan pakem anggaran 16,7 milidetik per bingkai untuk 60 fps pada depth buffer, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data depth buffer yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang depth buffer dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini bukti dan data mengenai depth buffer dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang depth buffer") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam depth buffer") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang depth buffer" sebagai bekal masuk; tanpa bekal itu, depth buffer kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam depth buffer", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Grafika, Antarmuka, dan Multimedia ditopang oleh pakem RT Cores Turing 2018 mempercepat ray tracing; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil depth buffer sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada depth buffer rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam bukti dan data mengenai depth buffer. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem pipeline hibrida meraster visibilitas utama, meray efek pilihan, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>D. Perbandingan dengan pendekatan lain dalam depth buffer</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan depth buffer secara tepat dalam rangkaian bukti dan data mengenai depth buffer. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai depth buffer — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam depth buffer dalam bukti dan data mengenai depth buffer</li>
    <li>Kerangka: rendering tertunda memisahkan geometri dan pencahayaan (G-buffer); kerangka kerja terkait: Phong menaungi per piksel; Gouraud per verteks</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah depth buffer, dibaca persis dalam pakem kelompok Grafika Komputer dan Rendering: Lumen Unreal Engine 5 mendekati iluminasi global. Pembaca dikenalkan pada kosakata pokoknya — depth buffer — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di bukti dan data mengenai depth buffer, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: rendering tertunda memisahkan geometri dan pencahayaan (G-buffer). Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks depth buffer.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada depth buffer, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang bukti dan data mengenai depth buffer yang memuat depth buffer: diketahui dan ditanyakan ditulis lebih dulu, pakem pipeline hibrida meraster visibilitas utama, meray efek pilihan diterapkan pada depth buffer baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada depth buffer diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada depth buffer, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam bukti dan data mengenai depth buffer. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan depth buffer") dan subbab berikutnya ("Sintesis sementara mengenai depth buffer") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan depth buffer" sebagai bekal masuk; tanpa bekal itu, depth buffer kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai depth buffer", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Grafika, Antarmuka, dan Multimedia, pokok ini bertumpu pada pakem anggaran 16,7 milidetik per bingkai untuk 60 fps dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>E. Sintesis sementara mengenai depth buffer</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan depth buffer secara tepat dalam rangkaian bukti dan data mengenai depth buffer. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok depth buffer tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai depth buffer dalam bukti dan data mengenai depth buffer</li>
    <li>Kerangka: pipeline hibrida meraster visibilitas utama, meray efek pilihan; kerangka kerja terkait: Lumen Unreal Engine 5 mendekati iluminasi global</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah depth buffer, dibaca persis dalam pakem kelompok Grafika Komputer dan Rendering: pipeline hibrida meraster visibilitas utama, meray efek pilihan. Unsur istilah yang menyusunnya (depth buffer) diurai lebih dulu, sebab kekeliruan pada bukti dan data mengenai depth buffer umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: rendering tertunda memisahkan geometri dan pencahayaan (G-buffer). Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks depth buffer.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada depth buffer, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang bukti dan data mengenai depth buffer yang memuat depth buffer: diketahui dan ditanyakan ditulis lebih dulu, pakem anggaran 16,7 milidetik per bingkai untuk 60 fps diterapkan pada depth buffer baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada depth buffer diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada depth buffer, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini bukti dan data mengenai depth buffer dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam depth buffer") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Perbandingan dengan pendekatan lain dalam depth buffer" sebagai bekal masuk; tanpa bekal itu, depth buffer kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal bukti dan data mengenai depth buffer untuk dipakai pada bab berikutnya, "Studi kasus: grafika 3D (vertex, matrix 4x4: model, view, projection pada sistem nyata". Pada peta cabang Grafika, Antarmuka, dan Multimedia, pokok ini bertumpu pada pakem Lumen Unreal Engine 5 mendekati iluminasi global dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 4: Studi kasus: grafika 3D (vertex, matrix 4x4: model, view, projection pada sistem nyata</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Grafika 3D: Vertex, Matrix, dan Pipeline" (Bidang Ilmu Komputer, cabang Grafika, Antarmuka, dan Multimedia, kelompok Grafika Komputer dan Rendering). Isi bab bergerak melalui pengertian grafika 3D (vertex, matrix 4x4: model, view, projection dan kedudukannya dalam bab ini; Mekanisme grafika 3D (vertex, matrix 4x4: model, view, projection langkah demi langkah; Bukti, data, dan contoh pendukung grafika 3D (vertex, matrix 4x4: model, view, projection; Batas keabsahan dan kegagalan model grafika 3D (vertex, matrix 4x4: model, view, projection. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan studi kasus: grafika 3D (vertex, matrix 4x4: model, view, projection pada sistem nyata sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian grafika 3D (vertex, matrix 4x4: model, view, projection dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan grafika 3D (vertex, matrix 4x4: model, view, projection secara tepat dalam rangkaian studi kasus: grafika 3D (vertex, matrix 4x4: model, view, projection pada sistem nyata. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok grafika 3D (vertex tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian grafika 3D (vertex dalam studi kasus: grafika 3D (vertex, matrix 4x4: model, view, projection pada sistem nyata</li>
    <li>Pokok matrix 4x4: model pada subbab ini</li>
    <li>Pokok view pada subbab ini</li>
    <li>Kerangka: Lumen Unreal Engine 5 mendekati iluminasi global; dimensi hitung terkait: Phong menaungi per piksel; Gouraud per verteks</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah grafika 3D (vertex, matrix 4x4: model, view, projection, dibaca persis dalam pakem kelompok Grafika Komputer dan Rendering: pipeline hibrida meraster visibilitas utama, meray efek pilihan. Unsur istilah yang menyusunnya (grafika 3D (vertex; matrix 4x4: model; view) diurai lebih dulu, sebab kekeliruan pada studi kasus: grafika 3D (vertex, matrix 4x4: model, view, projection pada sistem nyata umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: Lumen Unreal Engine 5 mendekati iluminasi global. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks grafika 3D (vertex, matrix 4x4: model, view, projection.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada grafika 3D (vertex, matrix 4x4: model, view, projection, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang studi kasus: grafika 3D (vertex, matrix 4x4: model, view, projection pada sistem nyata yang memuat grafika 3D (vertex: diketahui dan ditanyakan ditulis lebih dulu, pakem Phong menaungi per piksel; Gouraud per verteks diterapkan pada grafika 3D (vertex, matrix 4x4: model, view, projection baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada grafika 3D (vertex diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada grafika 3D (vertex, matrix 4x4: model, view, projection, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam studi kasus: grafika 3D (vertex, matrix 4x4: model, view, projection pada sistem nyata. Ruang subbab berikutnya ("Mekanisme grafika 3D (vertex, matrix 4x4: model, view, projection langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, grafika 3D (vertex, matrix 4x4: model, view, projection meletakkan bekal bagi seluruh rangkaian studi kasus: grafika 3D (vertex, matrix 4x4: model, view, projection pada sistem nyata. Ke depan, hasilnya diteruskan ke "Mekanisme grafika 3D (vertex, matrix 4x4: model, view, projection langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Grafika, Antarmuka, dan Multimedia, pokok ini bertumpu pada pakem anggaran 16,7 milidetik per bingkai untuk 60 fps dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>B. Mekanisme grafika 3D (vertex, matrix 4x4: model, view, projection langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan grafika 3D (vertex, matrix 4x4: model, view, projection secara tepat dalam rangkaian studi kasus: grafika 3D (vertex, matrix 4x4: model, view, projection pada sistem nyata. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil grafika 3D (vertex dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme grafika 3D (vertex dalam studi kasus: grafika 3D (vertex, matrix 4x4: model, view, projection pada sistem nyata</li>
    <li>Pokok matrix 4x4: model pada subbab ini</li>
    <li>Pokok view pada subbab ini</li>
    <li>Kerangka: rendering tertunda memisahkan geometri dan pencahayaan (G-buffer); kerangka kerja terkait: Phong menaungi per piksel; Gouraud per verteks</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: grafika 3D (vertex, matrix 4x4: model, view, projection dipahami mengikuti pakem kelompok Grafika Komputer dan Rendering — Phong menaungi per piksel; Gouraud per verteks. Unsur istilah yang menyusunnya (grafika 3D (vertex; matrix 4x4: model; view) diurai lebih dulu, sebab kekeliruan pada studi kasus: grafika 3D (vertex, matrix 4x4: model, view, projection pada sistem nyata umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada grafika 3D (vertex, matrix 4x4: model, view, projection bertumpu pada pakem kelompok ini: rendering tertunda memisahkan geometri dan pencahayaan (G-buffer). Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal grafika 3D (vertex, matrix 4x4: model, view, projection dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi studi kasus: grafika 3D (vertex, matrix 4x4: model, view, projection pada sistem nyata diambil kasus yang memuat grafika 3D (vertex, lalu grafika 3D (vertex, matrix 4x4: model, view, projection dikerjakan mengikuti pakem RT Cores Turing 2018 mempercepat ray tracing sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data grafika 3D (vertex dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga grafika 3D (vertex, matrix 4x4: model, view, projection harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam studi kasus: grafika 3D (vertex, matrix 4x4: model, view, projection pada sistem nyata. Ruang subbab sebelumnya ("Pengertian grafika 3D (vertex, matrix 4x4: model, view, projection dan kedudukannya dalam bab ini") dan subbab berikutnya ("Bukti, data, dan contoh pendukung grafika 3D (vertex, matrix 4x4: model, view, projection") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian grafika 3D (vertex, matrix 4x4: model, view, projection dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, grafika 3D (vertex, matrix 4x4: model, view, projection kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung grafika 3D (vertex, matrix 4x4: model, view, projection", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Grafika, Antarmuka, dan Multimedia, subbab ini menempati simpul yang menghubungkan studi kasus: grafika 3D (vertex, matrix 4x4: model, view, projection pada sistem nyata dengan pakem Lumen Unreal Engine 5 mendekati iluminasi global; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada grafika 3D (vertex, matrix 4x4: model, view, projection, kekeliruan khas pembaca adalah tertukar antara grafika 3D (vertex dan matrix 4x4: model, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>C. Bukti, data, dan contoh pendukung grafika 3D (vertex, matrix 4x4: model, view, projection</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan grafika 3D (vertex, matrix 4x4: model, view, projection secara tepat dalam rangkaian studi kasus: grafika 3D (vertex, matrix 4x4: model, view, projection pada sistem nyata. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil grafika 3D (vertex dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam studi kasus: grafika 3D (vertex, matrix 4x4: model, view, projection pada sistem nyata</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung grafika 3D (vertex pada subbab ini</li>
    <li>Kerangka: rendering tertunda memisahkan geometri dan pencahayaan (G-buffer); dimensi hitung terkait: RT Cores Turing 2018 mempercepat ray tracing</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti grafika 3D (vertex, matrix 4x4: model, view, projection sebagaimana dirumuskan pakem kelompok Grafika Komputer dan Rendering: RT Cores Turing 2018 mempercepat ray tracing. Istilah penyusunnya — grafika 3D (vertex; matrix 4x4: model; view — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam studi kasus: grafika 3D (vertex, matrix 4x4: model, view, projection pada sistem nyata. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur grafika 3D (vertex, matrix 4x4: model, view, projection diringkas oleh pakem kelompok berikut: rendering tertunda memisahkan geometri dan pencahayaan (G-buffer). Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi grafika 3D (vertex, matrix 4x4: model, view, projection pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus grafika 3D (vertex dari awal sampai akhir: rumusan soal, penerapan pakem Lumen Unreal Engine 5 mendekati iluminasi global pada grafika 3D (vertex, matrix 4x4: model, view, projection, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data grafika 3D (vertex yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang grafika 3D (vertex, matrix 4x4: model, view, projection dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam studi kasus: grafika 3D (vertex, matrix 4x4: model, view, projection pada sistem nyata. Ruang subbab sebelumnya ("Mekanisme grafika 3D (vertex, matrix 4x4: model, view, projection langkah demi langkah") dan subbab berikutnya ("Batas keabsahan dan kegagalan model grafika 3D (vertex, matrix 4x4: model, view, projection") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme grafika 3D (vertex, matrix 4x4: model, view, projection langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, grafika 3D (vertex, matrix 4x4: model, view, projection kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model grafika 3D (vertex, matrix 4x4: model, view, projection", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Grafika, Antarmuka, dan Multimedia ditopang oleh pakem anggaran 16,7 milidetik per bingkai untuk 60 fps; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil grafika 3D (vertex, matrix 4x4: model, view, projection sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>D. Batas keabsahan dan kegagalan model grafika 3D (vertex, matrix 4x4: model, view, projection</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan grafika 3D (vertex, matrix 4x4: model, view, projection secara tepat dalam rangkaian studi kasus: grafika 3D (vertex, matrix 4x4: model, view, projection pada sistem nyata. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai grafika 3D (vertex — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam studi kasus: grafika 3D (vertex, matrix 4x4: model, view, projection pada sistem nyata</li>
    <li>Pokok kegagalan model grafika 3D (vertex pada subbab ini</li>
    <li>Pokok matrix 4x4: model pada subbab ini</li>
    <li>Kerangka: RT Cores Turing 2018 mempercepat ray tracing; dimensi hitung terkait: Phong menaungi per piksel; Gouraud per verteks</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti grafika 3D (vertex, matrix 4x4: model, view, projection sebagaimana dirumuskan pakem kelompok Grafika Komputer dan Rendering: Lumen Unreal Engine 5 mendekati iluminasi global. Pembaca dikenalkan pada kosakata pokoknya — grafika 3D (vertex; matrix 4x4: model; view — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di studi kasus: grafika 3D (vertex, matrix 4x4: model, view, projection pada sistem nyata, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur grafika 3D (vertex, matrix 4x4: model, view, projection diringkas oleh pakem kelompok berikut: pipeline hibrida meraster visibilitas utama, meray efek pilihan. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi grafika 3D (vertex, matrix 4x4: model, view, projection pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus grafika 3D (vertex dari awal sampai akhir: rumusan soal, penerapan pakem anggaran 16,7 milidetik per bingkai untuk 60 fps pada grafika 3D (vertex, matrix 4x4: model, view, projection, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data grafika 3D (vertex yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang grafika 3D (vertex, matrix 4x4: model, view, projection dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam studi kasus: grafika 3D (vertex, matrix 4x4: model, view, projection pada sistem nyata. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung grafika 3D (vertex, matrix 4x4: model, view, projection") dan subbab berikutnya ("Salah tafsir yang lazim mengenai grafika 3D (vertex, matrix 4x4: model, view, projection") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung grafika 3D (vertex, matrix 4x4: model, view, projection" sebagai bekal masuk; tanpa bekal itu, grafika 3D (vertex, matrix 4x4: model, view, projection kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai grafika 3D (vertex, matrix 4x4: model, view, projection", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Grafika, Antarmuka, dan Multimedia ditopang oleh pakem Phong menaungi per piksel; Gouraud per verteks; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil grafika 3D (vertex, matrix 4x4: model, view, projection sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>E. Salah tafsir yang lazim mengenai grafika 3D (vertex, matrix 4x4: model, view, projection</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan grafika 3D (vertex, matrix 4x4: model, view, projection secara tepat dalam rangkaian studi kasus: grafika 3D (vertex, matrix 4x4: model, view, projection pada sistem nyata. Pada akhir subbab, pembaca sanggup membedakan grafika 3D (vertex dari matrix 4x4: model dan memilih pendekatan yang tepat untuk masing-masing di dalam studi kasus: grafika 3D (vertex, matrix 4x4: model, view, projection pada sistem nyata.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai grafika 3D (vertex dalam studi kasus: grafika 3D (vertex, matrix 4x4: model, view, projection pada sistem nyata</li>
    <li>Pokok matrix 4x4: model pada subbab ini</li>
    <li>Pokok view pada subbab ini</li>
    <li>Kerangka: Phong menaungi per piksel; Gouraud per verteks; kerangka kerja terkait: pipeline hibrida meraster visibilitas utama, meray efek pilihan</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti grafika 3D (vertex, matrix 4x4: model, view, projection sebagaimana dirumuskan pakem kelompok Grafika Komputer dan Rendering: rendering tertunda memisahkan geometri dan pencahayaan (G-buffer). Pembaca dikenalkan pada kosakata pokoknya — grafika 3D (vertex; matrix 4x4: model; view — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di studi kasus: grafika 3D (vertex, matrix 4x4: model, view, projection pada sistem nyata, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur grafika 3D (vertex, matrix 4x4: model, view, projection diringkas oleh pakem kelompok berikut: Phong menaungi per piksel; Gouraud per verteks. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi grafika 3D (vertex, matrix 4x4: model, view, projection pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus grafika 3D (vertex dari awal sampai akhir: rumusan soal, penerapan pakem Lumen Unreal Engine 5 mendekati iluminasi global pada grafika 3D (vertex, matrix 4x4: model, view, projection, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data grafika 3D (vertex yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang grafika 3D (vertex, matrix 4x4: model, view, projection dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam studi kasus: grafika 3D (vertex, matrix 4x4: model, view, projection pada sistem nyata. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model grafika 3D (vertex, matrix 4x4: model, view, projection") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam grafika 3D (vertex, matrix 4x4: model, view, projection") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model grafika 3D (vertex, matrix 4x4: model, view, projection" sebagai bekal masuk; tanpa bekal itu, grafika 3D (vertex, matrix 4x4: model, view, projection kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam grafika 3D (vertex, matrix 4x4: model, view, projection", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Grafika, Antarmuka, dan Multimedia ditopang oleh pakem pipeline hibrida meraster visibilitas utama, meray efek pilihan; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil grafika 3D (vertex, matrix 4x4: model, view, projection sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada grafika 3D (vertex, matrix 4x4: model, view, projection rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam studi kasus: grafika 3D (vertex, matrix 4x4: model, view, projection pada sistem nyata. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem Phong menaungi per piksel; Gouraud per verteks, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>F. Perbandingan dengan pendekatan lain dalam grafika 3D (vertex, matrix 4x4: model, view, projection</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan grafika 3D (vertex, matrix 4x4: model, view, projection secara tepat dalam rangkaian studi kasus: grafika 3D (vertex, matrix 4x4: model, view, projection pada sistem nyata. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai grafika 3D (vertex — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam grafika 3D (vertex dalam studi kasus: grafika 3D (vertex, matrix 4x4: model, view, projection pada sistem nyata</li>
    <li>Pokok matrix 4x4: model pada subbab ini</li>
    <li>Pokok view pada subbab ini</li>
    <li>Kerangka: Lumen Unreal Engine 5 mendekati iluminasi global; kerangka kerja terkait: Phong menaungi per piksel; Gouraud per verteks</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti grafika 3D (vertex, matrix 4x4: model, view, projection sebagaimana dirumuskan pakem kelompok Grafika Komputer dan Rendering: anggaran 16,7 milidetik per bingkai untuk 60 fps. Istilah penyusunnya — grafika 3D (vertex; matrix 4x4: model; view — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam studi kasus: grafika 3D (vertex, matrix 4x4: model, view, projection pada sistem nyata. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur grafika 3D (vertex, matrix 4x4: model, view, projection diringkas oleh pakem kelompok berikut: rendering tertunda memisahkan geometri dan pencahayaan (G-buffer). Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi grafika 3D (vertex, matrix 4x4: model, view, projection pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus grafika 3D (vertex dari awal sampai akhir: rumusan soal, penerapan pakem RT Cores Turing 2018 mempercepat ray tracing pada grafika 3D (vertex, matrix 4x4: model, view, projection, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data grafika 3D (vertex yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang grafika 3D (vertex, matrix 4x4: model, view, projection dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini studi kasus: grafika 3D (vertex, matrix 4x4: model, view, projection pada sistem nyata dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai grafika 3D (vertex, matrix 4x4: model, view, projection") dan subbab berikutnya ("Sintesis sementara mengenai grafika 3D (vertex, matrix 4x4: model, view, projection") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai grafika 3D (vertex, matrix 4x4: model, view, projection" sebagai bekal masuk; tanpa bekal itu, grafika 3D (vertex, matrix 4x4: model, view, projection kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai grafika 3D (vertex, matrix 4x4: model, view, projection", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Grafika, Antarmuka, dan Multimedia ditopang oleh pakem Lumen Unreal Engine 5 mendekati iluminasi global; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil grafika 3D (vertex, matrix 4x4: model, view, projection sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>G. Sintesis sementara mengenai grafika 3D (vertex, matrix 4x4: model, view, projection</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan grafika 3D (vertex, matrix 4x4: model, view, projection secara tepat dalam rangkaian studi kasus: grafika 3D (vertex, matrix 4x4: model, view, projection pada sistem nyata. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai grafika 3D (vertex — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai grafika 3D (vertex dalam studi kasus: grafika 3D (vertex, matrix 4x4: model, view, projection pada sistem nyata</li>
    <li>Pokok matrix 4x4: model pada subbab ini</li>
    <li>Pokok view pada subbab ini</li>
    <li>Kerangka: pipeline hibrida meraster visibilitas utama, meray efek pilihan; kerangka kerja terkait: rendering tertunda memisahkan geometri dan pencahayaan (G-buffer)</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti grafika 3D (vertex, matrix 4x4: model, view, projection sebagaimana dirumuskan pakem kelompok Grafika Komputer dan Rendering: anggaran 16,7 milidetik per bingkai untuk 60 fps. Pembaca dikenalkan pada kosakata pokoknya — grafika 3D (vertex; matrix 4x4: model; view — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di studi kasus: grafika 3D (vertex, matrix 4x4: model, view, projection pada sistem nyata, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur grafika 3D (vertex, matrix 4x4: model, view, projection diringkas oleh pakem kelompok berikut: Lumen Unreal Engine 5 mendekati iluminasi global. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi grafika 3D (vertex, matrix 4x4: model, view, projection pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus grafika 3D (vertex dari awal sampai akhir: rumusan soal, penerapan pakem rendering tertunda memisahkan geometri dan pencahayaan (G-buffer) pada grafika 3D (vertex, matrix 4x4: model, view, projection, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data grafika 3D (vertex yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang grafika 3D (vertex, matrix 4x4: model, view, projection dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini studi kasus: grafika 3D (vertex, matrix 4x4: model, view, projection pada sistem nyata dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam grafika 3D (vertex, matrix 4x4: model, view, projection") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Perbandingan dengan pendekatan lain dalam grafika 3D (vertex, matrix 4x4: model, view, projection" sebagai bekal masuk; tanpa bekal itu, grafika 3D (vertex, matrix 4x4: model, view, projection kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal studi kasus: grafika 3D (vertex, matrix 4x4: model, view, projection pada sistem nyata untuk dipakai pada bab berikutnya, "Pendalaman: grafika 3D (vertex, matrix 4x4: model, view, projection". Kedudukan subbab ini pada cabang Grafika, Antarmuka, dan Multimedia ditopang oleh pakem pipeline hibrida meraster visibilitas utama, meray efek pilihan; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil grafika 3D (vertex, matrix 4x4: model, view, projection sebagai bahan mentahnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 5: Pendalaman: grafika 3D (vertex, matrix 4x4: model, view, projection</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Grafika 3D: Vertex, Matrix, dan Pipeline" (Bidang Ilmu Komputer, cabang Grafika, Antarmuka, dan Multimedia, kelompok Grafika Komputer dan Rendering). Isi bab bergerak melalui bukti, data, dan contoh pendukung grafika 3D (vertex, matrix 4x4: model, view, projection; Batas keabsahan dan kegagalan model grafika 3D (vertex, matrix 4x4: model, view, projection; Salah tafsir yang lazim mengenai grafika 3D (vertex, matrix 4x4: model, view, projection; Teknik pengukuran yang terkait dengan grafika 3D (vertex, matrix 4x4: model, view, projection. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan pendalaman: grafika 3D (vertex, matrix 4x4: model, view, projection sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Bukti, data, dan contoh pendukung grafika 3D (vertex, matrix 4x4: model, view, projection</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan grafika 3D (vertex, matrix 4x4: model, view, projection secara tepat dalam rangkaian pendalaman: grafika 3D (vertex, matrix 4x4: model, view, projection. Pada akhir subbab, pembaca sanggup membedakan grafika 3D (vertex dari matrix 4x4: model dan memilih pendekatan yang tepat untuk masing-masing di dalam pendalaman: grafika 3D (vertex, matrix 4x4: model, view, projection.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam pendalaman: grafika 3D (vertex, matrix 4x4: model, view, projection</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung grafika 3D (vertex pada subbab ini</li>
    <li>Kerangka: RT Cores Turing 2018 mempercepat ray tracing; kerangka kerja terkait: Phong menaungi per piksel; Gouraud per verteks</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah grafika 3D (vertex, matrix 4x4: model, view, projection, dibaca persis dalam pakem kelompok Grafika Komputer dan Rendering: Lumen Unreal Engine 5 mendekati iluminasi global. Pembaca dikenalkan pada kosakata pokoknya — grafika 3D (vertex; matrix 4x4: model; view — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di pendalaman: grafika 3D (vertex, matrix 4x4: model, view, projection, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: pipeline hibrida meraster visibilitas utama, meray efek pilihan. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks grafika 3D (vertex, matrix 4x4: model, view, projection.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada grafika 3D (vertex, matrix 4x4: model, view, projection, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang pendalaman: grafika 3D (vertex, matrix 4x4: model, view, projection yang memuat grafika 3D (vertex: diketahui dan ditanyakan ditulis lebih dulu, pakem anggaran 16,7 milidetik per bingkai untuk 60 fps diterapkan pada grafika 3D (vertex, matrix 4x4: model, view, projection baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada grafika 3D (vertex diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada grafika 3D (vertex, matrix 4x4: model, view, projection, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini pendalaman: grafika 3D (vertex, matrix 4x4: model, view, projection dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Batas keabsahan dan kegagalan model grafika 3D (vertex, matrix 4x4: model, view, projection") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, grafika 3D (vertex, matrix 4x4: model, view, projection meletakkan bekal bagi seluruh rangkaian pendalaman: grafika 3D (vertex, matrix 4x4: model, view, projection. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model grafika 3D (vertex, matrix 4x4: model, view, projection", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Grafika, Antarmuka, dan Multimedia, pokok ini bertumpu pada pakem RT Cores Turing 2018 mempercepat ray tracing dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>B. Batas keabsahan dan kegagalan model grafika 3D (vertex, matrix 4x4: model, view, projection</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan grafika 3D (vertex, matrix 4x4: model, view, projection secara tepat dalam rangkaian pendalaman: grafika 3D (vertex, matrix 4x4: model, view, projection. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil grafika 3D (vertex dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam pendalaman: grafika 3D (vertex, matrix 4x4: model, view, projection</li>
    <li>Pokok kegagalan model grafika 3D (vertex pada subbab ini</li>
    <li>Pokok matrix 4x4: model pada subbab ini</li>
    <li>Kerangka: RT Cores Turing 2018 mempercepat ray tracing; dimensi hitung terkait: rendering tertunda memisahkan geometri dan pencahayaan (G-buffer)</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah grafika 3D (vertex, matrix 4x4: model, view, projection, dibaca persis dalam pakem kelompok Grafika Komputer dan Rendering: pipeline hibrida meraster visibilitas utama, meray efek pilihan. Pembaca dikenalkan pada kosakata pokoknya — grafika 3D (vertex; matrix 4x4: model; view — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di pendalaman: grafika 3D (vertex, matrix 4x4: model, view, projection, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: anggaran 16,7 milidetik per bingkai untuk 60 fps. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks grafika 3D (vertex, matrix 4x4: model, view, projection.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada grafika 3D (vertex, matrix 4x4: model, view, projection, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang pendalaman: grafika 3D (vertex, matrix 4x4: model, view, projection yang memuat grafika 3D (vertex: diketahui dan ditanyakan ditulis lebih dulu, pakem rendering tertunda memisahkan geometri dan pencahayaan (G-buffer) diterapkan pada grafika 3D (vertex, matrix 4x4: model, view, projection baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada grafika 3D (vertex diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada grafika 3D (vertex, matrix 4x4: model, view, projection, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pendalaman: grafika 3D (vertex, matrix 4x4: model, view, projection. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung grafika 3D (vertex, matrix 4x4: model, view, projection") dan subbab berikutnya ("Salah tafsir yang lazim mengenai grafika 3D (vertex, matrix 4x4: model, view, projection") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung grafika 3D (vertex, matrix 4x4: model, view, projection" sebagai bekal masuk; tanpa bekal itu, grafika 3D (vertex, matrix 4x4: model, view, projection kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai grafika 3D (vertex, matrix 4x4: model, view, projection", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Grafika, Antarmuka, dan Multimedia, pokok ini bertumpu pada pakem RT Cores Turing 2018 mempercepat ray tracing dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>C. Salah tafsir yang lazim mengenai grafika 3D (vertex, matrix 4x4: model, view, projection</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan grafika 3D (vertex, matrix 4x4: model, view, projection secara tepat dalam rangkaian pendalaman: grafika 3D (vertex, matrix 4x4: model, view, projection. Pada akhir subbab, pembaca sanggup membedakan grafika 3D (vertex dari matrix 4x4: model dan memilih pendekatan yang tepat untuk masing-masing di dalam pendalaman: grafika 3D (vertex, matrix 4x4: model, view, projection.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai grafika 3D (vertex dalam pendalaman: grafika 3D (vertex, matrix 4x4: model, view, projection</li>
    <li>Pokok matrix 4x4: model pada subbab ini</li>
    <li>Pokok view pada subbab ini</li>
    <li>Kerangka: pipeline hibrida meraster visibilitas utama, meray efek pilihan; kerangka kerja terkait: Lumen Unreal Engine 5 mendekati iluminasi global</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti grafika 3D (vertex, matrix 4x4: model, view, projection sebagaimana dirumuskan pakem kelompok Grafika Komputer dan Rendering: anggaran 16,7 milidetik per bingkai untuk 60 fps. Unsur istilah yang menyusunnya (grafika 3D (vertex; matrix 4x4: model; view) diurai lebih dulu, sebab kekeliruan pada pendalaman: grafika 3D (vertex, matrix 4x4: model, view, projection umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur grafika 3D (vertex, matrix 4x4: model, view, projection diringkas oleh pakem kelompok berikut: RT Cores Turing 2018 mempercepat ray tracing. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi grafika 3D (vertex, matrix 4x4: model, view, projection pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus grafika 3D (vertex dari awal sampai akhir: rumusan soal, penerapan pakem rendering tertunda memisahkan geometri dan pencahayaan (G-buffer) pada grafika 3D (vertex, matrix 4x4: model, view, projection, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data grafika 3D (vertex yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang grafika 3D (vertex, matrix 4x4: model, view, projection dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pendalaman: grafika 3D (vertex, matrix 4x4: model, view, projection. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model grafika 3D (vertex, matrix 4x4: model, view, projection") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan grafika 3D (vertex, matrix 4x4: model, view, projection") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model grafika 3D (vertex, matrix 4x4: model, view, projection" sebagai bekal masuk; tanpa bekal itu, grafika 3D (vertex, matrix 4x4: model, view, projection kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan grafika 3D (vertex, matrix 4x4: model, view, projection", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Grafika, Antarmuka, dan Multimedia ditopang oleh pakem Lumen Unreal Engine 5 mendekati iluminasi global; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil grafika 3D (vertex, matrix 4x4: model, view, projection sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada grafika 3D (vertex, matrix 4x4: model, view, projection rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam pendalaman: grafika 3D (vertex, matrix 4x4: model, view, projection. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem RT Cores Turing 2018 mempercepat ray tracing, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>D. Teknik pengukuran yang terkait dengan grafika 3D (vertex, matrix 4x4: model, view, projection</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan grafika 3D (vertex, matrix 4x4: model, view, projection secara tepat dalam rangkaian pendalaman: grafika 3D (vertex, matrix 4x4: model, view, projection. Pada akhir subbab, pembaca sanggup membedakan grafika 3D (vertex dari matrix 4x4: model dan memilih pendekatan yang tepat untuk masing-masing di dalam pendalaman: grafika 3D (vertex, matrix 4x4: model, view, projection.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan grafika 3D (vertex dalam pendalaman: grafika 3D (vertex, matrix 4x4: model, view, projection</li>
    <li>Pokok matrix 4x4: model pada subbab ini</li>
    <li>Pokok view pada subbab ini</li>
    <li>Kerangka: anggaran 16,7 milidetik per bingkai untuk 60 fps; kerangka kerja terkait: RT Cores Turing 2018 mempercepat ray tracing</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: grafika 3D (vertex, matrix 4x4: model, view, projection dipahami mengikuti pakem kelompok Grafika Komputer dan Rendering — Lumen Unreal Engine 5 mendekati iluminasi global. Istilah penyusunnya — grafika 3D (vertex; matrix 4x4: model; view — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam pendalaman: grafika 3D (vertex, matrix 4x4: model, view, projection. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada grafika 3D (vertex, matrix 4x4: model, view, projection bertumpu pada pakem kelompok ini: pipeline hibrida meraster visibilitas utama, meray efek pilihan. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal grafika 3D (vertex, matrix 4x4: model, view, projection dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi pendalaman: grafika 3D (vertex, matrix 4x4: model, view, projection diambil kasus yang memuat grafika 3D (vertex, lalu grafika 3D (vertex, matrix 4x4: model, view, projection dikerjakan mengikuti pakem anggaran 16,7 milidetik per bingkai untuk 60 fps sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data grafika 3D (vertex dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga grafika 3D (vertex, matrix 4x4: model, view, projection harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini pendalaman: grafika 3D (vertex, matrix 4x4: model, view, projection dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai grafika 3D (vertex, matrix 4x4: model, view, projection") dan subbab berikutnya ("Sintesis sementara mengenai grafika 3D (vertex, matrix 4x4: model, view, projection") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai grafika 3D (vertex, matrix 4x4: model, view, projection" sebagai bekal masuk; tanpa bekal itu, grafika 3D (vertex, matrix 4x4: model, view, projection kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai grafika 3D (vertex, matrix 4x4: model, view, projection", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Grafika, Antarmuka, dan Multimedia, subbab ini menempati simpul yang menghubungkan pendalaman: grafika 3D (vertex, matrix 4x4: model, view, projection dengan pakem RT Cores Turing 2018 mempercepat ray tracing; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada grafika 3D (vertex, matrix 4x4: model, view, projection, kekeliruan khas pembaca adalah tertukar antara grafika 3D (vertex dan matrix 4x4: model, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>E. Sintesis sementara mengenai grafika 3D (vertex, matrix 4x4: model, view, projection</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan grafika 3D (vertex, matrix 4x4: model, view, projection secara tepat dalam rangkaian pendalaman: grafika 3D (vertex, matrix 4x4: model, view, projection. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil grafika 3D (vertex dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai grafika 3D (vertex dalam pendalaman: grafika 3D (vertex, matrix 4x4: model, view, projection</li>
    <li>Pokok matrix 4x4: model pada subbab ini</li>
    <li>Pokok view pada subbab ini</li>
    <li>Kerangka: rendering tertunda memisahkan geometri dan pencahayaan (G-buffer); dimensi hitung terkait: Phong menaungi per piksel; Gouraud per verteks</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: grafika 3D (vertex, matrix 4x4: model, view, projection dipahami mengikuti pakem kelompok Grafika Komputer dan Rendering — Phong menaungi per piksel; Gouraud per verteks. Pembaca dikenalkan pada kosakata pokoknya — grafika 3D (vertex; matrix 4x4: model; view — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di pendalaman: grafika 3D (vertex, matrix 4x4: model, view, projection, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada grafika 3D (vertex, matrix 4x4: model, view, projection bertumpu pada pakem kelompok ini: anggaran 16,7 milidetik per bingkai untuk 60 fps. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal grafika 3D (vertex, matrix 4x4: model, view, projection dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi pendalaman: grafika 3D (vertex, matrix 4x4: model, view, projection diambil kasus yang memuat grafika 3D (vertex, lalu grafika 3D (vertex, matrix 4x4: model, view, projection dikerjakan mengikuti pakem Lumen Unreal Engine 5 mendekati iluminasi global sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data grafika 3D (vertex dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga grafika 3D (vertex, matrix 4x4: model, view, projection harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pendalaman: grafika 3D (vertex, matrix 4x4: model, view, projection. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan grafika 3D (vertex, matrix 4x4: model, view, projection") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan grafika 3D (vertex, matrix 4x4: model, view, projection" sebagai bekal masuk; tanpa bekal itu, grafika 3D (vertex, matrix 4x4: model, view, projection kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal pendalaman: grafika 3D (vertex, matrix 4x4: model, view, projection untuk dipakai pada bab berikutnya, "Batas keabsahan uraian tentang z-buffer)". Dalam susunan cabang Grafika, Antarmuka, dan Multimedia, subbab ini menempati simpul yang menghubungkan pendalaman: grafika 3D (vertex, matrix 4x4: model, view, projection dengan pakem rendering tertunda memisahkan geometri dan pencahayaan (G-buffer); menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 6: Batas keabsahan uraian tentang z-buffer)</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Grafika 3D: Vertex, Matrix, dan Pipeline" (Bidang Ilmu Komputer, cabang Grafika, Antarmuka, dan Multimedia, kelompok Grafika Komputer dan Rendering). Isi bab bergerak melalui mekanisme z-buffer) langkah demi langkah; Salah tafsir yang lazim mengenai z-buffer); Pertanyaan terbuka terkait z-buffer); Sejarah singkat pemahaman tentang z-buffer). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan batas keabsahan uraian tentang z-buffer) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Mekanisme z-buffer) langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan z-buffer) secara tepat dalam rangkaian batas keabsahan uraian tentang z-buffer). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai z-buffer) — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme z-buffer) langkah demi langkah dalam batas keabsahan uraian tentang z-buffer)</li>
    <li>Kerangka: anggaran 16,7 milidetik per bingkai untuk 60 fps; dimensi hitung terkait: pipeline hibrida meraster visibilitas utama, meray efek pilihan</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: z-buffer) dipahami mengikuti pakem kelompok Grafika Komputer dan Rendering — rendering tertunda memisahkan geometri dan pencahayaan (G-buffer). Unsur istilah yang menyusunnya (z-buffer)) diurai lebih dulu, sebab kekeliruan pada batas keabsahan uraian tentang z-buffer) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada z-buffer) bertumpu pada pakem kelompok ini: Phong menaungi per piksel; Gouraud per verteks. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal z-buffer) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi batas keabsahan uraian tentang z-buffer) diambil kasus yang memuat z-buffer), lalu z-buffer) dikerjakan mengikuti pakem pipeline hibrida meraster visibilitas utama, meray efek pilihan sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data z-buffer) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga z-buffer) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam batas keabsahan uraian tentang z-buffer). Ruang subbab berikutnya ("Salah tafsir yang lazim mengenai z-buffer)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, z-buffer) meletakkan bekal bagi seluruh rangkaian batas keabsahan uraian tentang z-buffer). Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai z-buffer)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Grafika, Antarmuka, dan Multimedia, subbab ini menempati simpul yang menghubungkan batas keabsahan uraian tentang z-buffer) dengan pakem Lumen Unreal Engine 5 mendekati iluminasi global; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada z-buffer), kekeliruan khas pembaca adalah tertukar antara z-buffer) dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>B. Salah tafsir yang lazim mengenai z-buffer)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan z-buffer) secara tepat dalam rangkaian batas keabsahan uraian tentang z-buffer). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok z-buffer) tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai z-buffer) dalam batas keabsahan uraian tentang z-buffer)</li>
    <li>Kerangka: rendering tertunda memisahkan geometri dan pencahayaan (G-buffer); kerangka kerja terkait: Phong menaungi per piksel; Gouraud per verteks</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: z-buffer) dipahami mengikuti pakem kelompok Grafika Komputer dan Rendering — anggaran 16,7 milidetik per bingkai untuk 60 fps. Pembaca dikenalkan pada kosakata pokoknya — z-buffer) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di batas keabsahan uraian tentang z-buffer), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada z-buffer) bertumpu pada pakem kelompok ini: Phong menaungi per piksel; Gouraud per verteks. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal z-buffer) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi batas keabsahan uraian tentang z-buffer) diambil kasus yang memuat z-buffer), lalu z-buffer) dikerjakan mengikuti pakem rendering tertunda memisahkan geometri dan pencahayaan (G-buffer) sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data z-buffer) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga z-buffer) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam batas keabsahan uraian tentang z-buffer). Ruang subbab sebelumnya ("Mekanisme z-buffer) langkah demi langkah") dan subbab berikutnya ("Pertanyaan terbuka terkait z-buffer)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme z-buffer) langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, z-buffer) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait z-buffer)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Grafika, Antarmuka, dan Multimedia, subbab ini menempati simpul yang menghubungkan batas keabsahan uraian tentang z-buffer) dengan pakem RT Cores Turing 2018 mempercepat ray tracing; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada z-buffer), kekeliruan khas pembaca adalah tertukar antara z-buffer) dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>C. Pertanyaan terbuka terkait z-buffer)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan z-buffer) secara tepat dalam rangkaian batas keabsahan uraian tentang z-buffer). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok z-buffer) tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait z-buffer) dalam batas keabsahan uraian tentang z-buffer)</li>
    <li>Kerangka: Lumen Unreal Engine 5 mendekati iluminasi global; dimensi hitung terkait: RT Cores Turing 2018 mempercepat ray tracing</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah z-buffer), dibaca persis dalam pakem kelompok Grafika Komputer dan Rendering: Lumen Unreal Engine 5 mendekati iluminasi global. Unsur istilah yang menyusunnya (z-buffer)) diurai lebih dulu, sebab kekeliruan pada batas keabsahan uraian tentang z-buffer) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: RT Cores Turing 2018 mempercepat ray tracing. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks z-buffer).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada z-buffer), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang batas keabsahan uraian tentang z-buffer) yang memuat z-buffer): diketahui dan ditanyakan ditulis lebih dulu, pakem Phong menaungi per piksel; Gouraud per verteks diterapkan pada z-buffer) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada z-buffer) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada z-buffer), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini batas keabsahan uraian tentang z-buffer) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai z-buffer)") dan subbab berikutnya ("Sejarah singkat pemahaman tentang z-buffer)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai z-buffer)" sebagai bekal masuk; tanpa bekal itu, z-buffer) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang z-buffer)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Grafika, Antarmuka, dan Multimedia, pokok ini bertumpu pada pakem pipeline hibrida meraster visibilitas utama, meray efek pilihan dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>D. Sejarah singkat pemahaman tentang z-buffer)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan z-buffer) secara tepat dalam rangkaian batas keabsahan uraian tentang z-buffer). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok z-buffer) tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang z-buffer) dalam batas keabsahan uraian tentang z-buffer)</li>
    <li>Kerangka: Lumen Unreal Engine 5 mendekati iluminasi global; kerangka kerja terkait: pipeline hibrida meraster visibilitas utama, meray efek pilihan</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: z-buffer) dipahami mengikuti pakem kelompok Grafika Komputer dan Rendering — anggaran 16,7 milidetik per bingkai untuk 60 fps. Pembaca dikenalkan pada kosakata pokoknya — z-buffer) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di batas keabsahan uraian tentang z-buffer), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada z-buffer) bertumpu pada pakem kelompok ini: rendering tertunda memisahkan geometri dan pencahayaan (G-buffer). Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal z-buffer) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi batas keabsahan uraian tentang z-buffer) diambil kasus yang memuat z-buffer), lalu z-buffer) dikerjakan mengikuti pakem pipeline hibrida meraster visibilitas utama, meray efek pilihan sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data z-buffer) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga z-buffer) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam batas keabsahan uraian tentang z-buffer). Ruang subbab sebelumnya ("Pertanyaan terbuka terkait z-buffer)") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam z-buffer)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait z-buffer)" sebagai bekal masuk; tanpa bekal itu, z-buffer) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam z-buffer)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Grafika, Antarmuka, dan Multimedia, subbab ini menempati simpul yang menghubungkan batas keabsahan uraian tentang z-buffer) dengan pakem Phong menaungi per piksel; Gouraud per verteks; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>E. Perbandingan dengan pendekatan lain dalam z-buffer)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan z-buffer) secara tepat dalam rangkaian batas keabsahan uraian tentang z-buffer). Pada akhir subbab, pembaca sanggup membedakan z-buffer) dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam batas keabsahan uraian tentang z-buffer).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam z-buffer) dalam batas keabsahan uraian tentang z-buffer)</li>
    <li>Kerangka: RT Cores Turing 2018 mempercepat ray tracing; kerangka kerja terkait: rendering tertunda memisahkan geometri dan pencahayaan (G-buffer)</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: z-buffer) dipahami mengikuti pakem kelompok Grafika Komputer dan Rendering — RT Cores Turing 2018 mempercepat ray tracing. Pembaca dikenalkan pada kosakata pokoknya — z-buffer) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di batas keabsahan uraian tentang z-buffer), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada z-buffer) bertumpu pada pakem kelompok ini: pipeline hibrida meraster visibilitas utama, meray efek pilihan. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal z-buffer) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi batas keabsahan uraian tentang z-buffer) diambil kasus yang memuat z-buffer), lalu z-buffer) dikerjakan mengikuti pakem Phong menaungi per piksel; Gouraud per verteks sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data z-buffer) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga z-buffer) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam batas keabsahan uraian tentang z-buffer). Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang z-buffer)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang z-buffer)" sebagai bekal masuk; tanpa bekal itu, z-buffer) kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal batas keabsahan uraian tentang z-buffer) untuk dipakai pada bab berikutnya, "Pertanyaan terbuka seputar z-buffer)". Dalam susunan cabang Grafika, Antarmuka, dan Multimedia, subbab ini menempati simpul yang menghubungkan batas keabsahan uraian tentang z-buffer) dengan pakem rendering tertunda memisahkan geometri dan pencahayaan (G-buffer); menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 7: Pertanyaan terbuka seputar z-buffer)</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Grafika 3D: Vertex, Matrix, dan Pipeline" (Bidang Ilmu Komputer, cabang Grafika, Antarmuka, dan Multimedia, kelompok Grafika Komputer dan Rendering). Isi bab bergerak melalui pengertian z-buffer) dan kedudukannya dalam bab ini; Bukti, data, dan contoh pendukung z-buffer); Penerapan z-buffer) pada kasus nyata; Pertanyaan terbuka terkait z-buffer). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan pertanyaan terbuka seputar z-buffer) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian z-buffer) dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan z-buffer) secara tepat dalam rangkaian pertanyaan terbuka seputar z-buffer). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil z-buffer) dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian z-buffer) dalam pertanyaan terbuka seputar z-buffer)</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: Lumen Unreal Engine 5 mendekati iluminasi global; dimensi hitung terkait: Phong menaungi per piksel; Gouraud per verteks</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti z-buffer) sebagaimana dirumuskan pakem kelompok Grafika Komputer dan Rendering: anggaran 16,7 milidetik per bingkai untuk 60 fps. Pembaca dikenalkan pada kosakata pokoknya — z-buffer) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di pertanyaan terbuka seputar z-buffer), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur z-buffer) diringkas oleh pakem kelompok berikut: pipeline hibrida meraster visibilitas utama, meray efek pilihan. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi z-buffer) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus z-buffer) dari awal sampai akhir: rumusan soal, penerapan pakem RT Cores Turing 2018 mempercepat ray tracing pada z-buffer), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data z-buffer) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang z-buffer) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini pertanyaan terbuka seputar z-buffer) dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung z-buffer)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, z-buffer) meletakkan bekal bagi seluruh rangkaian pertanyaan terbuka seputar z-buffer). Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung z-buffer)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Grafika, Antarmuka, dan Multimedia ditopang oleh pakem rendering tertunda memisahkan geometri dan pencahayaan (G-buffer); dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil z-buffer) sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung z-buffer)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan z-buffer) secara tepat dalam rangkaian pertanyaan terbuka seputar z-buffer). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil z-buffer) dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam pertanyaan terbuka seputar z-buffer)</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung z-buffer) pada subbab ini</li>
    <li>Kerangka: RT Cores Turing 2018 mempercepat ray tracing; dimensi hitung terkait: Phong menaungi per piksel; Gouraud per verteks</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah z-buffer), dibaca persis dalam pakem kelompok Grafika Komputer dan Rendering: RT Cores Turing 2018 mempercepat ray tracing. Unsur istilah yang menyusunnya (z-buffer)) diurai lebih dulu, sebab kekeliruan pada pertanyaan terbuka seputar z-buffer) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: Phong menaungi per piksel; Gouraud per verteks. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks z-buffer).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada z-buffer), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang pertanyaan terbuka seputar z-buffer) yang memuat z-buffer): diketahui dan ditanyakan ditulis lebih dulu, pakem Lumen Unreal Engine 5 mendekati iluminasi global diterapkan pada z-buffer) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada z-buffer) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada z-buffer), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pertanyaan terbuka seputar z-buffer). Ruang subbab sebelumnya ("Pengertian z-buffer) dan kedudukannya dalam bab ini") dan subbab berikutnya ("Penerapan z-buffer) pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian z-buffer) dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, z-buffer) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan z-buffer) pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Grafika, Antarmuka, dan Multimedia, pokok ini bertumpu pada pakem pipeline hibrida meraster visibilitas utama, meray efek pilihan dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>C. Penerapan z-buffer) pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan z-buffer) secara tepat dalam rangkaian pertanyaan terbuka seputar z-buffer). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil z-buffer) dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan z-buffer) pada kasus nyata dalam pertanyaan terbuka seputar z-buffer)</li>
    <li>Kerangka: pipeline hibrida meraster visibilitas utama, meray efek pilihan; kerangka kerja terkait: anggaran 16,7 milidetik per bingkai untuk 60 fps</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah z-buffer), dibaca persis dalam pakem kelompok Grafika Komputer dan Rendering: rendering tertunda memisahkan geometri dan pencahayaan (G-buffer). Istilah penyusunnya — z-buffer) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam pertanyaan terbuka seputar z-buffer). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: anggaran 16,7 milidetik per bingkai untuk 60 fps. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks z-buffer).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada z-buffer), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang pertanyaan terbuka seputar z-buffer) yang memuat z-buffer): diketahui dan ditanyakan ditulis lebih dulu, pakem RT Cores Turing 2018 mempercepat ray tracing diterapkan pada z-buffer) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada z-buffer) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada z-buffer), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini pertanyaan terbuka seputar z-buffer) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung z-buffer)") dan subbab berikutnya ("Pertanyaan terbuka terkait z-buffer)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung z-buffer)" sebagai bekal masuk; tanpa bekal itu, z-buffer) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait z-buffer)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Grafika, Antarmuka, dan Multimedia, pokok ini bertumpu pada pakem Lumen Unreal Engine 5 mendekati iluminasi global dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada z-buffer) ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (anggaran 16,7 milidetik per bingkai untuk 60 fps); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>D. Pertanyaan terbuka terkait z-buffer)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan z-buffer) secara tepat dalam rangkaian pertanyaan terbuka seputar z-buffer). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok z-buffer) tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait z-buffer) dalam pertanyaan terbuka seputar z-buffer)</li>
    <li>Kerangka: RT Cores Turing 2018 mempercepat ray tracing; dimensi hitung terkait: anggaran 16,7 milidetik per bingkai untuk 60 fps</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: z-buffer) dipahami mengikuti pakem kelompok Grafika Komputer dan Rendering — RT Cores Turing 2018 mempercepat ray tracing. Unsur istilah yang menyusunnya (z-buffer)) diurai lebih dulu, sebab kekeliruan pada pertanyaan terbuka seputar z-buffer) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada z-buffer) bertumpu pada pakem kelompok ini: Phong menaungi per piksel; Gouraud per verteks. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal z-buffer) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi pertanyaan terbuka seputar z-buffer) diambil kasus yang memuat z-buffer), lalu z-buffer) dikerjakan mengikuti pakem Lumen Unreal Engine 5 mendekati iluminasi global sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data z-buffer) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga z-buffer) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pertanyaan terbuka seputar z-buffer). Ruang subbab sebelumnya ("Penerapan z-buffer) pada kasus nyata") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan z-buffer)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan z-buffer) pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, z-buffer) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan z-buffer)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Grafika, Antarmuka, dan Multimedia, subbab ini menempati simpul yang menghubungkan pertanyaan terbuka seputar z-buffer) dengan pakem pipeline hibrida meraster visibilitas utama, meray efek pilihan; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>E. Teknik pengukuran yang terkait dengan z-buffer)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan z-buffer) secara tepat dalam rangkaian pertanyaan terbuka seputar z-buffer). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai z-buffer) — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan z-buffer) dalam pertanyaan terbuka seputar z-buffer)</li>
    <li>Kerangka: anggaran 16,7 milidetik per bingkai untuk 60 fps; dimensi hitung terkait: RT Cores Turing 2018 mempercepat ray tracing</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: z-buffer) dipahami mengikuti pakem kelompok Grafika Komputer dan Rendering — anggaran 16,7 milidetik per bingkai untuk 60 fps. Unsur istilah yang menyusunnya (z-buffer)) diurai lebih dulu, sebab kekeliruan pada pertanyaan terbuka seputar z-buffer) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada z-buffer) bertumpu pada pakem kelompok ini: Phong menaungi per piksel; Gouraud per verteks. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal z-buffer) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi pertanyaan terbuka seputar z-buffer) diambil kasus yang memuat z-buffer), lalu z-buffer) dikerjakan mengikuti pakem pipeline hibrida meraster visibilitas utama, meray efek pilihan sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data z-buffer) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga z-buffer) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pertanyaan terbuka seputar z-buffer). Ruang subbab sebelumnya ("Pertanyaan terbuka terkait z-buffer)") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam z-buffer)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait z-buffer)" sebagai bekal masuk; tanpa bekal itu, z-buffer) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam z-buffer)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Grafika, Antarmuka, dan Multimedia, subbab ini menempati simpul yang menghubungkan pertanyaan terbuka seputar z-buffer) dengan pakem RT Cores Turing 2018 mempercepat ray tracing; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada z-buffer), kekeliruan khas pembaca adalah tertukar antara z-buffer) dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>F. Perbandingan dengan pendekatan lain dalam z-buffer)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan z-buffer) secara tepat dalam rangkaian pertanyaan terbuka seputar z-buffer). Pada akhir subbab, pembaca sanggup membedakan z-buffer) dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam pertanyaan terbuka seputar z-buffer).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam z-buffer) dalam pertanyaan terbuka seputar z-buffer)</li>
    <li>Kerangka: pipeline hibrida meraster visibilitas utama, meray efek pilihan; dimensi hitung terkait: anggaran 16,7 milidetik per bingkai untuk 60 fps</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah z-buffer), dibaca persis dalam pakem kelompok Grafika Komputer dan Rendering: anggaran 16,7 milidetik per bingkai untuk 60 fps. Pembaca dikenalkan pada kosakata pokoknya — z-buffer) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di pertanyaan terbuka seputar z-buffer), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: Phong menaungi per piksel; Gouraud per verteks. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks z-buffer).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada z-buffer), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang pertanyaan terbuka seputar z-buffer) yang memuat z-buffer): diketahui dan ditanyakan ditulis lebih dulu, pakem RT Cores Turing 2018 mempercepat ray tracing diterapkan pada z-buffer) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada z-buffer) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada z-buffer), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pertanyaan terbuka seputar z-buffer). Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan z-buffer)") dan subbab berikutnya ("Sintesis sementara mengenai z-buffer)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan z-buffer)" sebagai bekal masuk; tanpa bekal itu, z-buffer) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai z-buffer)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Grafika, Antarmuka, dan Multimedia, pokok ini bertumpu pada pakem Lumen Unreal Engine 5 mendekati iluminasi global dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>G. Sintesis sementara mengenai z-buffer)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan z-buffer) secara tepat dalam rangkaian pertanyaan terbuka seputar z-buffer). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok z-buffer) tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai z-buffer) dalam pertanyaan terbuka seputar z-buffer)</li>
    <li>Kerangka: Phong menaungi per piksel; Gouraud per verteks; kerangka kerja terkait: Lumen Unreal Engine 5 mendekati iluminasi global</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: z-buffer) dipahami mengikuti pakem kelompok Grafika Komputer dan Rendering — Lumen Unreal Engine 5 mendekati iluminasi global. Pembaca dikenalkan pada kosakata pokoknya — z-buffer) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di pertanyaan terbuka seputar z-buffer), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada z-buffer) bertumpu pada pakem kelompok ini: pipeline hibrida meraster visibilitas utama, meray efek pilihan. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal z-buffer) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi pertanyaan terbuka seputar z-buffer) diambil kasus yang memuat z-buffer), lalu z-buffer) dikerjakan mengikuti pakem Phong menaungi per piksel; Gouraud per verteks sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data z-buffer) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga z-buffer) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pertanyaan terbuka seputar z-buffer). Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam z-buffer)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Perbandingan dengan pendekatan lain dalam z-buffer)" sebagai bekal masuk; tanpa bekal itu, z-buffer) kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal pertanyaan terbuka seputar z-buffer) untuk dipakai pada bab berikutnya, "Bukti dan data mengenai grafika 3D (vertex, matrix 4x4: model, view, projection". Dalam susunan cabang Grafika, Antarmuka, dan Multimedia, subbab ini menempati simpul yang menghubungkan pertanyaan terbuka seputar z-buffer) dengan pakem RT Cores Turing 2018 mempercepat ray tracing; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 8: Bukti dan data mengenai grafika 3D (vertex, matrix 4x4: model, view, projection</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Grafika 3D: Vertex, Matrix, dan Pipeline" (Bidang Ilmu Komputer, cabang Grafika, Antarmuka, dan Multimedia, kelompok Grafika Komputer dan Rendering). Isi bab bergerak melalui besaran penentu dan hubungan dasar grafika 3D (vertex, matrix 4x4: model, view, projection; Mekanisme grafika 3D (vertex, matrix 4x4: model, view, projection langkah demi langkah; Bukti, data, dan contoh pendukung grafika 3D (vertex, matrix 4x4: model, view, projection; Penerapan grafika 3D (vertex, matrix 4x4: model, view, projection pada kasus nyata. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan bukti dan data mengenai grafika 3D (vertex, matrix 4x4: model, view, projection sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar grafika 3D (vertex, matrix 4x4: model, view, projection</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan grafika 3D (vertex, matrix 4x4: model, view, projection secara tepat dalam rangkaian bukti dan data mengenai grafika 3D (vertex, matrix 4x4: model, view, projection. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok grafika 3D (vertex tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam bukti dan data mengenai grafika 3D (vertex, matrix 4x4: model, view, projection</li>
    <li>Pokok hubungan dasar grafika 3D (vertex pada subbab ini</li>
    <li>Pokok matrix 4x4: model pada subbab ini</li>
    <li>Kerangka: rendering tertunda memisahkan geometri dan pencahayaan (G-buffer); dimensi hitung terkait: Phong menaungi per piksel; Gouraud per verteks</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: grafika 3D (vertex, matrix 4x4: model, view, projection dipahami mengikuti pakem kelompok Grafika Komputer dan Rendering — RT Cores Turing 2018 mempercepat ray tracing. Istilah penyusunnya — grafika 3D (vertex; matrix 4x4: model; view — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam bukti dan data mengenai grafika 3D (vertex, matrix 4x4: model, view, projection. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada grafika 3D (vertex, matrix 4x4: model, view, projection bertumpu pada pakem kelompok ini: Phong menaungi per piksel; Gouraud per verteks. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal grafika 3D (vertex, matrix 4x4: model, view, projection dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi bukti dan data mengenai grafika 3D (vertex, matrix 4x4: model, view, projection diambil kasus yang memuat grafika 3D (vertex, lalu grafika 3D (vertex, matrix 4x4: model, view, projection dikerjakan mengikuti pakem pipeline hibrida meraster visibilitas utama, meray efek pilihan sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data grafika 3D (vertex dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga grafika 3D (vertex, matrix 4x4: model, view, projection harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam bukti dan data mengenai grafika 3D (vertex, matrix 4x4: model, view, projection. Ruang subbab berikutnya ("Mekanisme grafika 3D (vertex, matrix 4x4: model, view, projection langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, grafika 3D (vertex, matrix 4x4: model, view, projection meletakkan bekal bagi seluruh rangkaian bukti dan data mengenai grafika 3D (vertex, matrix 4x4: model, view, projection. Ke depan, hasilnya diteruskan ke "Mekanisme grafika 3D (vertex, matrix 4x4: model, view, projection langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Grafika, Antarmuka, dan Multimedia, subbab ini menempati simpul yang menghubungkan bukti dan data mengenai grafika 3D (vertex, matrix 4x4: model, view, projection dengan pakem anggaran 16,7 milidetik per bingkai untuk 60 fps; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada grafika 3D (vertex, matrix 4x4: model, view, projection, kekeliruan khas pembaca adalah tertukar antara grafika 3D (vertex dan matrix 4x4: model, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>B. Mekanisme grafika 3D (vertex, matrix 4x4: model, view, projection langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan grafika 3D (vertex, matrix 4x4: model, view, projection secara tepat dalam rangkaian bukti dan data mengenai grafika 3D (vertex, matrix 4x4: model, view, projection. Pada akhir subbab, pembaca sanggup membedakan grafika 3D (vertex dari matrix 4x4: model dan memilih pendekatan yang tepat untuk masing-masing di dalam bukti dan data mengenai grafika 3D (vertex, matrix 4x4: model, view, projection.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme grafika 3D (vertex dalam bukti dan data mengenai grafika 3D (vertex, matrix 4x4: model, view, projection</li>
    <li>Pokok matrix 4x4: model pada subbab ini</li>
    <li>Pokok view pada subbab ini</li>
    <li>Kerangka: RT Cores Turing 2018 mempercepat ray tracing; dimensi hitung terkait: pipeline hibrida meraster visibilitas utama, meray efek pilihan</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah grafika 3D (vertex, matrix 4x4: model, view, projection, dibaca persis dalam pakem kelompok Grafika Komputer dan Rendering: Phong menaungi per piksel; Gouraud per verteks. Istilah penyusunnya — grafika 3D (vertex; matrix 4x4: model; view — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam bukti dan data mengenai grafika 3D (vertex, matrix 4x4: model, view, projection. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: pipeline hibrida meraster visibilitas utama, meray efek pilihan. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks grafika 3D (vertex, matrix 4x4: model, view, projection.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada grafika 3D (vertex, matrix 4x4: model, view, projection, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang bukti dan data mengenai grafika 3D (vertex, matrix 4x4: model, view, projection yang memuat grafika 3D (vertex: diketahui dan ditanyakan ditulis lebih dulu, pakem anggaran 16,7 milidetik per bingkai untuk 60 fps diterapkan pada grafika 3D (vertex, matrix 4x4: model, view, projection baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada grafika 3D (vertex diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada grafika 3D (vertex, matrix 4x4: model, view, projection, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam bukti dan data mengenai grafika 3D (vertex, matrix 4x4: model, view, projection. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar grafika 3D (vertex, matrix 4x4: model, view, projection") dan subbab berikutnya ("Bukti, data, dan contoh pendukung grafika 3D (vertex, matrix 4x4: model, view, projection") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar grafika 3D (vertex, matrix 4x4: model, view, projection" sebagai bekal masuk; tanpa bekal itu, grafika 3D (vertex, matrix 4x4: model, view, projection kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung grafika 3D (vertex, matrix 4x4: model, view, projection", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Grafika, Antarmuka, dan Multimedia, pokok ini bertumpu pada pakem rendering tertunda memisahkan geometri dan pencahayaan (G-buffer) dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada grafika 3D (vertex, matrix 4x4: model, view, projection ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (pipeline hibrida meraster visibilitas utama, meray efek pilihan); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>C. Bukti, data, dan contoh pendukung grafika 3D (vertex, matrix 4x4: model, view, projection</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan grafika 3D (vertex, matrix 4x4: model, view, projection secara tepat dalam rangkaian bukti dan data mengenai grafika 3D (vertex, matrix 4x4: model, view, projection. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil grafika 3D (vertex dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam bukti dan data mengenai grafika 3D (vertex, matrix 4x4: model, view, projection</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung grafika 3D (vertex pada subbab ini</li>
    <li>Kerangka: RT Cores Turing 2018 mempercepat ray tracing; kerangka kerja terkait: Phong menaungi per piksel; Gouraud per verteks</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti grafika 3D (vertex, matrix 4x4: model, view, projection sebagaimana dirumuskan pakem kelompok Grafika Komputer dan Rendering: anggaran 16,7 milidetik per bingkai untuk 60 fps. Istilah penyusunnya — grafika 3D (vertex; matrix 4x4: model; view — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam bukti dan data mengenai grafika 3D (vertex, matrix 4x4: model, view, projection. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur grafika 3D (vertex, matrix 4x4: model, view, projection diringkas oleh pakem kelompok berikut: pipeline hibrida meraster visibilitas utama, meray efek pilihan. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi grafika 3D (vertex, matrix 4x4: model, view, projection pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus grafika 3D (vertex dari awal sampai akhir: rumusan soal, penerapan pakem RT Cores Turing 2018 mempercepat ray tracing pada grafika 3D (vertex, matrix 4x4: model, view, projection, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data grafika 3D (vertex yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang grafika 3D (vertex, matrix 4x4: model, view, projection dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam bukti dan data mengenai grafika 3D (vertex, matrix 4x4: model, view, projection. Ruang subbab sebelumnya ("Mekanisme grafika 3D (vertex, matrix 4x4: model, view, projection langkah demi langkah") dan subbab berikutnya ("Penerapan grafika 3D (vertex, matrix 4x4: model, view, projection pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme grafika 3D (vertex, matrix 4x4: model, view, projection langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, grafika 3D (vertex, matrix 4x4: model, view, projection kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan grafika 3D (vertex, matrix 4x4: model, view, projection pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Grafika, Antarmuka, dan Multimedia ditopang oleh pakem Lumen Unreal Engine 5 mendekati iluminasi global; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil grafika 3D (vertex, matrix 4x4: model, view, projection sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>D. Penerapan grafika 3D (vertex, matrix 4x4: model, view, projection pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan grafika 3D (vertex, matrix 4x4: model, view, projection secara tepat dalam rangkaian bukti dan data mengenai grafika 3D (vertex, matrix 4x4: model, view, projection. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai grafika 3D (vertex — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan grafika 3D (vertex dalam bukti dan data mengenai grafika 3D (vertex, matrix 4x4: model, view, projection</li>
    <li>Pokok matrix 4x4: model pada subbab ini</li>
    <li>Pokok view pada subbab ini</li>
    <li>Kerangka: pipeline hibrida meraster visibilitas utama, meray efek pilihan; dimensi hitung terkait: rendering tertunda memisahkan geometri dan pencahayaan (G-buffer)</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: grafika 3D (vertex, matrix 4x4: model, view, projection dipahami mengikuti pakem kelompok Grafika Komputer dan Rendering — rendering tertunda memisahkan geometri dan pencahayaan (G-buffer). Unsur istilah yang menyusunnya (grafika 3D (vertex; matrix 4x4: model; view) diurai lebih dulu, sebab kekeliruan pada bukti dan data mengenai grafika 3D (vertex, matrix 4x4: model, view, projection umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada grafika 3D (vertex, matrix 4x4: model, view, projection bertumpu pada pakem kelompok ini: Lumen Unreal Engine 5 mendekati iluminasi global. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal grafika 3D (vertex, matrix 4x4: model, view, projection dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi bukti dan data mengenai grafika 3D (vertex, matrix 4x4: model, view, projection diambil kasus yang memuat grafika 3D (vertex, lalu grafika 3D (vertex, matrix 4x4: model, view, projection dikerjakan mengikuti pakem Phong menaungi per piksel; Gouraud per verteks sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data grafika 3D (vertex dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga grafika 3D (vertex, matrix 4x4: model, view, projection harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini bukti dan data mengenai grafika 3D (vertex, matrix 4x4: model, view, projection dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung grafika 3D (vertex, matrix 4x4: model, view, projection") dan subbab berikutnya ("Batas keabsahan dan kegagalan model grafika 3D (vertex, matrix 4x4: model, view, projection") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung grafika 3D (vertex, matrix 4x4: model, view, projection" sebagai bekal masuk; tanpa bekal itu, grafika 3D (vertex, matrix 4x4: model, view, projection kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model grafika 3D (vertex, matrix 4x4: model, view, projection", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Grafika, Antarmuka, dan Multimedia, subbab ini menempati simpul yang menghubungkan bukti dan data mengenai grafika 3D (vertex, matrix 4x4: model, view, projection dengan pakem anggaran 16,7 milidetik per bingkai untuk 60 fps; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada grafika 3D (vertex, matrix 4x4: model, view, projection, kekeliruan khas pembaca adalah tertukar antara grafika 3D (vertex dan matrix 4x4: model, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>E. Batas keabsahan dan kegagalan model grafika 3D (vertex, matrix 4x4: model, view, projection</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan grafika 3D (vertex, matrix 4x4: model, view, projection secara tepat dalam rangkaian bukti dan data mengenai grafika 3D (vertex, matrix 4x4: model, view, projection. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil grafika 3D (vertex dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam bukti dan data mengenai grafika 3D (vertex, matrix 4x4: model, view, projection</li>
    <li>Pokok kegagalan model grafika 3D (vertex pada subbab ini</li>
    <li>Pokok matrix 4x4: model pada subbab ini</li>
    <li>Kerangka: RT Cores Turing 2018 mempercepat ray tracing; kerangka kerja terkait: pipeline hibrida meraster visibilitas utama, meray efek pilihan</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: grafika 3D (vertex, matrix 4x4: model, view, projection dipahami mengikuti pakem kelompok Grafika Komputer dan Rendering — rendering tertunda memisahkan geometri dan pencahayaan (G-buffer). Unsur istilah yang menyusunnya (grafika 3D (vertex; matrix 4x4: model; view) diurai lebih dulu, sebab kekeliruan pada bukti dan data mengenai grafika 3D (vertex, matrix 4x4: model, view, projection umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada grafika 3D (vertex, matrix 4x4: model, view, projection bertumpu pada pakem kelompok ini: Lumen Unreal Engine 5 mendekati iluminasi global. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal grafika 3D (vertex, matrix 4x4: model, view, projection dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi bukti dan data mengenai grafika 3D (vertex, matrix 4x4: model, view, projection diambil kasus yang memuat grafika 3D (vertex, lalu grafika 3D (vertex, matrix 4x4: model, view, projection dikerjakan mengikuti pakem anggaran 16,7 milidetik per bingkai untuk 60 fps sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data grafika 3D (vertex dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga grafika 3D (vertex, matrix 4x4: model, view, projection harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam bukti dan data mengenai grafika 3D (vertex, matrix 4x4: model, view, projection. Ruang subbab sebelumnya ("Penerapan grafika 3D (vertex, matrix 4x4: model, view, projection pada kasus nyata") dan subbab berikutnya ("Pertanyaan terbuka terkait grafika 3D (vertex, matrix 4x4: model, view, projection") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan grafika 3D (vertex, matrix 4x4: model, view, projection pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, grafika 3D (vertex, matrix 4x4: model, view, projection kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait grafika 3D (vertex, matrix 4x4: model, view, projection", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Grafika, Antarmuka, dan Multimedia, subbab ini menempati simpul yang menghubungkan bukti dan data mengenai grafika 3D (vertex, matrix 4x4: model, view, projection dengan pakem RT Cores Turing 2018 mempercepat ray tracing; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>F. Pertanyaan terbuka terkait grafika 3D (vertex, matrix 4x4: model, view, projection</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan grafika 3D (vertex, matrix 4x4: model, view, projection secara tepat dalam rangkaian bukti dan data mengenai grafika 3D (vertex, matrix 4x4: model, view, projection. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil grafika 3D (vertex dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait grafika 3D (vertex dalam bukti dan data mengenai grafika 3D (vertex, matrix 4x4: model, view, projection</li>
    <li>Pokok matrix 4x4: model pada subbab ini</li>
    <li>Pokok view pada subbab ini</li>
    <li>Kerangka: pipeline hibrida meraster visibilitas utama, meray efek pilihan; dimensi hitung terkait: Phong menaungi per piksel; Gouraud per verteks</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: grafika 3D (vertex, matrix 4x4: model, view, projection dipahami mengikuti pakem kelompok Grafika Komputer dan Rendering — RT Cores Turing 2018 mempercepat ray tracing. Pembaca dikenalkan pada kosakata pokoknya — grafika 3D (vertex; matrix 4x4: model; view — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di bukti dan data mengenai grafika 3D (vertex, matrix 4x4: model, view, projection, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada grafika 3D (vertex, matrix 4x4: model, view, projection bertumpu pada pakem kelompok ini: Lumen Unreal Engine 5 mendekati iluminasi global. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal grafika 3D (vertex, matrix 4x4: model, view, projection dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi bukti dan data mengenai grafika 3D (vertex, matrix 4x4: model, view, projection diambil kasus yang memuat grafika 3D (vertex, lalu grafika 3D (vertex, matrix 4x4: model, view, projection dikerjakan mengikuti pakem rendering tertunda memisahkan geometri dan pencahayaan (G-buffer) sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data grafika 3D (vertex dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga grafika 3D (vertex, matrix 4x4: model, view, projection harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam bukti dan data mengenai grafika 3D (vertex, matrix 4x4: model, view, projection. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model grafika 3D (vertex, matrix 4x4: model, view, projection") dan subbab berikutnya ("Sintesis sementara mengenai grafika 3D (vertex, matrix 4x4: model, view, projection") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model grafika 3D (vertex, matrix 4x4: model, view, projection" sebagai bekal masuk; tanpa bekal itu, grafika 3D (vertex, matrix 4x4: model, view, projection kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai grafika 3D (vertex, matrix 4x4: model, view, projection", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Grafika, Antarmuka, dan Multimedia, subbab ini menempati simpul yang menghubungkan bukti dan data mengenai grafika 3D (vertex, matrix 4x4: model, view, projection dengan pakem anggaran 16,7 milidetik per bingkai untuk 60 fps; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>G. Sintesis sementara mengenai grafika 3D (vertex, matrix 4x4: model, view, projection</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan grafika 3D (vertex, matrix 4x4: model, view, projection secara tepat dalam rangkaian bukti dan data mengenai grafika 3D (vertex, matrix 4x4: model, view, projection. Pada akhir subbab, pembaca sanggup membedakan grafika 3D (vertex dari matrix 4x4: model dan memilih pendekatan yang tepat untuk masing-masing di dalam bukti dan data mengenai grafika 3D (vertex, matrix 4x4: model, view, projection.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai grafika 3D (vertex dalam bukti dan data mengenai grafika 3D (vertex, matrix 4x4: model, view, projection</li>
    <li>Pokok matrix 4x4: model pada subbab ini</li>
    <li>Pokok view pada subbab ini</li>
    <li>Kerangka: Phong menaungi per piksel; Gouraud per verteks; kerangka kerja terkait: anggaran 16,7 milidetik per bingkai untuk 60 fps</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah grafika 3D (vertex, matrix 4x4: model, view, projection, dibaca persis dalam pakem kelompok Grafika Komputer dan Rendering: anggaran 16,7 milidetik per bingkai untuk 60 fps. Istilah penyusunnya — grafika 3D (vertex; matrix 4x4: model; view — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam bukti dan data mengenai grafika 3D (vertex, matrix 4x4: model, view, projection. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: Lumen Unreal Engine 5 mendekati iluminasi global. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks grafika 3D (vertex, matrix 4x4: model, view, projection.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada grafika 3D (vertex, matrix 4x4: model, view, projection, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang bukti dan data mengenai grafika 3D (vertex, matrix 4x4: model, view, projection yang memuat grafika 3D (vertex: diketahui dan ditanyakan ditulis lebih dulu, pakem Phong menaungi per piksel; Gouraud per verteks diterapkan pada grafika 3D (vertex, matrix 4x4: model, view, projection baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada grafika 3D (vertex diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada grafika 3D (vertex, matrix 4x4: model, view, projection, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam bukti dan data mengenai grafika 3D (vertex, matrix 4x4: model, view, projection. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait grafika 3D (vertex, matrix 4x4: model, view, projection") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait grafika 3D (vertex, matrix 4x4: model, view, projection" sebagai bekal masuk; tanpa bekal itu, grafika 3D (vertex, matrix 4x4: model, view, projection kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal bukti dan data mengenai grafika 3D (vertex, matrix 4x4: model, view, projection untuk dipakai pada bab berikutnya, "Pendalaman: z-buffer)". Pada peta cabang Grafika, Antarmuka, dan Multimedia, pokok ini bertumpu pada pakem rendering tertunda memisahkan geometri dan pencahayaan (G-buffer) dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 9: Pendalaman: z-buffer)</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Grafika 3D: Vertex, Matrix, dan Pipeline" (Bidang Ilmu Komputer, cabang Grafika, Antarmuka, dan Multimedia, kelompok Grafika Komputer dan Rendering). Isi bab bergerak melalui besaran penentu dan hubungan dasar z-buffer); Bukti, data, dan contoh pendukung z-buffer); Penerapan z-buffer) pada kasus nyata; Salah tafsir yang lazim mengenai z-buffer). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan pendalaman: z-buffer) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar z-buffer)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan z-buffer) secara tepat dalam rangkaian pendalaman: z-buffer). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok z-buffer) tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam pendalaman: z-buffer)</li>
    <li>Pokok hubungan dasar z-buffer) pada subbab ini</li>
    <li>Kerangka: Lumen Unreal Engine 5 mendekati iluminasi global; dimensi hitung terkait: RT Cores Turing 2018 mempercepat ray tracing</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: z-buffer) dipahami mengikuti pakem kelompok Grafika Komputer dan Rendering — pipeline hibrida meraster visibilitas utama, meray efek pilihan. Unsur istilah yang menyusunnya (z-buffer)) diurai lebih dulu, sebab kekeliruan pada pendalaman: z-buffer) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada z-buffer) bertumpu pada pakem kelompok ini: Lumen Unreal Engine 5 mendekati iluminasi global. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal z-buffer) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi pendalaman: z-buffer) diambil kasus yang memuat z-buffer), lalu z-buffer) dikerjakan mengikuti pakem Phong menaungi per piksel; Gouraud per verteks sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data z-buffer) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga z-buffer) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pendalaman: z-buffer). Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung z-buffer)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, z-buffer) meletakkan bekal bagi seluruh rangkaian pendalaman: z-buffer). Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung z-buffer)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Grafika, Antarmuka, dan Multimedia, subbab ini menempati simpul yang menghubungkan pendalaman: z-buffer) dengan pakem RT Cores Turing 2018 mempercepat ray tracing; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada z-buffer), kekeliruan khas pembaca adalah tertukar antara z-buffer) dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung z-buffer)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan z-buffer) secara tepat dalam rangkaian pendalaman: z-buffer). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok z-buffer) tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam pendalaman: z-buffer)</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung z-buffer) pada subbab ini</li>
    <li>Kerangka: anggaran 16,7 milidetik per bingkai untuk 60 fps; kerangka kerja terkait: RT Cores Turing 2018 mempercepat ray tracing</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti z-buffer) sebagaimana dirumuskan pakem kelompok Grafika Komputer dan Rendering: pipeline hibrida meraster visibilitas utama, meray efek pilihan. Unsur istilah yang menyusunnya (z-buffer)) diurai lebih dulu, sebab kekeliruan pada pendalaman: z-buffer) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur z-buffer) diringkas oleh pakem kelompok berikut: Phong menaungi per piksel; Gouraud per verteks. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi z-buffer) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus z-buffer) dari awal sampai akhir: rumusan soal, penerapan pakem Lumen Unreal Engine 5 mendekati iluminasi global pada z-buffer), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data z-buffer) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang z-buffer) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pendalaman: z-buffer). Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar z-buffer)") dan subbab berikutnya ("Penerapan z-buffer) pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar z-buffer)" sebagai bekal masuk; tanpa bekal itu, z-buffer) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan z-buffer) pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Grafika, Antarmuka, dan Multimedia ditopang oleh pakem rendering tertunda memisahkan geometri dan pencahayaan (G-buffer); dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil z-buffer) sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>C. Penerapan z-buffer) pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan z-buffer) secara tepat dalam rangkaian pendalaman: z-buffer). Pada akhir subbab, pembaca sanggup membedakan z-buffer) dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam pendalaman: z-buffer).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan z-buffer) pada kasus nyata dalam pendalaman: z-buffer)</li>
    <li>Kerangka: anggaran 16,7 milidetik per bingkai untuk 60 fps; dimensi hitung terkait: Phong menaungi per piksel; Gouraud per verteks</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti z-buffer) sebagaimana dirumuskan pakem kelompok Grafika Komputer dan Rendering: Phong menaungi per piksel; Gouraud per verteks. Unsur istilah yang menyusunnya (z-buffer)) diurai lebih dulu, sebab kekeliruan pada pendalaman: z-buffer) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur z-buffer) diringkas oleh pakem kelompok berikut: anggaran 16,7 milidetik per bingkai untuk 60 fps. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi z-buffer) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus z-buffer) dari awal sampai akhir: rumusan soal, penerapan pakem RT Cores Turing 2018 mempercepat ray tracing pada z-buffer), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data z-buffer) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang z-buffer) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pendalaman: z-buffer). Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung z-buffer)") dan subbab berikutnya ("Salah tafsir yang lazim mengenai z-buffer)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung z-buffer)" sebagai bekal masuk; tanpa bekal itu, z-buffer) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai z-buffer)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Grafika, Antarmuka, dan Multimedia ditopang oleh pakem rendering tertunda memisahkan geometri dan pencahayaan (G-buffer); dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil z-buffer) sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada z-buffer) rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam pendalaman: z-buffer). Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem anggaran 16,7 milidetik per bingkai untuk 60 fps, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>D. Salah tafsir yang lazim mengenai z-buffer)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan z-buffer) secara tepat dalam rangkaian pendalaman: z-buffer). Pada akhir subbab, pembaca sanggup membedakan z-buffer) dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam pendalaman: z-buffer).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai z-buffer) dalam pendalaman: z-buffer)</li>
    <li>Kerangka: Lumen Unreal Engine 5 mendekati iluminasi global; kerangka kerja terkait: Phong menaungi per piksel; Gouraud per verteks</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah z-buffer), dibaca persis dalam pakem kelompok Grafika Komputer dan Rendering: Phong menaungi per piksel; Gouraud per verteks. Pembaca dikenalkan pada kosakata pokoknya — z-buffer) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di pendalaman: z-buffer), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: anggaran 16,7 milidetik per bingkai untuk 60 fps. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks z-buffer).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada z-buffer), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang pendalaman: z-buffer) yang memuat z-buffer): diketahui dan ditanyakan ditulis lebih dulu, pakem RT Cores Turing 2018 mempercepat ray tracing diterapkan pada z-buffer) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada z-buffer) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada z-buffer), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pendalaman: z-buffer). Ruang subbab sebelumnya ("Penerapan z-buffer) pada kasus nyata") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam z-buffer)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan z-buffer) pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, z-buffer) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam z-buffer)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Grafika, Antarmuka, dan Multimedia, pokok ini bertumpu pada pakem rendering tertunda memisahkan geometri dan pencahayaan (G-buffer) dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada z-buffer) ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (anggaran 16,7 milidetik per bingkai untuk 60 fps); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>E. Perbandingan dengan pendekatan lain dalam z-buffer)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan z-buffer) secara tepat dalam rangkaian pendalaman: z-buffer). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil z-buffer) dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam z-buffer) dalam pendalaman: z-buffer)</li>
    <li>Kerangka: RT Cores Turing 2018 mempercepat ray tracing; kerangka kerja terkait: rendering tertunda memisahkan geometri dan pencahayaan (G-buffer)</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah z-buffer), dibaca persis dalam pakem kelompok Grafika Komputer dan Rendering: Lumen Unreal Engine 5 mendekati iluminasi global. Pembaca dikenalkan pada kosakata pokoknya — z-buffer) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di pendalaman: z-buffer), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: anggaran 16,7 milidetik per bingkai untuk 60 fps. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks z-buffer).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada z-buffer), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang pendalaman: z-buffer) yang memuat z-buffer): diketahui dan ditanyakan ditulis lebih dulu, pakem Phong menaungi per piksel; Gouraud per verteks diterapkan pada z-buffer) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada z-buffer) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada z-buffer), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini pendalaman: z-buffer) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai z-buffer)") dan subbab berikutnya ("Sintesis sementara mengenai z-buffer)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai z-buffer)" sebagai bekal masuk; tanpa bekal itu, z-buffer) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai z-buffer)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Grafika, Antarmuka, dan Multimedia, pokok ini bertumpu pada pakem pipeline hibrida meraster visibilitas utama, meray efek pilihan dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>F. Sintesis sementara mengenai z-buffer)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan z-buffer) secara tepat dalam rangkaian pendalaman: z-buffer). Pada akhir subbab, pembaca sanggup membedakan z-buffer) dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam pendalaman: z-buffer).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai z-buffer) dalam pendalaman: z-buffer)</li>
    <li>Kerangka: anggaran 16,7 milidetik per bingkai untuk 60 fps; kerangka kerja terkait: Phong menaungi per piksel; Gouraud per verteks</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: z-buffer) dipahami mengikuti pakem kelompok Grafika Komputer dan Rendering — Lumen Unreal Engine 5 mendekati iluminasi global. Pembaca dikenalkan pada kosakata pokoknya — z-buffer) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di pendalaman: z-buffer), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada z-buffer) bertumpu pada pakem kelompok ini: pipeline hibrida meraster visibilitas utama, meray efek pilihan. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal z-buffer) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi pendalaman: z-buffer) diambil kasus yang memuat z-buffer), lalu z-buffer) dikerjakan mengikuti pakem anggaran 16,7 milidetik per bingkai untuk 60 fps sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data z-buffer) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga z-buffer) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pendalaman: z-buffer). Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam z-buffer)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Perbandingan dengan pendekatan lain dalam z-buffer)" sebagai bekal masuk; tanpa bekal itu, z-buffer) kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal pendalaman: z-buffer) untuk dipakai pada bab berikutnya, "Besaran dan hubungan kunci pada depth buffer". Dalam susunan cabang Grafika, Antarmuka, dan Multimedia, subbab ini menempati simpul yang menghubungkan pendalaman: z-buffer) dengan pakem RT Cores Turing 2018 mempercepat ray tracing; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 10: Besaran dan hubungan kunci pada depth buffer</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Grafika 3D: Vertex, Matrix, dan Pipeline" (Bidang Ilmu Komputer, cabang Grafika, Antarmuka, dan Multimedia, kelompok Grafika Komputer dan Rendering). Isi bab bergerak melalui pengertian depth buffer dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar depth buffer; Mekanisme depth buffer langkah demi langkah; Pertanyaan terbuka terkait depth buffer. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan besaran dan hubungan kunci pada depth buffer sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian depth buffer dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan depth buffer secara tepat dalam rangkaian besaran dan hubungan kunci pada depth buffer. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok depth buffer tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian depth buffer dalam besaran dan hubungan kunci pada depth buffer</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: rendering tertunda memisahkan geometri dan pencahayaan (G-buffer); dimensi hitung terkait: Lumen Unreal Engine 5 mendekati iluminasi global</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah depth buffer, dibaca persis dalam pakem kelompok Grafika Komputer dan Rendering: RT Cores Turing 2018 mempercepat ray tracing. Unsur istilah yang menyusunnya (depth buffer) diurai lebih dulu, sebab kekeliruan pada besaran dan hubungan kunci pada depth buffer umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: anggaran 16,7 milidetik per bingkai untuk 60 fps. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks depth buffer.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada depth buffer, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang besaran dan hubungan kunci pada depth buffer yang memuat depth buffer: diketahui dan ditanyakan ditulis lebih dulu, pakem pipeline hibrida meraster visibilitas utama, meray efek pilihan diterapkan pada depth buffer baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada depth buffer diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada depth buffer, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini besaran dan hubungan kunci pada depth buffer dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar depth buffer") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, depth buffer meletakkan bekal bagi seluruh rangkaian besaran dan hubungan kunci pada depth buffer. Ke depan, hasilnya diteruskan ke "Besaran penentu dan hubungan dasar depth buffer", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Grafika, Antarmuka, dan Multimedia, pokok ini bertumpu pada pakem rendering tertunda memisahkan geometri dan pencahayaan (G-buffer) dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar depth buffer</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan depth buffer secara tepat dalam rangkaian besaran dan hubungan kunci pada depth buffer. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil depth buffer dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam besaran dan hubungan kunci pada depth buffer</li>
    <li>Pokok hubungan dasar depth buffer pada subbab ini</li>
    <li>Kerangka: Lumen Unreal Engine 5 mendekati iluminasi global; kerangka kerja terkait: rendering tertunda memisahkan geometri dan pencahayaan (G-buffer)</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti depth buffer sebagaimana dirumuskan pakem kelompok Grafika Komputer dan Rendering: pipeline hibrida meraster visibilitas utama, meray efek pilihan. Istilah penyusunnya — depth buffer — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam besaran dan hubungan kunci pada depth buffer. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur depth buffer diringkas oleh pakem kelompok berikut: Phong menaungi per piksel; Gouraud per verteks. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi depth buffer pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus depth buffer dari awal sampai akhir: rumusan soal, penerapan pakem Lumen Unreal Engine 5 mendekati iluminasi global pada depth buffer, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data depth buffer yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang depth buffer dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini besaran dan hubungan kunci pada depth buffer dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pengertian depth buffer dan kedudukannya dalam bab ini") dan subbab berikutnya ("Mekanisme depth buffer langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian depth buffer dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, depth buffer kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Mekanisme depth buffer langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Grafika, Antarmuka, dan Multimedia ditopang oleh pakem anggaran 16,7 milidetik per bingkai untuk 60 fps; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil depth buffer sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada depth buffer rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam besaran dan hubungan kunci pada depth buffer. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem Phong menaungi per piksel; Gouraud per verteks, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>C. Mekanisme depth buffer langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan depth buffer secara tepat dalam rangkaian besaran dan hubungan kunci pada depth buffer. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai depth buffer — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme depth buffer langkah demi langkah dalam besaran dan hubungan kunci pada depth buffer</li>
    <li>Kerangka: pipeline hibrida meraster visibilitas utama, meray efek pilihan; kerangka kerja terkait: RT Cores Turing 2018 mempercepat ray tracing</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah depth buffer, dibaca persis dalam pakem kelompok Grafika Komputer dan Rendering: Phong menaungi per piksel; Gouraud per verteks. Unsur istilah yang menyusunnya (depth buffer) diurai lebih dulu, sebab kekeliruan pada besaran dan hubungan kunci pada depth buffer umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: Lumen Unreal Engine 5 mendekati iluminasi global. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks depth buffer.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada depth buffer, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang besaran dan hubungan kunci pada depth buffer yang memuat depth buffer: diketahui dan ditanyakan ditulis lebih dulu, pakem pipeline hibrida meraster visibilitas utama, meray efek pilihan diterapkan pada depth buffer baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada depth buffer diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada depth buffer, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam besaran dan hubungan kunci pada depth buffer. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar depth buffer") dan subbab berikutnya ("Pertanyaan terbuka terkait depth buffer") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar depth buffer" sebagai bekal masuk; tanpa bekal itu, depth buffer kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait depth buffer", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Grafika, Antarmuka, dan Multimedia, pokok ini bertumpu pada pakem rendering tertunda memisahkan geometri dan pencahayaan (G-buffer) dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada depth buffer ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (Lumen Unreal Engine 5 mendekati iluminasi global); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>D. Pertanyaan terbuka terkait depth buffer</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan depth buffer secara tepat dalam rangkaian besaran dan hubungan kunci pada depth buffer. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil depth buffer dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait depth buffer dalam besaran dan hubungan kunci pada depth buffer</li>
    <li>Kerangka: Lumen Unreal Engine 5 mendekati iluminasi global; kerangka kerja terkait: anggaran 16,7 milidetik per bingkai untuk 60 fps</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah depth buffer, dibaca persis dalam pakem kelompok Grafika Komputer dan Rendering: rendering tertunda memisahkan geometri dan pencahayaan (G-buffer). Pembaca dikenalkan pada kosakata pokoknya — depth buffer — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di besaran dan hubungan kunci pada depth buffer, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: Phong menaungi per piksel; Gouraud per verteks. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks depth buffer.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada depth buffer, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang besaran dan hubungan kunci pada depth buffer yang memuat depth buffer: diketahui dan ditanyakan ditulis lebih dulu, pakem pipeline hibrida meraster visibilitas utama, meray efek pilihan diterapkan pada depth buffer baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada depth buffer diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada depth buffer, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini besaran dan hubungan kunci pada depth buffer dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Mekanisme depth buffer langkah demi langkah") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam depth buffer") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme depth buffer langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, depth buffer kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam depth buffer", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Grafika, Antarmuka, dan Multimedia, pokok ini bertumpu pada pakem anggaran 16,7 milidetik per bingkai untuk 60 fps dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>E. Perbandingan dengan pendekatan lain dalam depth buffer</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan depth buffer secara tepat dalam rangkaian besaran dan hubungan kunci pada depth buffer. Pada akhir subbab, pembaca sanggup membedakan depth buffer dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam besaran dan hubungan kunci pada depth buffer.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam depth buffer dalam besaran dan hubungan kunci pada depth buffer</li>
    <li>Kerangka: rendering tertunda memisahkan geometri dan pencahayaan (G-buffer); dimensi hitung terkait: Phong menaungi per piksel; Gouraud per verteks</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah depth buffer, dibaca persis dalam pakem kelompok Grafika Komputer dan Rendering: Lumen Unreal Engine 5 mendekati iluminasi global. Unsur istilah yang menyusunnya (depth buffer) diurai lebih dulu, sebab kekeliruan pada besaran dan hubungan kunci pada depth buffer umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: pipeline hibrida meraster visibilitas utama, meray efek pilihan. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks depth buffer.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada depth buffer, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang besaran dan hubungan kunci pada depth buffer yang memuat depth buffer: diketahui dan ditanyakan ditulis lebih dulu, pakem Phong menaungi per piksel; Gouraud per verteks diterapkan pada depth buffer baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada depth buffer diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada depth buffer, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam besaran dan hubungan kunci pada depth buffer. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait depth buffer") dan subbab berikutnya ("Sintesis sementara mengenai depth buffer") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait depth buffer" sebagai bekal masuk; tanpa bekal itu, depth buffer kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai depth buffer", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Grafika, Antarmuka, dan Multimedia, pokok ini bertumpu pada pakem RT Cores Turing 2018 mempercepat ray tracing dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>F. Sintesis sementara mengenai depth buffer</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan depth buffer secara tepat dalam rangkaian besaran dan hubungan kunci pada depth buffer. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok depth buffer tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai depth buffer dalam besaran dan hubungan kunci pada depth buffer</li>
    <li>Kerangka: pipeline hibrida meraster visibilitas utama, meray efek pilihan; dimensi hitung terkait: rendering tertunda memisahkan geometri dan pencahayaan (G-buffer)</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti depth buffer sebagaimana dirumuskan pakem kelompok Grafika Komputer dan Rendering: anggaran 16,7 milidetik per bingkai untuk 60 fps. Istilah penyusunnya — depth buffer — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam besaran dan hubungan kunci pada depth buffer. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur depth buffer diringkas oleh pakem kelompok berikut: pipeline hibrida meraster visibilitas utama, meray efek pilihan. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi depth buffer pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus depth buffer dari awal sampai akhir: rumusan soal, penerapan pakem rendering tertunda memisahkan geometri dan pencahayaan (G-buffer) pada depth buffer, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data depth buffer yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang depth buffer dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam besaran dan hubungan kunci pada depth buffer. Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam depth buffer") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Perbandingan dengan pendekatan lain dalam depth buffer" sebagai bekal masuk; tanpa bekal itu, depth buffer kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal besaran dan hubungan kunci pada depth buffer untuk dipakai pada bab berikutnya, "Perbandingan pendekatan dalam memahami aplikasi (game, CAD, visualisasi)". Kedudukan subbab ini pada cabang Grafika, Antarmuka, dan Multimedia ditopang oleh pakem Phong menaungi per piksel; Gouraud per verteks; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil depth buffer sebagai bahan mentahnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 11: Perbandingan pendekatan dalam memahami aplikasi (game, CAD, visualisasi)</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Grafika 3D: Vertex, Matrix, dan Pipeline" (Bidang Ilmu Komputer, cabang Grafika, Antarmuka, dan Multimedia, kelompok Grafika Komputer dan Rendering). Isi bab bergerak melalui pengertian aplikasi (game, CAD, visualisasi) dan kedudukannya dalam bab ini; Mekanisme aplikasi (game, CAD, visualisasi) langkah demi langkah; Bukti, data, dan contoh pendukung aplikasi (game, CAD, visualisasi); Penerapan aplikasi (game, CAD, visualisasi) pada kasus nyata. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan perbandingan pendekatan dalam memahami aplikasi (game, CAD, visualisasi) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian aplikasi (game, CAD, visualisasi) dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (game, CAD, visualisasi) secara tepat dalam rangkaian perbandingan pendekatan dalam memahami aplikasi (game, CAD, visualisasi). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai aplikasi (game — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian aplikasi (game dalam perbandingan pendekatan dalam memahami aplikasi (game, CAD, visualisasi)</li>
    <li>Pokok visualisasi) pada subbab ini</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: anggaran 16,7 milidetik per bingkai untuk 60 fps; dimensi hitung terkait: pipeline hibrida meraster visibilitas utama, meray efek pilihan</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi (game, CAD, visualisasi) dipahami mengikuti pakem kelompok Grafika Komputer dan Rendering — RT Cores Turing 2018 mempercepat ray tracing. Pembaca dikenalkan pada kosakata pokoknya — aplikasi (game; visualisasi) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di perbandingan pendekatan dalam memahami aplikasi (game, CAD, visualisasi), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi (game, CAD, visualisasi) bertumpu pada pakem kelompok ini: pipeline hibrida meraster visibilitas utama, meray efek pilihan. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi (game, CAD, visualisasi) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi perbandingan pendekatan dalam memahami aplikasi (game, CAD, visualisasi) diambil kasus yang memuat aplikasi (game, lalu aplikasi (game, CAD, visualisasi) dikerjakan mengikuti pakem Lumen Unreal Engine 5 mendekati iluminasi global sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi (game dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi (game, CAD, visualisasi) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini perbandingan pendekatan dalam memahami aplikasi (game, CAD, visualisasi) dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Mekanisme aplikasi (game, CAD, visualisasi) langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, aplikasi (game, CAD, visualisasi) meletakkan bekal bagi seluruh rangkaian perbandingan pendekatan dalam memahami aplikasi (game, CAD, visualisasi). Ke depan, hasilnya diteruskan ke "Mekanisme aplikasi (game, CAD, visualisasi) langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Grafika, Antarmuka, dan Multimedia, subbab ini menempati simpul yang menghubungkan perbandingan pendekatan dalam memahami aplikasi (game, CAD, visualisasi) dengan pakem Phong menaungi per piksel; Gouraud per verteks; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>B. Mekanisme aplikasi (game, CAD, visualisasi) langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (game, CAD, visualisasi) secara tepat dalam rangkaian perbandingan pendekatan dalam memahami aplikasi (game, CAD, visualisasi). Pada akhir subbab, pembaca sanggup membedakan aplikasi (game dari visualisasi) dan memilih pendekatan yang tepat untuk masing-masing di dalam perbandingan pendekatan dalam memahami aplikasi (game, CAD, visualisasi).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme aplikasi (game dalam perbandingan pendekatan dalam memahami aplikasi (game, CAD, visualisasi)</li>
    <li>Pokok visualisasi) langkah demi langkah pada subbab ini</li>
    <li>Kerangka: anggaran 16,7 milidetik per bingkai untuk 60 fps; kerangka kerja terkait: Lumen Unreal Engine 5 mendekati iluminasi global</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aplikasi (game, CAD, visualisasi) sebagaimana dirumuskan pakem kelompok Grafika Komputer dan Rendering: Phong menaungi per piksel; Gouraud per verteks. Istilah penyusunnya — aplikasi (game; visualisasi) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam perbandingan pendekatan dalam memahami aplikasi (game, CAD, visualisasi). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aplikasi (game, CAD, visualisasi) diringkas oleh pakem kelompok berikut: Lumen Unreal Engine 5 mendekati iluminasi global. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aplikasi (game, CAD, visualisasi) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aplikasi (game dari awal sampai akhir: rumusan soal, penerapan pakem RT Cores Turing 2018 mempercepat ray tracing pada aplikasi (game, CAD, visualisasi), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aplikasi (game yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aplikasi (game, CAD, visualisasi) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam perbandingan pendekatan dalam memahami aplikasi (game, CAD, visualisasi). Ruang subbab sebelumnya ("Pengertian aplikasi (game, CAD, visualisasi) dan kedudukannya dalam bab ini") dan subbab berikutnya ("Bukti, data, dan contoh pendukung aplikasi (game, CAD, visualisasi)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian aplikasi (game, CAD, visualisasi) dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, aplikasi (game, CAD, visualisasi) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung aplikasi (game, CAD, visualisasi)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Grafika, Antarmuka, dan Multimedia ditopang oleh pakem anggaran 16,7 milidetik per bingkai untuk 60 fps; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aplikasi (game, CAD, visualisasi) sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada aplikasi (game, CAD, visualisasi) rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam perbandingan pendekatan dalam memahami aplikasi (game, CAD, visualisasi). Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem Lumen Unreal Engine 5 mendekati iluminasi global, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>C. Bukti, data, dan contoh pendukung aplikasi (game, CAD, visualisasi)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (game, CAD, visualisasi) secara tepat dalam rangkaian perbandingan pendekatan dalam memahami aplikasi (game, CAD, visualisasi). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok aplikasi (game tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam perbandingan pendekatan dalam memahami aplikasi (game, CAD, visualisasi)</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung aplikasi (game pada subbab ini</li>
    <li>Kerangka: RT Cores Turing 2018 mempercepat ray tracing; kerangka kerja terkait: rendering tertunda memisahkan geometri dan pencahayaan (G-buffer)</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi (game, CAD, visualisasi) dipahami mengikuti pakem kelompok Grafika Komputer dan Rendering — Phong menaungi per piksel; Gouraud per verteks. Istilah penyusunnya — aplikasi (game; visualisasi) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam perbandingan pendekatan dalam memahami aplikasi (game, CAD, visualisasi). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi (game, CAD, visualisasi) bertumpu pada pakem kelompok ini: Lumen Unreal Engine 5 mendekati iluminasi global. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi (game, CAD, visualisasi) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi perbandingan pendekatan dalam memahami aplikasi (game, CAD, visualisasi) diambil kasus yang memuat aplikasi (game, lalu aplikasi (game, CAD, visualisasi) dikerjakan mengikuti pakem rendering tertunda memisahkan geometri dan pencahayaan (G-buffer) sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi (game dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi (game, CAD, visualisasi) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam perbandingan pendekatan dalam memahami aplikasi (game, CAD, visualisasi). Ruang subbab sebelumnya ("Mekanisme aplikasi (game, CAD, visualisasi) langkah demi langkah") dan subbab berikutnya ("Penerapan aplikasi (game, CAD, visualisasi) pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme aplikasi (game, CAD, visualisasi) langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, aplikasi (game, CAD, visualisasi) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan aplikasi (game, CAD, visualisasi) pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Grafika, Antarmuka, dan Multimedia, subbab ini menempati simpul yang menghubungkan perbandingan pendekatan dalam memahami aplikasi (game, CAD, visualisasi) dengan pakem pipeline hibrida meraster visibilitas utama, meray efek pilihan; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>D. Penerapan aplikasi (game, CAD, visualisasi) pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (game, CAD, visualisasi) secara tepat dalam rangkaian perbandingan pendekatan dalam memahami aplikasi (game, CAD, visualisasi). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil aplikasi (game dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan aplikasi (game dalam perbandingan pendekatan dalam memahami aplikasi (game, CAD, visualisasi)</li>
    <li>Pokok visualisasi) pada kasus nyata pada subbab ini</li>
    <li>Kerangka: anggaran 16,7 milidetik per bingkai untuk 60 fps; kerangka kerja terkait: pipeline hibrida meraster visibilitas utama, meray efek pilihan</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi (game, CAD, visualisasi) dipahami mengikuti pakem kelompok Grafika Komputer dan Rendering — RT Cores Turing 2018 mempercepat ray tracing. Unsur istilah yang menyusunnya (aplikasi (game; visualisasi)) diurai lebih dulu, sebab kekeliruan pada perbandingan pendekatan dalam memahami aplikasi (game, CAD, visualisasi) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi (game, CAD, visualisasi) bertumpu pada pakem kelompok ini: rendering tertunda memisahkan geometri dan pencahayaan (G-buffer). Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi (game, CAD, visualisasi) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi perbandingan pendekatan dalam memahami aplikasi (game, CAD, visualisasi) diambil kasus yang memuat aplikasi (game, lalu aplikasi (game, CAD, visualisasi) dikerjakan mengikuti pakem Phong menaungi per piksel; Gouraud per verteks sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi (game dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi (game, CAD, visualisasi) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam perbandingan pendekatan dalam memahami aplikasi (game, CAD, visualisasi). Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung aplikasi (game, CAD, visualisasi)") dan subbab berikutnya ("Pertanyaan terbuka terkait aplikasi (game, CAD, visualisasi)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung aplikasi (game, CAD, visualisasi)" sebagai bekal masuk; tanpa bekal itu, aplikasi (game, CAD, visualisasi) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait aplikasi (game, CAD, visualisasi)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Grafika, Antarmuka, dan Multimedia, subbab ini menempati simpul yang menghubungkan perbandingan pendekatan dalam memahami aplikasi (game, CAD, visualisasi) dengan pakem pipeline hibrida meraster visibilitas utama, meray efek pilihan; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada aplikasi (game, CAD, visualisasi), kekeliruan khas pembaca adalah tertukar antara aplikasi (game dan visualisasi), serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>E. Pertanyaan terbuka terkait aplikasi (game, CAD, visualisasi)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (game, CAD, visualisasi) secara tepat dalam rangkaian perbandingan pendekatan dalam memahami aplikasi (game, CAD, visualisasi). Pada akhir subbab, pembaca sanggup membedakan aplikasi (game dari visualisasi) dan memilih pendekatan yang tepat untuk masing-masing di dalam perbandingan pendekatan dalam memahami aplikasi (game, CAD, visualisasi).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait aplikasi (game dalam perbandingan pendekatan dalam memahami aplikasi (game, CAD, visualisasi)</li>
    <li>Pokok visualisasi) pada subbab ini</li>
    <li>Kerangka: pipeline hibrida meraster visibilitas utama, meray efek pilihan; kerangka kerja terkait: Lumen Unreal Engine 5 mendekati iluminasi global</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi (game, CAD, visualisasi), dibaca persis dalam pakem kelompok Grafika Komputer dan Rendering: pipeline hibrida meraster visibilitas utama, meray efek pilihan. Pembaca dikenalkan pada kosakata pokoknya — aplikasi (game; visualisasi) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di perbandingan pendekatan dalam memahami aplikasi (game, CAD, visualisasi), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: anggaran 16,7 milidetik per bingkai untuk 60 fps. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi (game, CAD, visualisasi).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi (game, CAD, visualisasi), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang perbandingan pendekatan dalam memahami aplikasi (game, CAD, visualisasi) yang memuat aplikasi (game: diketahui dan ditanyakan ditulis lebih dulu, pakem rendering tertunda memisahkan geometri dan pencahayaan (G-buffer) diterapkan pada aplikasi (game, CAD, visualisasi) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi (game diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi (game, CAD, visualisasi), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam perbandingan pendekatan dalam memahami aplikasi (game, CAD, visualisasi). Ruang subbab sebelumnya ("Penerapan aplikasi (game, CAD, visualisasi) pada kasus nyata") dan subbab berikutnya ("Sejarah singkat pemahaman tentang aplikasi (game, CAD, visualisasi)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan aplikasi (game, CAD, visualisasi) pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, aplikasi (game, CAD, visualisasi) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang aplikasi (game, CAD, visualisasi)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Grafika, Antarmuka, dan Multimedia, pokok ini bertumpu pada pakem Phong menaungi per piksel; Gouraud per verteks dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>F. Sejarah singkat pemahaman tentang aplikasi (game, CAD, visualisasi)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (game, CAD, visualisasi) secara tepat dalam rangkaian perbandingan pendekatan dalam memahami aplikasi (game, CAD, visualisasi). Pada akhir subbab, pembaca sanggup membedakan aplikasi (game dari visualisasi) dan memilih pendekatan yang tepat untuk masing-masing di dalam perbandingan pendekatan dalam memahami aplikasi (game, CAD, visualisasi).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang aplikasi (game dalam perbandingan pendekatan dalam memahami aplikasi (game, CAD, visualisasi)</li>
    <li>Pokok visualisasi) pada subbab ini</li>
    <li>Kerangka: Phong menaungi per piksel; Gouraud per verteks; dimensi hitung terkait: Lumen Unreal Engine 5 mendekati iluminasi global</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi (game, CAD, visualisasi) dipahami mengikuti pakem kelompok Grafika Komputer dan Rendering — Lumen Unreal Engine 5 mendekati iluminasi global. Istilah penyusunnya — aplikasi (game; visualisasi) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam perbandingan pendekatan dalam memahami aplikasi (game, CAD, visualisasi). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi (game, CAD, visualisasi) bertumpu pada pakem kelompok ini: RT Cores Turing 2018 mempercepat ray tracing. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi (game, CAD, visualisasi) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi perbandingan pendekatan dalam memahami aplikasi (game, CAD, visualisasi) diambil kasus yang memuat aplikasi (game, lalu aplikasi (game, CAD, visualisasi) dikerjakan mengikuti pakem Phong menaungi per piksel; Gouraud per verteks sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi (game dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi (game, CAD, visualisasi) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam perbandingan pendekatan dalam memahami aplikasi (game, CAD, visualisasi). Ruang subbab sebelumnya ("Pertanyaan terbuka terkait aplikasi (game, CAD, visualisasi)") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan aplikasi (game, CAD, visualisasi)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait aplikasi (game, CAD, visualisasi)" sebagai bekal masuk; tanpa bekal itu, aplikasi (game, CAD, visualisasi) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan aplikasi (game, CAD, visualisasi)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Grafika, Antarmuka, dan Multimedia, subbab ini menempati simpul yang menghubungkan perbandingan pendekatan dalam memahami aplikasi (game, CAD, visualisasi) dengan pakem anggaran 16,7 milidetik per bingkai untuk 60 fps; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>G. Teknik pengukuran yang terkait dengan aplikasi (game, CAD, visualisasi)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (game, CAD, visualisasi) secara tepat dalam rangkaian perbandingan pendekatan dalam memahami aplikasi (game, CAD, visualisasi). Pada akhir subbab, pembaca sanggup membedakan aplikasi (game dari visualisasi) dan memilih pendekatan yang tepat untuk masing-masing di dalam perbandingan pendekatan dalam memahami aplikasi (game, CAD, visualisasi).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan aplikasi (game dalam perbandingan pendekatan dalam memahami aplikasi (game, CAD, visualisasi)</li>
    <li>Pokok visualisasi) pada subbab ini</li>
    <li>Kerangka: Lumen Unreal Engine 5 mendekati iluminasi global; dimensi hitung terkait: anggaran 16,7 milidetik per bingkai untuk 60 fps</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi (game, CAD, visualisasi) dipahami mengikuti pakem kelompok Grafika Komputer dan Rendering — anggaran 16,7 milidetik per bingkai untuk 60 fps. Unsur istilah yang menyusunnya (aplikasi (game; visualisasi)) diurai lebih dulu, sebab kekeliruan pada perbandingan pendekatan dalam memahami aplikasi (game, CAD, visualisasi) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi (game, CAD, visualisasi) bertumpu pada pakem kelompok ini: rendering tertunda memisahkan geometri dan pencahayaan (G-buffer). Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi (game, CAD, visualisasi) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi perbandingan pendekatan dalam memahami aplikasi (game, CAD, visualisasi) diambil kasus yang memuat aplikasi (game, lalu aplikasi (game, CAD, visualisasi) dikerjakan mengikuti pakem RT Cores Turing 2018 mempercepat ray tracing sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi (game dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi (game, CAD, visualisasi) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam perbandingan pendekatan dalam memahami aplikasi (game, CAD, visualisasi). Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang aplikasi (game, CAD, visualisasi)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang aplikasi (game, CAD, visualisasi)" sebagai bekal masuk; tanpa bekal itu, aplikasi (game, CAD, visualisasi) kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal perbandingan pendekatan dalam memahami aplikasi (game, CAD, visualisasi) untuk dipakai pada bab berikutnya, "Batas keabsahan uraian tentang rasterization pipeline". Dalam susunan cabang Grafika, Antarmuka, dan Multimedia, subbab ini menempati simpul yang menghubungkan perbandingan pendekatan dalam memahami aplikasi (game, CAD, visualisasi) dengan pakem Lumen Unreal Engine 5 mendekati iluminasi global; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada aplikasi (game, CAD, visualisasi), kekeliruan khas pembaca adalah tertukar antara aplikasi (game dan visualisasi), serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 12: Batas keabsahan uraian tentang rasterization pipeline</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Grafika 3D: Vertex, Matrix, dan Pipeline" (Bidang Ilmu Komputer, cabang Grafika, Antarmuka, dan Multimedia, kelompok Grafika Komputer dan Rendering). Isi bab bergerak melalui besaran penentu dan hubungan dasar rasterization pipeline; Bukti, data, dan contoh pendukung rasterization pipeline; Penerapan rasterization pipeline pada kasus nyata; Batas keabsahan dan kegagalan model rasterization pipeline. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan batas keabsahan uraian tentang rasterization pipeline sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar rasterization pipeline</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan rasterization pipeline secara tepat dalam rangkaian batas keabsahan uraian tentang rasterization pipeline. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok rasterization pipeline tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam batas keabsahan uraian tentang rasterization pipeline</li>
    <li>Pokok hubungan dasar rasterization pipeline pada subbab ini</li>
    <li>Kerangka: anggaran 16,7 milidetik per bingkai untuk 60 fps; dimensi hitung terkait: RT Cores Turing 2018 mempercepat ray tracing</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: rasterization pipeline dipahami mengikuti pakem kelompok Grafika Komputer dan Rendering — pipeline hibrida meraster visibilitas utama, meray efek pilihan. Pembaca dikenalkan pada kosakata pokoknya — rasterization pipeline — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di batas keabsahan uraian tentang rasterization pipeline, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada rasterization pipeline bertumpu pada pakem kelompok ini: anggaran 16,7 milidetik per bingkai untuk 60 fps. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal rasterization pipeline dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi batas keabsahan uraian tentang rasterization pipeline diambil kasus yang memuat rasterization pipeline, lalu rasterization pipeline dikerjakan mengikuti pakem rendering tertunda memisahkan geometri dan pencahayaan (G-buffer) sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data rasterization pipeline dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga rasterization pipeline harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini batas keabsahan uraian tentang rasterization pipeline dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung rasterization pipeline") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, rasterization pipeline meletakkan bekal bagi seluruh rangkaian batas keabsahan uraian tentang rasterization pipeline. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung rasterization pipeline", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Grafika, Antarmuka, dan Multimedia, subbab ini menempati simpul yang menghubungkan batas keabsahan uraian tentang rasterization pipeline dengan pakem Phong menaungi per piksel; Gouraud per verteks; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada rasterization pipeline, kekeliruan khas pembaca adalah tertukar antara rasterization pipeline dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung rasterization pipeline</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan rasterization pipeline secara tepat dalam rangkaian batas keabsahan uraian tentang rasterization pipeline. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil rasterization pipeline dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam batas keabsahan uraian tentang rasterization pipeline</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung rasterization pipeline pada subbab ini</li>
    <li>Kerangka: anggaran 16,7 milidetik per bingkai untuk 60 fps; kerangka kerja terkait: Lumen Unreal Engine 5 mendekati iluminasi global</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti rasterization pipeline sebagaimana dirumuskan pakem kelompok Grafika Komputer dan Rendering: pipeline hibrida meraster visibilitas utama, meray efek pilihan. Pembaca dikenalkan pada kosakata pokoknya — rasterization pipeline — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di batas keabsahan uraian tentang rasterization pipeline, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur rasterization pipeline diringkas oleh pakem kelompok berikut: Phong menaungi per piksel; Gouraud per verteks. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi rasterization pipeline pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus rasterization pipeline dari awal sampai akhir: rumusan soal, penerapan pakem rendering tertunda memisahkan geometri dan pencahayaan (G-buffer) pada rasterization pipeline, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data rasterization pipeline yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang rasterization pipeline dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam batas keabsahan uraian tentang rasterization pipeline. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar rasterization pipeline") dan subbab berikutnya ("Penerapan rasterization pipeline pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar rasterization pipeline" sebagai bekal masuk; tanpa bekal itu, rasterization pipeline kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan rasterization pipeline pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Grafika, Antarmuka, dan Multimedia ditopang oleh pakem anggaran 16,7 milidetik per bingkai untuk 60 fps; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil rasterization pipeline sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>C. Penerapan rasterization pipeline pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan rasterization pipeline secara tepat dalam rangkaian batas keabsahan uraian tentang rasterization pipeline. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok rasterization pipeline tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan rasterization pipeline pada kasus nyata dalam batas keabsahan uraian tentang rasterization pipeline</li>
    <li>Kerangka: Phong menaungi per piksel; Gouraud per verteks; kerangka kerja terkait: anggaran 16,7 milidetik per bingkai untuk 60 fps</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: rasterization pipeline dipahami mengikuti pakem kelompok Grafika Komputer dan Rendering — pipeline hibrida meraster visibilitas utama, meray efek pilihan. Unsur istilah yang menyusunnya (rasterization pipeline) diurai lebih dulu, sebab kekeliruan pada batas keabsahan uraian tentang rasterization pipeline umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada rasterization pipeline bertumpu pada pakem kelompok ini: Phong menaungi per piksel; Gouraud per verteks. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal rasterization pipeline dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi batas keabsahan uraian tentang rasterization pipeline diambil kasus yang memuat rasterization pipeline, lalu rasterization pipeline dikerjakan mengikuti pakem RT Cores Turing 2018 mempercepat ray tracing sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data rasterization pipeline dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga rasterization pipeline harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini batas keabsahan uraian tentang rasterization pipeline dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung rasterization pipeline") dan subbab berikutnya ("Batas keabsahan dan kegagalan model rasterization pipeline") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung rasterization pipeline" sebagai bekal masuk; tanpa bekal itu, rasterization pipeline kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model rasterization pipeline", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Grafika, Antarmuka, dan Multimedia, subbab ini menempati simpul yang menghubungkan batas keabsahan uraian tentang rasterization pipeline dengan pakem Lumen Unreal Engine 5 mendekati iluminasi global; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada rasterization pipeline, kekeliruan khas pembaca adalah tertukar antara rasterization pipeline dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>D. Batas keabsahan dan kegagalan model rasterization pipeline</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan rasterization pipeline secara tepat dalam rangkaian batas keabsahan uraian tentang rasterization pipeline. Pada akhir subbab, pembaca sanggup membedakan rasterization pipeline dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam batas keabsahan uraian tentang rasterization pipeline.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam batas keabsahan uraian tentang rasterization pipeline</li>
    <li>Pokok kegagalan model rasterization pipeline pada subbab ini</li>
    <li>Kerangka: anggaran 16,7 milidetik per bingkai untuk 60 fps; kerangka kerja terkait: pipeline hibrida meraster visibilitas utama, meray efek pilihan</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: rasterization pipeline dipahami mengikuti pakem kelompok Grafika Komputer dan Rendering — pipeline hibrida meraster visibilitas utama, meray efek pilihan. Unsur istilah yang menyusunnya (rasterization pipeline) diurai lebih dulu, sebab kekeliruan pada batas keabsahan uraian tentang rasterization pipeline umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada rasterization pipeline bertumpu pada pakem kelompok ini: RT Cores Turing 2018 mempercepat ray tracing. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal rasterization pipeline dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi batas keabsahan uraian tentang rasterization pipeline diambil kasus yang memuat rasterization pipeline, lalu rasterization pipeline dikerjakan mengikuti pakem Lumen Unreal Engine 5 mendekati iluminasi global sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data rasterization pipeline dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga rasterization pipeline harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam batas keabsahan uraian tentang rasterization pipeline. Ruang subbab sebelumnya ("Penerapan rasterization pipeline pada kasus nyata") dan subbab berikutnya ("Pertanyaan terbuka terkait rasterization pipeline") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan rasterization pipeline pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, rasterization pipeline kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait rasterization pipeline", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Grafika, Antarmuka, dan Multimedia, subbab ini menempati simpul yang menghubungkan batas keabsahan uraian tentang rasterization pipeline dengan pakem anggaran 16,7 milidetik per bingkai untuk 60 fps; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>E. Pertanyaan terbuka terkait rasterization pipeline</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan rasterization pipeline secara tepat dalam rangkaian batas keabsahan uraian tentang rasterization pipeline. Pada akhir subbab, pembaca sanggup membedakan rasterization pipeline dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam batas keabsahan uraian tentang rasterization pipeline.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait rasterization pipeline dalam batas keabsahan uraian tentang rasterization pipeline</li>
    <li>Kerangka: RT Cores Turing 2018 mempercepat ray tracing; kerangka kerja terkait: Lumen Unreal Engine 5 mendekati iluminasi global</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah rasterization pipeline, dibaca persis dalam pakem kelompok Grafika Komputer dan Rendering: pipeline hibrida meraster visibilitas utama, meray efek pilihan. Istilah penyusunnya — rasterization pipeline — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam batas keabsahan uraian tentang rasterization pipeline. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: RT Cores Turing 2018 mempercepat ray tracing. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks rasterization pipeline.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada rasterization pipeline, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang batas keabsahan uraian tentang rasterization pipeline yang memuat rasterization pipeline: diketahui dan ditanyakan ditulis lebih dulu, pakem rendering tertunda memisahkan geometri dan pencahayaan (G-buffer) diterapkan pada rasterization pipeline baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada rasterization pipeline diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada rasterization pipeline, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini batas keabsahan uraian tentang rasterization pipeline dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model rasterization pipeline") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam rasterization pipeline") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model rasterization pipeline" sebagai bekal masuk; tanpa bekal itu, rasterization pipeline kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam rasterization pipeline", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Grafika, Antarmuka, dan Multimedia, pokok ini bertumpu pada pakem anggaran 16,7 milidetik per bingkai untuk 60 fps dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>F. Perbandingan dengan pendekatan lain dalam rasterization pipeline</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan rasterization pipeline secara tepat dalam rangkaian batas keabsahan uraian tentang rasterization pipeline. Pada akhir subbab, pembaca sanggup membedakan rasterization pipeline dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam batas keabsahan uraian tentang rasterization pipeline.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam rasterization pipeline dalam batas keabsahan uraian tentang rasterization pipeline</li>
    <li>Kerangka: anggaran 16,7 milidetik per bingkai untuk 60 fps; kerangka kerja terkait: pipeline hibrida meraster visibilitas utama, meray efek pilihan</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: rasterization pipeline dipahami mengikuti pakem kelompok Grafika Komputer dan Rendering — pipeline hibrida meraster visibilitas utama, meray efek pilihan. Istilah penyusunnya — rasterization pipeline — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam batas keabsahan uraian tentang rasterization pipeline. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada rasterization pipeline bertumpu pada pakem kelompok ini: Lumen Unreal Engine 5 mendekati iluminasi global. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal rasterization pipeline dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi batas keabsahan uraian tentang rasterization pipeline diambil kasus yang memuat rasterization pipeline, lalu rasterization pipeline dikerjakan mengikuti pakem RT Cores Turing 2018 mempercepat ray tracing sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data rasterization pipeline dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga rasterization pipeline harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam batas keabsahan uraian tentang rasterization pipeline. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait rasterization pipeline") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait rasterization pipeline" sebagai bekal masuk; tanpa bekal itu, rasterization pipeline kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal batas keabsahan uraian tentang rasterization pipeline untuk dipakai pada bab berikutnya, "Pendalaman: aplikasi (game, CAD, visualisasi)". Dalam susunan cabang Grafika, Antarmuka, dan Multimedia, subbab ini menempati simpul yang menghubungkan batas keabsahan uraian tentang rasterization pipeline dengan pakem Phong menaungi per piksel; Gouraud per verteks; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 13: Pendalaman: aplikasi (game, CAD, visualisasi)</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Grafika 3D: Vertex, Matrix, dan Pipeline" (Bidang Ilmu Komputer, cabang Grafika, Antarmuka, dan Multimedia, kelompok Grafika Komputer dan Rendering). Isi bab bergerak melalui mekanisme aplikasi (game, CAD, visualisasi) langkah demi langkah; Salah tafsir yang lazim mengenai aplikasi (game, CAD, visualisasi); Pertanyaan terbuka terkait aplikasi (game, CAD, visualisasi); Teknik pengukuran yang terkait dengan aplikasi (game, CAD, visualisasi). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan pendalaman: aplikasi (game, CAD, visualisasi) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Mekanisme aplikasi (game, CAD, visualisasi) langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (game, CAD, visualisasi) secara tepat dalam rangkaian pendalaman: aplikasi (game, CAD, visualisasi). Pada akhir subbab, pembaca sanggup membedakan aplikasi (game dari visualisasi) dan memilih pendekatan yang tepat untuk masing-masing di dalam pendalaman: aplikasi (game, CAD, visualisasi).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme aplikasi (game dalam pendalaman: aplikasi (game, CAD, visualisasi)</li>
    <li>Pokok visualisasi) langkah demi langkah pada subbab ini</li>
    <li>Kerangka: Phong menaungi per piksel; Gouraud per verteks; kerangka kerja terkait: Lumen Unreal Engine 5 mendekati iluminasi global</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi (game, CAD, visualisasi) dipahami mengikuti pakem kelompok Grafika Komputer dan Rendering — pipeline hibrida meraster visibilitas utama, meray efek pilihan. Unsur istilah yang menyusunnya (aplikasi (game; visualisasi)) diurai lebih dulu, sebab kekeliruan pada pendalaman: aplikasi (game, CAD, visualisasi) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi (game, CAD, visualisasi) bertumpu pada pakem kelompok ini: RT Cores Turing 2018 mempercepat ray tracing. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi (game, CAD, visualisasi) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi pendalaman: aplikasi (game, CAD, visualisasi) diambil kasus yang memuat aplikasi (game, lalu aplikasi (game, CAD, visualisasi) dikerjakan mengikuti pakem rendering tertunda memisahkan geometri dan pencahayaan (G-buffer) sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi (game dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi (game, CAD, visualisasi) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pendalaman: aplikasi (game, CAD, visualisasi). Ruang subbab berikutnya ("Salah tafsir yang lazim mengenai aplikasi (game, CAD, visualisasi)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, aplikasi (game, CAD, visualisasi) meletakkan bekal bagi seluruh rangkaian pendalaman: aplikasi (game, CAD, visualisasi). Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai aplikasi (game, CAD, visualisasi)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Grafika, Antarmuka, dan Multimedia, subbab ini menempati simpul yang menghubungkan pendalaman: aplikasi (game, CAD, visualisasi) dengan pakem Phong menaungi per piksel; Gouraud per verteks; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada aplikasi (game, CAD, visualisasi), kekeliruan khas pembaca adalah tertukar antara aplikasi (game dan visualisasi), serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>B. Salah tafsir yang lazim mengenai aplikasi (game, CAD, visualisasi)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (game, CAD, visualisasi) secara tepat dalam rangkaian pendalaman: aplikasi (game, CAD, visualisasi). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil aplikasi (game dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai aplikasi (game dalam pendalaman: aplikasi (game, CAD, visualisasi)</li>
    <li>Pokok visualisasi) pada subbab ini</li>
    <li>Kerangka: Lumen Unreal Engine 5 mendekati iluminasi global; kerangka kerja terkait: RT Cores Turing 2018 mempercepat ray tracing</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi (game, CAD, visualisasi), dibaca persis dalam pakem kelompok Grafika Komputer dan Rendering: rendering tertunda memisahkan geometri dan pencahayaan (G-buffer). Pembaca dikenalkan pada kosakata pokoknya — aplikasi (game; visualisasi) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di pendalaman: aplikasi (game, CAD, visualisasi), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: Lumen Unreal Engine 5 mendekati iluminasi global. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi (game, CAD, visualisasi).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi (game, CAD, visualisasi), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang pendalaman: aplikasi (game, CAD, visualisasi) yang memuat aplikasi (game: diketahui dan ditanyakan ditulis lebih dulu, pakem RT Cores Turing 2018 mempercepat ray tracing diterapkan pada aplikasi (game, CAD, visualisasi) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi (game diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi (game, CAD, visualisasi), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pendalaman: aplikasi (game, CAD, visualisasi). Ruang subbab sebelumnya ("Mekanisme aplikasi (game, CAD, visualisasi) langkah demi langkah") dan subbab berikutnya ("Pertanyaan terbuka terkait aplikasi (game, CAD, visualisasi)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme aplikasi (game, CAD, visualisasi) langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, aplikasi (game, CAD, visualisasi) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait aplikasi (game, CAD, visualisasi)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Grafika, Antarmuka, dan Multimedia, pokok ini bertumpu pada pakem Phong menaungi per piksel; Gouraud per verteks dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada aplikasi (game, CAD, visualisasi) ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (Lumen Unreal Engine 5 mendekati iluminasi global); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>C. Pertanyaan terbuka terkait aplikasi (game, CAD, visualisasi)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (game, CAD, visualisasi) secara tepat dalam rangkaian pendalaman: aplikasi (game, CAD, visualisasi). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok aplikasi (game tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait aplikasi (game dalam pendalaman: aplikasi (game, CAD, visualisasi)</li>
    <li>Pokok visualisasi) pada subbab ini</li>
    <li>Kerangka: anggaran 16,7 milidetik per bingkai untuk 60 fps; dimensi hitung terkait: Lumen Unreal Engine 5 mendekati iluminasi global</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi (game, CAD, visualisasi), dibaca persis dalam pakem kelompok Grafika Komputer dan Rendering: Phong menaungi per piksel; Gouraud per verteks. Unsur istilah yang menyusunnya (aplikasi (game; visualisasi)) diurai lebih dulu, sebab kekeliruan pada pendalaman: aplikasi (game, CAD, visualisasi) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: pipeline hibrida meraster visibilitas utama, meray efek pilihan. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi (game, CAD, visualisasi).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi (game, CAD, visualisasi), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang pendalaman: aplikasi (game, CAD, visualisasi) yang memuat aplikasi (game: diketahui dan ditanyakan ditulis lebih dulu, pakem rendering tertunda memisahkan geometri dan pencahayaan (G-buffer) diterapkan pada aplikasi (game, CAD, visualisasi) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi (game diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi (game, CAD, visualisasi), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pendalaman: aplikasi (game, CAD, visualisasi). Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai aplikasi (game, CAD, visualisasi)") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan aplikasi (game, CAD, visualisasi)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai aplikasi (game, CAD, visualisasi)" sebagai bekal masuk; tanpa bekal itu, aplikasi (game, CAD, visualisasi) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan aplikasi (game, CAD, visualisasi)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Grafika, Antarmuka, dan Multimedia, pokok ini bertumpu pada pakem RT Cores Turing 2018 mempercepat ray tracing dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>D. Teknik pengukuran yang terkait dengan aplikasi (game, CAD, visualisasi)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (game, CAD, visualisasi) secara tepat dalam rangkaian pendalaman: aplikasi (game, CAD, visualisasi). Pada akhir subbab, pembaca sanggup membedakan aplikasi (game dari visualisasi) dan memilih pendekatan yang tepat untuk masing-masing di dalam pendalaman: aplikasi (game, CAD, visualisasi).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan aplikasi (game dalam pendalaman: aplikasi (game, CAD, visualisasi)</li>
    <li>Pokok visualisasi) pada subbab ini</li>
    <li>Kerangka: Phong menaungi per piksel; Gouraud per verteks; dimensi hitung terkait: Lumen Unreal Engine 5 mendekati iluminasi global</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi (game, CAD, visualisasi) dipahami mengikuti pakem kelompok Grafika Komputer dan Rendering — rendering tertunda memisahkan geometri dan pencahayaan (G-buffer). Istilah penyusunnya — aplikasi (game; visualisasi) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam pendalaman: aplikasi (game, CAD, visualisasi). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi (game, CAD, visualisasi) bertumpu pada pakem kelompok ini: Lumen Unreal Engine 5 mendekati iluminasi global. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi (game, CAD, visualisasi) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi pendalaman: aplikasi (game, CAD, visualisasi) diambil kasus yang memuat aplikasi (game, lalu aplikasi (game, CAD, visualisasi) dikerjakan mengikuti pakem RT Cores Turing 2018 mempercepat ray tracing sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi (game dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi (game, CAD, visualisasi) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pendalaman: aplikasi (game, CAD, visualisasi). Ruang subbab sebelumnya ("Pertanyaan terbuka terkait aplikasi (game, CAD, visualisasi)") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam aplikasi (game, CAD, visualisasi)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait aplikasi (game, CAD, visualisasi)" sebagai bekal masuk; tanpa bekal itu, aplikasi (game, CAD, visualisasi) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam aplikasi (game, CAD, visualisasi)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Grafika, Antarmuka, dan Multimedia, subbab ini menempati simpul yang menghubungkan pendalaman: aplikasi (game, CAD, visualisasi) dengan pakem pipeline hibrida meraster visibilitas utama, meray efek pilihan; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada aplikasi (game, CAD, visualisasi), kekeliruan khas pembaca adalah tertukar antara aplikasi (game dan visualisasi), serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>E. Perbandingan dengan pendekatan lain dalam aplikasi (game, CAD, visualisasi)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (game, CAD, visualisasi) secara tepat dalam rangkaian pendalaman: aplikasi (game, CAD, visualisasi). Pada akhir subbab, pembaca sanggup membedakan aplikasi (game dari visualisasi) dan memilih pendekatan yang tepat untuk masing-masing di dalam pendalaman: aplikasi (game, CAD, visualisasi).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam aplikasi (game dalam pendalaman: aplikasi (game, CAD, visualisasi)</li>
    <li>Pokok visualisasi) pada subbab ini</li>
    <li>Kerangka: RT Cores Turing 2018 mempercepat ray tracing; kerangka kerja terkait: rendering tertunda memisahkan geometri dan pencahayaan (G-buffer)</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi (game, CAD, visualisasi) dipahami mengikuti pakem kelompok Grafika Komputer dan Rendering — Phong menaungi per piksel; Gouraud per verteks. Istilah penyusunnya — aplikasi (game; visualisasi) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam pendalaman: aplikasi (game, CAD, visualisasi). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi (game, CAD, visualisasi) bertumpu pada pakem kelompok ini: anggaran 16,7 milidetik per bingkai untuk 60 fps. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi (game, CAD, visualisasi) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi pendalaman: aplikasi (game, CAD, visualisasi) diambil kasus yang memuat aplikasi (game, lalu aplikasi (game, CAD, visualisasi) dikerjakan mengikuti pakem pipeline hibrida meraster visibilitas utama, meray efek pilihan sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi (game dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi (game, CAD, visualisasi) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini pendalaman: aplikasi (game, CAD, visualisasi) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan aplikasi (game, CAD, visualisasi)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan aplikasi (game, CAD, visualisasi)" sebagai bekal masuk; tanpa bekal itu, aplikasi (game, CAD, visualisasi) kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal pendalaman: aplikasi (game, CAD, visualisasi) untuk dipakai pada bab berikutnya, "Besaran dan hubungan kunci pada z-buffer)". Dalam susunan cabang Grafika, Antarmuka, dan Multimedia, subbab ini menempati simpul yang menghubungkan pendalaman: aplikasi (game, CAD, visualisasi) dengan pakem Lumen Unreal Engine 5 mendekati iluminasi global; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 14: Besaran dan hubungan kunci pada z-buffer)</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Grafika 3D: Vertex, Matrix, dan Pipeline" (Bidang Ilmu Komputer, cabang Grafika, Antarmuka, dan Multimedia, kelompok Grafika Komputer dan Rendering). Isi bab bergerak melalui bukti, data, dan contoh pendukung z-buffer); Penerapan z-buffer) pada kasus nyata; Batas keabsahan dan kegagalan model z-buffer); Salah tafsir yang lazim mengenai z-buffer). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan besaran dan hubungan kunci pada z-buffer) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Bukti, data, dan contoh pendukung z-buffer)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan z-buffer) secara tepat dalam rangkaian besaran dan hubungan kunci pada z-buffer). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok z-buffer) tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam besaran dan hubungan kunci pada z-buffer)</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung z-buffer) pada subbab ini</li>
    <li>Kerangka: Lumen Unreal Engine 5 mendekati iluminasi global; dimensi hitung terkait: rendering tertunda memisahkan geometri dan pencahayaan (G-buffer)</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti z-buffer) sebagaimana dirumuskan pakem kelompok Grafika Komputer dan Rendering: rendering tertunda memisahkan geometri dan pencahayaan (G-buffer). Pembaca dikenalkan pada kosakata pokoknya — z-buffer) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di besaran dan hubungan kunci pada z-buffer), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur z-buffer) diringkas oleh pakem kelompok berikut: pipeline hibrida meraster visibilitas utama, meray efek pilihan. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi z-buffer) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus z-buffer) dari awal sampai akhir: rumusan soal, penerapan pakem anggaran 16,7 milidetik per bingkai untuk 60 fps pada z-buffer), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data z-buffer) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang z-buffer) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam besaran dan hubungan kunci pada z-buffer). Ruang subbab berikutnya ("Penerapan z-buffer) pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, z-buffer) meletakkan bekal bagi seluruh rangkaian besaran dan hubungan kunci pada z-buffer). Ke depan, hasilnya diteruskan ke "Penerapan z-buffer) pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Grafika, Antarmuka, dan Multimedia ditopang oleh pakem RT Cores Turing 2018 mempercepat ray tracing; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil z-buffer) sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>B. Penerapan z-buffer) pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan z-buffer) secara tepat dalam rangkaian besaran dan hubungan kunci pada z-buffer). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil z-buffer) dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan z-buffer) pada kasus nyata dalam besaran dan hubungan kunci pada z-buffer)</li>
    <li>Kerangka: Phong menaungi per piksel; Gouraud per verteks; dimensi hitung terkait: Lumen Unreal Engine 5 mendekati iluminasi global</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah z-buffer), dibaca persis dalam pakem kelompok Grafika Komputer dan Rendering: RT Cores Turing 2018 mempercepat ray tracing. Unsur istilah yang menyusunnya (z-buffer)) diurai lebih dulu, sebab kekeliruan pada besaran dan hubungan kunci pada z-buffer) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: Phong menaungi per piksel; Gouraud per verteks. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks z-buffer).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada z-buffer), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang besaran dan hubungan kunci pada z-buffer) yang memuat z-buffer): diketahui dan ditanyakan ditulis lebih dulu, pakem Lumen Unreal Engine 5 mendekati iluminasi global diterapkan pada z-buffer) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada z-buffer) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada z-buffer), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini besaran dan hubungan kunci pada z-buffer) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung z-buffer)") dan subbab berikutnya ("Batas keabsahan dan kegagalan model z-buffer)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung z-buffer)" sebagai bekal masuk; tanpa bekal itu, z-buffer) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model z-buffer)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Grafika, Antarmuka, dan Multimedia, pokok ini bertumpu pada pakem anggaran 16,7 milidetik per bingkai untuk 60 fps dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada z-buffer) ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (Phong menaungi per piksel; Gouraud per verteks); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>C. Batas keabsahan dan kegagalan model z-buffer)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan z-buffer) secara tepat dalam rangkaian besaran dan hubungan kunci pada z-buffer). Pada akhir subbab, pembaca sanggup membedakan z-buffer) dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam besaran dan hubungan kunci pada z-buffer).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam besaran dan hubungan kunci pada z-buffer)</li>
    <li>Pokok kegagalan model z-buffer) pada subbab ini</li>
    <li>Kerangka: Phong menaungi per piksel; Gouraud per verteks; kerangka kerja terkait: rendering tertunda memisahkan geometri dan pencahayaan (G-buffer)</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: z-buffer) dipahami mengikuti pakem kelompok Grafika Komputer dan Rendering — anggaran 16,7 milidetik per bingkai untuk 60 fps. Unsur istilah yang menyusunnya (z-buffer)) diurai lebih dulu, sebab kekeliruan pada besaran dan hubungan kunci pada z-buffer) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada z-buffer) bertumpu pada pakem kelompok ini: Phong menaungi per piksel; Gouraud per verteks. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal z-buffer) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi besaran dan hubungan kunci pada z-buffer) diambil kasus yang memuat z-buffer), lalu z-buffer) dikerjakan mengikuti pakem RT Cores Turing 2018 mempercepat ray tracing sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data z-buffer) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga z-buffer) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam besaran dan hubungan kunci pada z-buffer). Ruang subbab sebelumnya ("Penerapan z-buffer) pada kasus nyata") dan subbab berikutnya ("Salah tafsir yang lazim mengenai z-buffer)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan z-buffer) pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, z-buffer) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai z-buffer)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Grafika, Antarmuka, dan Multimedia, subbab ini menempati simpul yang menghubungkan besaran dan hubungan kunci pada z-buffer) dengan pakem Lumen Unreal Engine 5 mendekati iluminasi global; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>D. Salah tafsir yang lazim mengenai z-buffer)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan z-buffer) secara tepat dalam rangkaian besaran dan hubungan kunci pada z-buffer). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok z-buffer) tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai z-buffer) dalam besaran dan hubungan kunci pada z-buffer)</li>
    <li>Kerangka: RT Cores Turing 2018 mempercepat ray tracing; dimensi hitung terkait: rendering tertunda memisahkan geometri dan pencahayaan (G-buffer)</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah z-buffer), dibaca persis dalam pakem kelompok Grafika Komputer dan Rendering: anggaran 16,7 milidetik per bingkai untuk 60 fps. Pembaca dikenalkan pada kosakata pokoknya — z-buffer) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di besaran dan hubungan kunci pada z-buffer), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: Phong menaungi per piksel; Gouraud per verteks. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks z-buffer).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada z-buffer), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang besaran dan hubungan kunci pada z-buffer) yang memuat z-buffer): diketahui dan ditanyakan ditulis lebih dulu, pakem RT Cores Turing 2018 mempercepat ray tracing diterapkan pada z-buffer) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada z-buffer) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada z-buffer), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam besaran dan hubungan kunci pada z-buffer). Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model z-buffer)") dan subbab berikutnya ("Pertanyaan terbuka terkait z-buffer)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model z-buffer)" sebagai bekal masuk; tanpa bekal itu, z-buffer) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait z-buffer)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Grafika, Antarmuka, dan Multimedia, pokok ini bertumpu pada pakem Lumen Unreal Engine 5 mendekati iluminasi global dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada z-buffer) ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (Phong menaungi per piksel; Gouraud per verteks); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>E. Pertanyaan terbuka terkait z-buffer)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan z-buffer) secara tepat dalam rangkaian besaran dan hubungan kunci pada z-buffer). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok z-buffer) tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait z-buffer) dalam besaran dan hubungan kunci pada z-buffer)</li>
    <li>Kerangka: rendering tertunda memisahkan geometri dan pencahayaan (G-buffer); dimensi hitung terkait: Lumen Unreal Engine 5 mendekati iluminasi global</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: z-buffer) dipahami mengikuti pakem kelompok Grafika Komputer dan Rendering — RT Cores Turing 2018 mempercepat ray tracing. Pembaca dikenalkan pada kosakata pokoknya — z-buffer) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di besaran dan hubungan kunci pada z-buffer), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada z-buffer) bertumpu pada pakem kelompok ini: Phong menaungi per piksel; Gouraud per verteks. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal z-buffer) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi besaran dan hubungan kunci pada z-buffer) diambil kasus yang memuat z-buffer), lalu z-buffer) dikerjakan mengikuti pakem rendering tertunda memisahkan geometri dan pencahayaan (G-buffer) sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data z-buffer) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga z-buffer) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam besaran dan hubungan kunci pada z-buffer). Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai z-buffer)") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam z-buffer)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai z-buffer)" sebagai bekal masuk; tanpa bekal itu, z-buffer) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam z-buffer)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Grafika, Antarmuka, dan Multimedia, subbab ini menempati simpul yang menghubungkan besaran dan hubungan kunci pada z-buffer) dengan pakem Lumen Unreal Engine 5 mendekati iluminasi global; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>F. Perbandingan dengan pendekatan lain dalam z-buffer)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan z-buffer) secara tepat dalam rangkaian besaran dan hubungan kunci pada z-buffer). Pada akhir subbab, pembaca sanggup membedakan z-buffer) dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam besaran dan hubungan kunci pada z-buffer).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam z-buffer) dalam besaran dan hubungan kunci pada z-buffer)</li>
    <li>Kerangka: Phong menaungi per piksel; Gouraud per verteks; dimensi hitung terkait: Lumen Unreal Engine 5 mendekati iluminasi global</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: z-buffer) dipahami mengikuti pakem kelompok Grafika Komputer dan Rendering — anggaran 16,7 milidetik per bingkai untuk 60 fps. Pembaca dikenalkan pada kosakata pokoknya — z-buffer) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di besaran dan hubungan kunci pada z-buffer), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada z-buffer) bertumpu pada pakem kelompok ini: pipeline hibrida meraster visibilitas utama, meray efek pilihan. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal z-buffer) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi besaran dan hubungan kunci pada z-buffer) diambil kasus yang memuat z-buffer), lalu z-buffer) dikerjakan mengikuti pakem Lumen Unreal Engine 5 mendekati iluminasi global sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data z-buffer) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga z-buffer) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini besaran dan hubungan kunci pada z-buffer) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait z-buffer)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait z-buffer)" sebagai bekal masuk; tanpa bekal itu, z-buffer) kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal besaran dan hubungan kunci pada z-buffer) untuk dipakai pada bab berikutnya, "Teknik analisis terkait rasterization pipeline". Dalam susunan cabang Grafika, Antarmuka, dan Multimedia, subbab ini menempati simpul yang menghubungkan besaran dan hubungan kunci pada z-buffer) dengan pakem Phong menaungi per piksel; Gouraud per verteks; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 15: Teknik analisis terkait rasterization pipeline</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Grafika 3D: Vertex, Matrix, dan Pipeline" (Bidang Ilmu Komputer, cabang Grafika, Antarmuka, dan Multimedia, kelompok Grafika Komputer dan Rendering). Isi bab bergerak melalui bukti, data, dan contoh pendukung rasterization pipeline; Penerapan rasterization pipeline pada kasus nyata; Batas keabsahan dan kegagalan model rasterization pipeline; Salah tafsir yang lazim mengenai rasterization pipeline. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan teknik analisis terkait rasterization pipeline sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Bukti, data, dan contoh pendukung rasterization pipeline</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan rasterization pipeline secara tepat dalam rangkaian teknik analisis terkait rasterization pipeline. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil rasterization pipeline dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam teknik analisis terkait rasterization pipeline</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung rasterization pipeline pada subbab ini</li>
    <li>Kerangka: rendering tertunda memisahkan geometri dan pencahayaan (G-buffer); dimensi hitung terkait: pipeline hibrida meraster visibilitas utama, meray efek pilihan</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah rasterization pipeline, dibaca persis dalam pakem kelompok Grafika Komputer dan Rendering: pipeline hibrida meraster visibilitas utama, meray efek pilihan. Pembaca dikenalkan pada kosakata pokoknya — rasterization pipeline — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di teknik analisis terkait rasterization pipeline, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: Phong menaungi per piksel; Gouraud per verteks. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks rasterization pipeline.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada rasterization pipeline, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang teknik analisis terkait rasterization pipeline yang memuat rasterization pipeline: diketahui dan ditanyakan ditulis lebih dulu, pakem Lumen Unreal Engine 5 mendekati iluminasi global diterapkan pada rasterization pipeline baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada rasterization pipeline diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada rasterization pipeline, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam teknik analisis terkait rasterization pipeline. Ruang subbab berikutnya ("Penerapan rasterization pipeline pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, rasterization pipeline meletakkan bekal bagi seluruh rangkaian teknik analisis terkait rasterization pipeline. Ke depan, hasilnya diteruskan ke "Penerapan rasterization pipeline pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Grafika, Antarmuka, dan Multimedia, pokok ini bertumpu pada pakem rendering tertunda memisahkan geometri dan pencahayaan (G-buffer) dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>B. Penerapan rasterization pipeline pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan rasterization pipeline secara tepat dalam rangkaian teknik analisis terkait rasterization pipeline. Pada akhir subbab, pembaca sanggup membedakan rasterization pipeline dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam teknik analisis terkait rasterization pipeline.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan rasterization pipeline pada kasus nyata dalam teknik analisis terkait rasterization pipeline</li>
    <li>Kerangka: pipeline hibrida meraster visibilitas utama, meray efek pilihan; dimensi hitung terkait: Lumen Unreal Engine 5 mendekati iluminasi global</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: rasterization pipeline dipahami mengikuti pakem kelompok Grafika Komputer dan Rendering — pipeline hibrida meraster visibilitas utama, meray efek pilihan. Pembaca dikenalkan pada kosakata pokoknya — rasterization pipeline — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di teknik analisis terkait rasterization pipeline, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada rasterization pipeline bertumpu pada pakem kelompok ini: RT Cores Turing 2018 mempercepat ray tracing. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal rasterization pipeline dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi teknik analisis terkait rasterization pipeline diambil kasus yang memuat rasterization pipeline, lalu rasterization pipeline dikerjakan mengikuti pakem Lumen Unreal Engine 5 mendekati iluminasi global sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data rasterization pipeline dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga rasterization pipeline harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini teknik analisis terkait rasterization pipeline dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung rasterization pipeline") dan subbab berikutnya ("Batas keabsahan dan kegagalan model rasterization pipeline") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung rasterization pipeline" sebagai bekal masuk; tanpa bekal itu, rasterization pipeline kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model rasterization pipeline", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Grafika, Antarmuka, dan Multimedia, subbab ini menempati simpul yang menghubungkan teknik analisis terkait rasterization pipeline dengan pakem Phong menaungi per piksel; Gouraud per verteks; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada rasterization pipeline, kekeliruan khas pembaca adalah tertukar antara rasterization pipeline dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>C. Batas keabsahan dan kegagalan model rasterization pipeline</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan rasterization pipeline secara tepat dalam rangkaian teknik analisis terkait rasterization pipeline. Pada akhir subbab, pembaca sanggup membedakan rasterization pipeline dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam teknik analisis terkait rasterization pipeline.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam teknik analisis terkait rasterization pipeline</li>
    <li>Pokok kegagalan model rasterization pipeline pada subbab ini</li>
    <li>Kerangka: pipeline hibrida meraster visibilitas utama, meray efek pilihan; kerangka kerja terkait: Lumen Unreal Engine 5 mendekati iluminasi global</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah rasterization pipeline, dibaca persis dalam pakem kelompok Grafika Komputer dan Rendering: pipeline hibrida meraster visibilitas utama, meray efek pilihan. Istilah penyusunnya — rasterization pipeline — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam teknik analisis terkait rasterization pipeline. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: Phong menaungi per piksel; Gouraud per verteks. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks rasterization pipeline.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada rasterization pipeline, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang teknik analisis terkait rasterization pipeline yang memuat rasterization pipeline: diketahui dan ditanyakan ditulis lebih dulu, pakem Lumen Unreal Engine 5 mendekati iluminasi global diterapkan pada rasterization pipeline baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada rasterization pipeline diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada rasterization pipeline, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini teknik analisis terkait rasterization pipeline dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Penerapan rasterization pipeline pada kasus nyata") dan subbab berikutnya ("Salah tafsir yang lazim mengenai rasterization pipeline") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan rasterization pipeline pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, rasterization pipeline kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai rasterization pipeline", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Grafika, Antarmuka, dan Multimedia, pokok ini bertumpu pada pakem rendering tertunda memisahkan geometri dan pencahayaan (G-buffer) dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>D. Salah tafsir yang lazim mengenai rasterization pipeline</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan rasterization pipeline secara tepat dalam rangkaian teknik analisis terkait rasterization pipeline. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok rasterization pipeline tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai rasterization pipeline dalam teknik analisis terkait rasterization pipeline</li>
    <li>Kerangka: Phong menaungi per piksel; Gouraud per verteks; dimensi hitung terkait: RT Cores Turing 2018 mempercepat ray tracing</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti rasterization pipeline sebagaimana dirumuskan pakem kelompok Grafika Komputer dan Rendering: pipeline hibrida meraster visibilitas utama, meray efek pilihan. Pembaca dikenalkan pada kosakata pokoknya — rasterization pipeline — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di teknik analisis terkait rasterization pipeline, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur rasterization pipeline diringkas oleh pakem kelompok berikut: Lumen Unreal Engine 5 mendekati iluminasi global. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi rasterization pipeline pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus rasterization pipeline dari awal sampai akhir: rumusan soal, penerapan pakem RT Cores Turing 2018 mempercepat ray tracing pada rasterization pipeline, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data rasterization pipeline yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang rasterization pipeline dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam teknik analisis terkait rasterization pipeline. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model rasterization pipeline") dan subbab berikutnya ("Pertanyaan terbuka terkait rasterization pipeline") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model rasterization pipeline" sebagai bekal masuk; tanpa bekal itu, rasterization pipeline kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait rasterization pipeline", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Grafika, Antarmuka, dan Multimedia ditopang oleh pakem rendering tertunda memisahkan geometri dan pencahayaan (G-buffer); dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil rasterization pipeline sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada rasterization pipeline rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam teknik analisis terkait rasterization pipeline. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem Lumen Unreal Engine 5 mendekati iluminasi global, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>E. Pertanyaan terbuka terkait rasterization pipeline</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan rasterization pipeline secara tepat dalam rangkaian teknik analisis terkait rasterization pipeline. Pada akhir subbab, pembaca sanggup membedakan rasterization pipeline dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam teknik analisis terkait rasterization pipeline.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait rasterization pipeline dalam teknik analisis terkait rasterization pipeline</li>
    <li>Kerangka: Phong menaungi per piksel; Gouraud per verteks; kerangka kerja terkait: RT Cores Turing 2018 mempercepat ray tracing</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah rasterization pipeline, dibaca persis dalam pakem kelompok Grafika Komputer dan Rendering: pipeline hibrida meraster visibilitas utama, meray efek pilihan. Istilah penyusunnya — rasterization pipeline — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam teknik analisis terkait rasterization pipeline. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: rendering tertunda memisahkan geometri dan pencahayaan (G-buffer). Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks rasterization pipeline.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada rasterization pipeline, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang teknik analisis terkait rasterization pipeline yang memuat rasterization pipeline: diketahui dan ditanyakan ditulis lebih dulu, pakem Phong menaungi per piksel; Gouraud per verteks diterapkan pada rasterization pipeline baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada rasterization pipeline diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada rasterization pipeline, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam teknik analisis terkait rasterization pipeline. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai rasterization pipeline") dan subbab berikutnya ("Sejarah singkat pemahaman tentang rasterization pipeline") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai rasterization pipeline" sebagai bekal masuk; tanpa bekal itu, rasterization pipeline kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang rasterization pipeline", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Grafika, Antarmuka, dan Multimedia, pokok ini bertumpu pada pakem RT Cores Turing 2018 mempercepat ray tracing dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>F. Sejarah singkat pemahaman tentang rasterization pipeline</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan rasterization pipeline secara tepat dalam rangkaian teknik analisis terkait rasterization pipeline. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai rasterization pipeline — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang rasterization pipeline dalam teknik analisis terkait rasterization pipeline</li>
    <li>Kerangka: RT Cores Turing 2018 mempercepat ray tracing; dimensi hitung terkait: anggaran 16,7 milidetik per bingkai untuk 60 fps</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah rasterization pipeline, dibaca persis dalam pakem kelompok Grafika Komputer dan Rendering: pipeline hibrida meraster visibilitas utama, meray efek pilihan. Pembaca dikenalkan pada kosakata pokoknya — rasterization pipeline — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di teknik analisis terkait rasterization pipeline, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: Phong menaungi per piksel; Gouraud per verteks. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks rasterization pipeline.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada rasterization pipeline, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang teknik analisis terkait rasterization pipeline yang memuat rasterization pipeline: diketahui dan ditanyakan ditulis lebih dulu, pakem anggaran 16,7 milidetik per bingkai untuk 60 fps diterapkan pada rasterization pipeline baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada rasterization pipeline diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada rasterization pipeline, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini teknik analisis terkait rasterization pipeline dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait rasterization pipeline") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait rasterization pipeline" sebagai bekal masuk; tanpa bekal itu, rasterization pipeline kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal teknik analisis terkait rasterization pipeline untuk dipakai pada bab berikutnya, "Pertanyaan terbuka seputar aplikasi (game, CAD, visualisasi)". Pada peta cabang Grafika, Antarmuka, dan Multimedia, pokok ini bertumpu pada pakem RT Cores Turing 2018 mempercepat ray tracing dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 16: Pertanyaan terbuka seputar aplikasi (game, CAD, visualisasi)</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Grafika 3D: Vertex, Matrix, dan Pipeline" (Bidang Ilmu Komputer, cabang Grafika, Antarmuka, dan Multimedia, kelompok Grafika Komputer dan Rendering). Isi bab bergerak melalui besaran penentu dan hubungan dasar aplikasi (game, CAD, visualisasi); Penerapan aplikasi (game, CAD, visualisasi) pada kasus nyata; Batas keabsahan dan kegagalan model aplikasi (game, CAD, visualisasi); Pertanyaan terbuka terkait aplikasi (game, CAD, visualisasi). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan pertanyaan terbuka seputar aplikasi (game, CAD, visualisasi) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar aplikasi (game, CAD, visualisasi)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (game, CAD, visualisasi) secara tepat dalam rangkaian pertanyaan terbuka seputar aplikasi (game, CAD, visualisasi). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok aplikasi (game tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam pertanyaan terbuka seputar aplikasi (game, CAD, visualisasi)</li>
    <li>Pokok hubungan dasar aplikasi (game pada subbab ini</li>
    <li>Pokok visualisasi) pada subbab ini</li>
    <li>Kerangka: Lumen Unreal Engine 5 mendekati iluminasi global; dimensi hitung terkait: RT Cores Turing 2018 mempercepat ray tracing</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aplikasi (game, CAD, visualisasi) sebagaimana dirumuskan pakem kelompok Grafika Komputer dan Rendering: Lumen Unreal Engine 5 mendekati iluminasi global. Istilah penyusunnya — aplikasi (game; visualisasi) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam pertanyaan terbuka seputar aplikasi (game, CAD, visualisasi). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aplikasi (game, CAD, visualisasi) diringkas oleh pakem kelompok berikut: rendering tertunda memisahkan geometri dan pencahayaan (G-buffer). Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aplikasi (game, CAD, visualisasi) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aplikasi (game dari awal sampai akhir: rumusan soal, penerapan pakem anggaran 16,7 milidetik per bingkai untuk 60 fps pada aplikasi (game, CAD, visualisasi), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aplikasi (game yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aplikasi (game, CAD, visualisasi) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini pertanyaan terbuka seputar aplikasi (game, CAD, visualisasi) dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Penerapan aplikasi (game, CAD, visualisasi) pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, aplikasi (game, CAD, visualisasi) meletakkan bekal bagi seluruh rangkaian pertanyaan terbuka seputar aplikasi (game, CAD, visualisasi). Ke depan, hasilnya diteruskan ke "Penerapan aplikasi (game, CAD, visualisasi) pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Grafika, Antarmuka, dan Multimedia ditopang oleh pakem pipeline hibrida meraster visibilitas utama, meray efek pilihan; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aplikasi (game, CAD, visualisasi) sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada aplikasi (game, CAD, visualisasi) rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam pertanyaan terbuka seputar aplikasi (game, CAD, visualisasi). Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem rendering tertunda memisahkan geometri dan pencahayaan (G-buffer), dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>B. Penerapan aplikasi (game, CAD, visualisasi) pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (game, CAD, visualisasi) secara tepat dalam rangkaian pertanyaan terbuka seputar aplikasi (game, CAD, visualisasi). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok aplikasi (game tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan aplikasi (game dalam pertanyaan terbuka seputar aplikasi (game, CAD, visualisasi)</li>
    <li>Pokok visualisasi) pada kasus nyata pada subbab ini</li>
    <li>Kerangka: RT Cores Turing 2018 mempercepat ray tracing; dimensi hitung terkait: anggaran 16,7 milidetik per bingkai untuk 60 fps</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aplikasi (game, CAD, visualisasi) sebagaimana dirumuskan pakem kelompok Grafika Komputer dan Rendering: Lumen Unreal Engine 5 mendekati iluminasi global. Istilah penyusunnya — aplikasi (game; visualisasi) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam pertanyaan terbuka seputar aplikasi (game, CAD, visualisasi). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aplikasi (game, CAD, visualisasi) diringkas oleh pakem kelompok berikut: rendering tertunda memisahkan geometri dan pencahayaan (G-buffer). Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aplikasi (game, CAD, visualisasi) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aplikasi (game dari awal sampai akhir: rumusan soal, penerapan pakem RT Cores Turing 2018 mempercepat ray tracing pada aplikasi (game, CAD, visualisasi), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aplikasi (game yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aplikasi (game, CAD, visualisasi) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pertanyaan terbuka seputar aplikasi (game, CAD, visualisasi). Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar aplikasi (game, CAD, visualisasi)") dan subbab berikutnya ("Batas keabsahan dan kegagalan model aplikasi (game, CAD, visualisasi)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar aplikasi (game, CAD, visualisasi)" sebagai bekal masuk; tanpa bekal itu, aplikasi (game, CAD, visualisasi) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model aplikasi (game, CAD, visualisasi)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Grafika, Antarmuka, dan Multimedia ditopang oleh pakem Phong menaungi per piksel; Gouraud per verteks; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aplikasi (game, CAD, visualisasi) sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada aplikasi (game, CAD, visualisasi) rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam pertanyaan terbuka seputar aplikasi (game, CAD, visualisasi). Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem rendering tertunda memisahkan geometri dan pencahayaan (G-buffer), dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>C. Batas keabsahan dan kegagalan model aplikasi (game, CAD, visualisasi)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (game, CAD, visualisasi) secara tepat dalam rangkaian pertanyaan terbuka seputar aplikasi (game, CAD, visualisasi). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai aplikasi (game — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam pertanyaan terbuka seputar aplikasi (game, CAD, visualisasi)</li>
    <li>Pokok kegagalan model aplikasi (game pada subbab ini</li>
    <li>Pokok visualisasi) pada subbab ini</li>
    <li>Kerangka: rendering tertunda memisahkan geometri dan pencahayaan (G-buffer); dimensi hitung terkait: anggaran 16,7 milidetik per bingkai untuk 60 fps</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aplikasi (game, CAD, visualisasi) sebagaimana dirumuskan pakem kelompok Grafika Komputer dan Rendering: Phong menaungi per piksel; Gouraud per verteks. Istilah penyusunnya — aplikasi (game; visualisasi) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam pertanyaan terbuka seputar aplikasi (game, CAD, visualisasi). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aplikasi (game, CAD, visualisasi) diringkas oleh pakem kelompok berikut: anggaran 16,7 milidetik per bingkai untuk 60 fps. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aplikasi (game, CAD, visualisasi) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aplikasi (game dari awal sampai akhir: rumusan soal, penerapan pakem rendering tertunda memisahkan geometri dan pencahayaan (G-buffer) pada aplikasi (game, CAD, visualisasi), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aplikasi (game yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aplikasi (game, CAD, visualisasi) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pertanyaan terbuka seputar aplikasi (game, CAD, visualisasi). Ruang subbab sebelumnya ("Penerapan aplikasi (game, CAD, visualisasi) pada kasus nyata") dan subbab berikutnya ("Pertanyaan terbuka terkait aplikasi (game, CAD, visualisasi)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan aplikasi (game, CAD, visualisasi) pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, aplikasi (game, CAD, visualisasi) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait aplikasi (game, CAD, visualisasi)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Grafika, Antarmuka, dan Multimedia ditopang oleh pakem RT Cores Turing 2018 mempercepat ray tracing; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aplikasi (game, CAD, visualisasi) sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>D. Pertanyaan terbuka terkait aplikasi (game, CAD, visualisasi)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (game, CAD, visualisasi) secara tepat dalam rangkaian pertanyaan terbuka seputar aplikasi (game, CAD, visualisasi). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai aplikasi (game — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait aplikasi (game dalam pertanyaan terbuka seputar aplikasi (game, CAD, visualisasi)</li>
    <li>Pokok visualisasi) pada subbab ini</li>
    <li>Kerangka: pipeline hibrida meraster visibilitas utama, meray efek pilihan; dimensi hitung terkait: Phong menaungi per piksel; Gouraud per verteks</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi (game, CAD, visualisasi), dibaca persis dalam pakem kelompok Grafika Komputer dan Rendering: Phong menaungi per piksel; Gouraud per verteks. Pembaca dikenalkan pada kosakata pokoknya — aplikasi (game; visualisasi) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di pertanyaan terbuka seputar aplikasi (game, CAD, visualisasi), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: anggaran 16,7 milidetik per bingkai untuk 60 fps. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi (game, CAD, visualisasi).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi (game, CAD, visualisasi), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang pertanyaan terbuka seputar aplikasi (game, CAD, visualisasi) yang memuat aplikasi (game: diketahui dan ditanyakan ditulis lebih dulu, pakem rendering tertunda memisahkan geometri dan pencahayaan (G-buffer) diterapkan pada aplikasi (game, CAD, visualisasi) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi (game diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi (game, CAD, visualisasi), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pertanyaan terbuka seputar aplikasi (game, CAD, visualisasi). Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model aplikasi (game, CAD, visualisasi)") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan aplikasi (game, CAD, visualisasi)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model aplikasi (game, CAD, visualisasi)" sebagai bekal masuk; tanpa bekal itu, aplikasi (game, CAD, visualisasi) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan aplikasi (game, CAD, visualisasi)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Grafika, Antarmuka, dan Multimedia, pokok ini bertumpu pada pakem Lumen Unreal Engine 5 mendekati iluminasi global dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>E. Teknik pengukuran yang terkait dengan aplikasi (game, CAD, visualisasi)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (game, CAD, visualisasi) secara tepat dalam rangkaian pertanyaan terbuka seputar aplikasi (game, CAD, visualisasi). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil aplikasi (game dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan aplikasi (game dalam pertanyaan terbuka seputar aplikasi (game, CAD, visualisasi)</li>
    <li>Pokok visualisasi) pada subbab ini</li>
    <li>Kerangka: Lumen Unreal Engine 5 mendekati iluminasi global; dimensi hitung terkait: Phong menaungi per piksel; Gouraud per verteks</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi (game, CAD, visualisasi), dibaca persis dalam pakem kelompok Grafika Komputer dan Rendering: Phong menaungi per piksel; Gouraud per verteks. Istilah penyusunnya — aplikasi (game; visualisasi) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam pertanyaan terbuka seputar aplikasi (game, CAD, visualisasi). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: rendering tertunda memisahkan geometri dan pencahayaan (G-buffer). Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi (game, CAD, visualisasi).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi (game, CAD, visualisasi), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang pertanyaan terbuka seputar aplikasi (game, CAD, visualisasi) yang memuat aplikasi (game: diketahui dan ditanyakan ditulis lebih dulu, pakem anggaran 16,7 milidetik per bingkai untuk 60 fps diterapkan pada aplikasi (game, CAD, visualisasi) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi (game diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi (game, CAD, visualisasi), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini pertanyaan terbuka seputar aplikasi (game, CAD, visualisasi) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait aplikasi (game, CAD, visualisasi)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait aplikasi (game, CAD, visualisasi)" sebagai bekal masuk; tanpa bekal itu, aplikasi (game, CAD, visualisasi) kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal pertanyaan terbuka seputar aplikasi (game, CAD, visualisasi) untuk dipakai pada bab berikutnya, "Model teoretis untuk depth buffer". Pada peta cabang Grafika, Antarmuka, dan Multimedia, pokok ini bertumpu pada pakem RT Cores Turing 2018 mempercepat ray tracing dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada aplikasi (game, CAD, visualisasi) ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (rendering tertunda memisahkan geometri dan pencahayaan (G-buffer)); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

</details>

<details>
<summary><h2>Bab 17: Model teoretis untuk depth buffer</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Grafika 3D: Vertex, Matrix, dan Pipeline" (Bidang Ilmu Komputer, cabang Grafika, Antarmuka, dan Multimedia, kelompok Grafika Komputer dan Rendering). Isi bab bergerak melalui besaran penentu dan hubungan dasar depth buffer; Mekanisme depth buffer langkah demi langkah; Batas keabsahan dan kegagalan model depth buffer; Pertanyaan terbuka terkait depth buffer. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan model teoretis untuk depth buffer sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar depth buffer</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan depth buffer secara tepat dalam rangkaian model teoretis untuk depth buffer. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok depth buffer tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam model teoretis untuk depth buffer</li>
    <li>Pokok hubungan dasar depth buffer pada subbab ini</li>
    <li>Kerangka: Phong menaungi per piksel; Gouraud per verteks; kerangka kerja terkait: RT Cores Turing 2018 mempercepat ray tracing</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: depth buffer dipahami mengikuti pakem kelompok Grafika Komputer dan Rendering — pipeline hibrida meraster visibilitas utama, meray efek pilihan. Istilah penyusunnya — depth buffer — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam model teoretis untuk depth buffer. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada depth buffer bertumpu pada pakem kelompok ini: anggaran 16,7 milidetik per bingkai untuk 60 fps. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal depth buffer dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi model teoretis untuk depth buffer diambil kasus yang memuat depth buffer, lalu depth buffer dikerjakan mengikuti pakem RT Cores Turing 2018 mempercepat ray tracing sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data depth buffer dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga depth buffer harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini model teoretis untuk depth buffer dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Mekanisme depth buffer langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, depth buffer meletakkan bekal bagi seluruh rangkaian model teoretis untuk depth buffer. Ke depan, hasilnya diteruskan ke "Mekanisme depth buffer langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Grafika, Antarmuka, dan Multimedia, subbab ini menempati simpul yang menghubungkan model teoretis untuk depth buffer dengan pakem Phong menaungi per piksel; Gouraud per verteks; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada depth buffer, kekeliruan khas pembaca adalah tertukar antara depth buffer dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>B. Mekanisme depth buffer langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan depth buffer secara tepat dalam rangkaian model teoretis untuk depth buffer. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok depth buffer tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme depth buffer langkah demi langkah dalam model teoretis untuk depth buffer</li>
    <li>Kerangka: Phong menaungi per piksel; Gouraud per verteks; dimensi hitung terkait: RT Cores Turing 2018 mempercepat ray tracing</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah depth buffer, dibaca persis dalam pakem kelompok Grafika Komputer dan Rendering: rendering tertunda memisahkan geometri dan pencahayaan (G-buffer). Istilah penyusunnya — depth buffer — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam model teoretis untuk depth buffer. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: anggaran 16,7 milidetik per bingkai untuk 60 fps. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks depth buffer.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada depth buffer, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang model teoretis untuk depth buffer yang memuat depth buffer: diketahui dan ditanyakan ditulis lebih dulu, pakem pipeline hibrida meraster visibilitas utama, meray efek pilihan diterapkan pada depth buffer baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada depth buffer diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada depth buffer, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam model teoretis untuk depth buffer. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar depth buffer") dan subbab berikutnya ("Batas keabsahan dan kegagalan model depth buffer") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar depth buffer" sebagai bekal masuk; tanpa bekal itu, depth buffer kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model depth buffer", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Grafika, Antarmuka, dan Multimedia, pokok ini bertumpu pada pakem Lumen Unreal Engine 5 mendekati iluminasi global dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada depth buffer ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (anggaran 16,7 milidetik per bingkai untuk 60 fps); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>C. Batas keabsahan dan kegagalan model depth buffer</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan depth buffer secara tepat dalam rangkaian model teoretis untuk depth buffer. Pada akhir subbab, pembaca sanggup membedakan depth buffer dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam model teoretis untuk depth buffer.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam model teoretis untuk depth buffer</li>
    <li>Pokok kegagalan model depth buffer pada subbab ini</li>
    <li>Kerangka: rendering tertunda memisahkan geometri dan pencahayaan (G-buffer); dimensi hitung terkait: anggaran 16,7 milidetik per bingkai untuk 60 fps</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: depth buffer dipahami mengikuti pakem kelompok Grafika Komputer dan Rendering — anggaran 16,7 milidetik per bingkai untuk 60 fps. Pembaca dikenalkan pada kosakata pokoknya — depth buffer — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di model teoretis untuk depth buffer, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada depth buffer bertumpu pada pakem kelompok ini: rendering tertunda memisahkan geometri dan pencahayaan (G-buffer). Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal depth buffer dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi model teoretis untuk depth buffer diambil kasus yang memuat depth buffer, lalu depth buffer dikerjakan mengikuti pakem RT Cores Turing 2018 mempercepat ray tracing sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data depth buffer dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga depth buffer harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam model teoretis untuk depth buffer. Ruang subbab sebelumnya ("Mekanisme depth buffer langkah demi langkah") dan subbab berikutnya ("Pertanyaan terbuka terkait depth buffer") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme depth buffer langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, depth buffer kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait depth buffer", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Grafika, Antarmuka, dan Multimedia, subbab ini menempati simpul yang menghubungkan model teoretis untuk depth buffer dengan pakem Lumen Unreal Engine 5 mendekati iluminasi global; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>D. Pertanyaan terbuka terkait depth buffer</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan depth buffer secara tepat dalam rangkaian model teoretis untuk depth buffer. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok depth buffer tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait depth buffer dalam model teoretis untuk depth buffer</li>
    <li>Kerangka: rendering tertunda memisahkan geometri dan pencahayaan (G-buffer); kerangka kerja terkait: Phong menaungi per piksel; Gouraud per verteks</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: depth buffer dipahami mengikuti pakem kelompok Grafika Komputer dan Rendering — RT Cores Turing 2018 mempercepat ray tracing. Istilah penyusunnya — depth buffer — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam model teoretis untuk depth buffer. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada depth buffer bertumpu pada pakem kelompok ini: Lumen Unreal Engine 5 mendekati iluminasi global. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal depth buffer dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi model teoretis untuk depth buffer diambil kasus yang memuat depth buffer, lalu depth buffer dikerjakan mengikuti pakem anggaran 16,7 milidetik per bingkai untuk 60 fps sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data depth buffer dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga depth buffer harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam model teoretis untuk depth buffer. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model depth buffer") dan subbab berikutnya ("Sejarah singkat pemahaman tentang depth buffer") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model depth buffer" sebagai bekal masuk; tanpa bekal itu, depth buffer kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang depth buffer", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Grafika, Antarmuka, dan Multimedia, subbab ini menempati simpul yang menghubungkan model teoretis untuk depth buffer dengan pakem rendering tertunda memisahkan geometri dan pencahayaan (G-buffer); menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>E. Sejarah singkat pemahaman tentang depth buffer</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan depth buffer secara tepat dalam rangkaian model teoretis untuk depth buffer. Pada akhir subbab, pembaca sanggup membedakan depth buffer dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam model teoretis untuk depth buffer.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang depth buffer dalam model teoretis untuk depth buffer</li>
    <li>Kerangka: rendering tertunda memisahkan geometri dan pencahayaan (G-buffer); dimensi hitung terkait: Phong menaungi per piksel; Gouraud per verteks</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: depth buffer dipahami mengikuti pakem kelompok Grafika Komputer dan Rendering — RT Cores Turing 2018 mempercepat ray tracing. Pembaca dikenalkan pada kosakata pokoknya — depth buffer — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di model teoretis untuk depth buffer, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada depth buffer bertumpu pada pakem kelompok ini: pipeline hibrida meraster visibilitas utama, meray efek pilihan. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal depth buffer dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi model teoretis untuk depth buffer diambil kasus yang memuat depth buffer, lalu depth buffer dikerjakan mengikuti pakem rendering tertunda memisahkan geometri dan pencahayaan (G-buffer) sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data depth buffer dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga depth buffer harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam model teoretis untuk depth buffer. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait depth buffer") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam depth buffer") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait depth buffer" sebagai bekal masuk; tanpa bekal itu, depth buffer kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam depth buffer", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Grafika, Antarmuka, dan Multimedia, subbab ini menempati simpul yang menghubungkan model teoretis untuk depth buffer dengan pakem Lumen Unreal Engine 5 mendekati iluminasi global; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>F. Perbandingan dengan pendekatan lain dalam depth buffer</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan depth buffer secara tepat dalam rangkaian model teoretis untuk depth buffer. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok depth buffer tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam depth buffer dalam model teoretis untuk depth buffer</li>
    <li>Kerangka: RT Cores Turing 2018 mempercepat ray tracing; dimensi hitung terkait: anggaran 16,7 milidetik per bingkai untuk 60 fps</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti depth buffer sebagaimana dirumuskan pakem kelompok Grafika Komputer dan Rendering: anggaran 16,7 milidetik per bingkai untuk 60 fps. Istilah penyusunnya — depth buffer — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam model teoretis untuk depth buffer. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur depth buffer diringkas oleh pakem kelompok berikut: pipeline hibrida meraster visibilitas utama, meray efek pilihan. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi depth buffer pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus depth buffer dari awal sampai akhir: rumusan soal, penerapan pakem Phong menaungi per piksel; Gouraud per verteks pada depth buffer, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data depth buffer yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang depth buffer dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam model teoretis untuk depth buffer. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang depth buffer") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang depth buffer" sebagai bekal masuk; tanpa bekal itu, depth buffer kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal model teoretis untuk depth buffer untuk dipakai pada bab berikutnya, "Teknik analisis terkait grafika 3D (vertex, matrix 4x4: model, view, projection". Kedudukan subbab ini pada cabang Grafika, Antarmuka, dan Multimedia ditopang oleh pakem Lumen Unreal Engine 5 mendekati iluminasi global; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil depth buffer sebagai bahan mentahnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 18: Teknik analisis terkait grafika 3D (vertex, matrix 4x4: model, view, projection</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Grafika 3D: Vertex, Matrix, dan Pipeline" (Bidang Ilmu Komputer, cabang Grafika, Antarmuka, dan Multimedia, kelompok Grafika Komputer dan Rendering). Isi bab bergerak melalui pengertian grafika 3D (vertex, matrix 4x4: model, view, projection dan kedudukannya dalam bab ini; Bukti, data, dan contoh pendukung grafika 3D (vertex, matrix 4x4: model, view, projection; Batas keabsahan dan kegagalan model grafika 3D (vertex, matrix 4x4: model, view, projection; Salah tafsir yang lazim mengenai grafika 3D (vertex, matrix 4x4: model, view, projection. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan teknik analisis terkait grafika 3D (vertex, matrix 4x4: model, view, projection sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian grafika 3D (vertex, matrix 4x4: model, view, projection dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan grafika 3D (vertex, matrix 4x4: model, view, projection secara tepat dalam rangkaian teknik analisis terkait grafika 3D (vertex, matrix 4x4: model, view, projection. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil grafika 3D (vertex dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian grafika 3D (vertex dalam teknik analisis terkait grafika 3D (vertex, matrix 4x4: model, view, projection</li>
    <li>Pokok matrix 4x4: model pada subbab ini</li>
    <li>Pokok view pada subbab ini</li>
    <li>Kerangka: anggaran 16,7 milidetik per bingkai untuk 60 fps; dimensi hitung terkait: RT Cores Turing 2018 mempercepat ray tracing</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: grafika 3D (vertex, matrix 4x4: model, view, projection dipahami mengikuti pakem kelompok Grafika Komputer dan Rendering — Phong menaungi per piksel; Gouraud per verteks. Pembaca dikenalkan pada kosakata pokoknya — grafika 3D (vertex; matrix 4x4: model; view — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di teknik analisis terkait grafika 3D (vertex, matrix 4x4: model, view, projection, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada grafika 3D (vertex, matrix 4x4: model, view, projection bertumpu pada pakem kelompok ini: Lumen Unreal Engine 5 mendekati iluminasi global. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal grafika 3D (vertex, matrix 4x4: model, view, projection dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi teknik analisis terkait grafika 3D (vertex, matrix 4x4: model, view, projection diambil kasus yang memuat grafika 3D (vertex, lalu grafika 3D (vertex, matrix 4x4: model, view, projection dikerjakan mengikuti pakem anggaran 16,7 milidetik per bingkai untuk 60 fps sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data grafika 3D (vertex dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga grafika 3D (vertex, matrix 4x4: model, view, projection harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini teknik analisis terkait grafika 3D (vertex, matrix 4x4: model, view, projection dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung grafika 3D (vertex, matrix 4x4: model, view, projection") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, grafika 3D (vertex, matrix 4x4: model, view, projection meletakkan bekal bagi seluruh rangkaian teknik analisis terkait grafika 3D (vertex, matrix 4x4: model, view, projection. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung grafika 3D (vertex, matrix 4x4: model, view, projection", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Grafika, Antarmuka, dan Multimedia, subbab ini menempati simpul yang menghubungkan teknik analisis terkait grafika 3D (vertex, matrix 4x4: model, view, projection dengan pakem pipeline hibrida meraster visibilitas utama, meray efek pilihan; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung grafika 3D (vertex, matrix 4x4: model, view, projection</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan grafika 3D (vertex, matrix 4x4: model, view, projection secara tepat dalam rangkaian teknik analisis terkait grafika 3D (vertex, matrix 4x4: model, view, projection. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil grafika 3D (vertex dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam teknik analisis terkait grafika 3D (vertex, matrix 4x4: model, view, projection</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung grafika 3D (vertex pada subbab ini</li>
    <li>Kerangka: pipeline hibrida meraster visibilitas utama, meray efek pilihan; dimensi hitung terkait: Phong menaungi per piksel; Gouraud per verteks</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: grafika 3D (vertex, matrix 4x4: model, view, projection dipahami mengikuti pakem kelompok Grafika Komputer dan Rendering — anggaran 16,7 milidetik per bingkai untuk 60 fps. Unsur istilah yang menyusunnya (grafika 3D (vertex; matrix 4x4: model; view) diurai lebih dulu, sebab kekeliruan pada teknik analisis terkait grafika 3D (vertex, matrix 4x4: model, view, projection umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada grafika 3D (vertex, matrix 4x4: model, view, projection bertumpu pada pakem kelompok ini: RT Cores Turing 2018 mempercepat ray tracing. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal grafika 3D (vertex, matrix 4x4: model, view, projection dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi teknik analisis terkait grafika 3D (vertex, matrix 4x4: model, view, projection diambil kasus yang memuat grafika 3D (vertex, lalu grafika 3D (vertex, matrix 4x4: model, view, projection dikerjakan mengikuti pakem rendering tertunda memisahkan geometri dan pencahayaan (G-buffer) sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data grafika 3D (vertex dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga grafika 3D (vertex, matrix 4x4: model, view, projection harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam teknik analisis terkait grafika 3D (vertex, matrix 4x4: model, view, projection. Ruang subbab sebelumnya ("Pengertian grafika 3D (vertex, matrix 4x4: model, view, projection dan kedudukannya dalam bab ini") dan subbab berikutnya ("Batas keabsahan dan kegagalan model grafika 3D (vertex, matrix 4x4: model, view, projection") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian grafika 3D (vertex, matrix 4x4: model, view, projection dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, grafika 3D (vertex, matrix 4x4: model, view, projection kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model grafika 3D (vertex, matrix 4x4: model, view, projection", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Grafika, Antarmuka, dan Multimedia, subbab ini menempati simpul yang menghubungkan teknik analisis terkait grafika 3D (vertex, matrix 4x4: model, view, projection dengan pakem pipeline hibrida meraster visibilitas utama, meray efek pilihan; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>C. Batas keabsahan dan kegagalan model grafika 3D (vertex, matrix 4x4: model, view, projection</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan grafika 3D (vertex, matrix 4x4: model, view, projection secara tepat dalam rangkaian teknik analisis terkait grafika 3D (vertex, matrix 4x4: model, view, projection. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil grafika 3D (vertex dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam teknik analisis terkait grafika 3D (vertex, matrix 4x4: model, view, projection</li>
    <li>Pokok kegagalan model grafika 3D (vertex pada subbab ini</li>
    <li>Pokok matrix 4x4: model pada subbab ini</li>
    <li>Kerangka: RT Cores Turing 2018 mempercepat ray tracing; kerangka kerja terkait: rendering tertunda memisahkan geometri dan pencahayaan (G-buffer)</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti grafika 3D (vertex, matrix 4x4: model, view, projection sebagaimana dirumuskan pakem kelompok Grafika Komputer dan Rendering: anggaran 16,7 milidetik per bingkai untuk 60 fps. Pembaca dikenalkan pada kosakata pokoknya — grafika 3D (vertex; matrix 4x4: model; view — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di teknik analisis terkait grafika 3D (vertex, matrix 4x4: model, view, projection, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur grafika 3D (vertex, matrix 4x4: model, view, projection diringkas oleh pakem kelompok berikut: Phong menaungi per piksel; Gouraud per verteks. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi grafika 3D (vertex, matrix 4x4: model, view, projection pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus grafika 3D (vertex dari awal sampai akhir: rumusan soal, penerapan pakem Lumen Unreal Engine 5 mendekati iluminasi global pada grafika 3D (vertex, matrix 4x4: model, view, projection, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data grafika 3D (vertex yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang grafika 3D (vertex, matrix 4x4: model, view, projection dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam teknik analisis terkait grafika 3D (vertex, matrix 4x4: model, view, projection. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung grafika 3D (vertex, matrix 4x4: model, view, projection") dan subbab berikutnya ("Salah tafsir yang lazim mengenai grafika 3D (vertex, matrix 4x4: model, view, projection") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung grafika 3D (vertex, matrix 4x4: model, view, projection" sebagai bekal masuk; tanpa bekal itu, grafika 3D (vertex, matrix 4x4: model, view, projection kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai grafika 3D (vertex, matrix 4x4: model, view, projection", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Grafika, Antarmuka, dan Multimedia ditopang oleh pakem RT Cores Turing 2018 mempercepat ray tracing; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil grafika 3D (vertex, matrix 4x4: model, view, projection sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>D. Salah tafsir yang lazim mengenai grafika 3D (vertex, matrix 4x4: model, view, projection</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan grafika 3D (vertex, matrix 4x4: model, view, projection secara tepat dalam rangkaian teknik analisis terkait grafika 3D (vertex, matrix 4x4: model, view, projection. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok grafika 3D (vertex tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai grafika 3D (vertex dalam teknik analisis terkait grafika 3D (vertex, matrix 4x4: model, view, projection</li>
    <li>Pokok matrix 4x4: model pada subbab ini</li>
    <li>Pokok view pada subbab ini</li>
    <li>Kerangka: RT Cores Turing 2018 mempercepat ray tracing; dimensi hitung terkait: rendering tertunda memisahkan geometri dan pencahayaan (G-buffer)</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: grafika 3D (vertex, matrix 4x4: model, view, projection dipahami mengikuti pakem kelompok Grafika Komputer dan Rendering — RT Cores Turing 2018 mempercepat ray tracing. Pembaca dikenalkan pada kosakata pokoknya — grafika 3D (vertex; matrix 4x4: model; view — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di teknik analisis terkait grafika 3D (vertex, matrix 4x4: model, view, projection, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada grafika 3D (vertex, matrix 4x4: model, view, projection bertumpu pada pakem kelompok ini: Phong menaungi per piksel; Gouraud per verteks. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal grafika 3D (vertex, matrix 4x4: model, view, projection dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi teknik analisis terkait grafika 3D (vertex, matrix 4x4: model, view, projection diambil kasus yang memuat grafika 3D (vertex, lalu grafika 3D (vertex, matrix 4x4: model, view, projection dikerjakan mengikuti pakem Lumen Unreal Engine 5 mendekati iluminasi global sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data grafika 3D (vertex dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga grafika 3D (vertex, matrix 4x4: model, view, projection harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini teknik analisis terkait grafika 3D (vertex, matrix 4x4: model, view, projection dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model grafika 3D (vertex, matrix 4x4: model, view, projection") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam grafika 3D (vertex, matrix 4x4: model, view, projection") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model grafika 3D (vertex, matrix 4x4: model, view, projection" sebagai bekal masuk; tanpa bekal itu, grafika 3D (vertex, matrix 4x4: model, view, projection kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam grafika 3D (vertex, matrix 4x4: model, view, projection", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Grafika, Antarmuka, dan Multimedia, subbab ini menempati simpul yang menghubungkan teknik analisis terkait grafika 3D (vertex, matrix 4x4: model, view, projection dengan pakem anggaran 16,7 milidetik per bingkai untuk 60 fps; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada grafika 3D (vertex, matrix 4x4: model, view, projection, kekeliruan khas pembaca adalah tertukar antara grafika 3D (vertex dan matrix 4x4: model, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>E. Perbandingan dengan pendekatan lain dalam grafika 3D (vertex, matrix 4x4: model, view, projection</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan grafika 3D (vertex, matrix 4x4: model, view, projection secara tepat dalam rangkaian teknik analisis terkait grafika 3D (vertex, matrix 4x4: model, view, projection. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok grafika 3D (vertex tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam grafika 3D (vertex dalam teknik analisis terkait grafika 3D (vertex, matrix 4x4: model, view, projection</li>
    <li>Pokok matrix 4x4: model pada subbab ini</li>
    <li>Pokok view pada subbab ini</li>
    <li>Kerangka: RT Cores Turing 2018 mempercepat ray tracing; kerangka kerja terkait: anggaran 16,7 milidetik per bingkai untuk 60 fps</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah grafika 3D (vertex, matrix 4x4: model, view, projection, dibaca persis dalam pakem kelompok Grafika Komputer dan Rendering: anggaran 16,7 milidetik per bingkai untuk 60 fps. Pembaca dikenalkan pada kosakata pokoknya — grafika 3D (vertex; matrix 4x4: model; view — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di teknik analisis terkait grafika 3D (vertex, matrix 4x4: model, view, projection, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: Phong menaungi per piksel; Gouraud per verteks. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks grafika 3D (vertex, matrix 4x4: model, view, projection.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada grafika 3D (vertex, matrix 4x4: model, view, projection, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang teknik analisis terkait grafika 3D (vertex, matrix 4x4: model, view, projection yang memuat grafika 3D (vertex: diketahui dan ditanyakan ditulis lebih dulu, pakem RT Cores Turing 2018 mempercepat ray tracing diterapkan pada grafika 3D (vertex, matrix 4x4: model, view, projection baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada grafika 3D (vertex diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada grafika 3D (vertex, matrix 4x4: model, view, projection, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam teknik analisis terkait grafika 3D (vertex, matrix 4x4: model, view, projection. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai grafika 3D (vertex, matrix 4x4: model, view, projection") dan subbab berikutnya ("Sintesis sementara mengenai grafika 3D (vertex, matrix 4x4: model, view, projection") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai grafika 3D (vertex, matrix 4x4: model, view, projection" sebagai bekal masuk; tanpa bekal itu, grafika 3D (vertex, matrix 4x4: model, view, projection kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai grafika 3D (vertex, matrix 4x4: model, view, projection", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Grafika, Antarmuka, dan Multimedia, pokok ini bertumpu pada pakem pipeline hibrida meraster visibilitas utama, meray efek pilihan dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>F. Sintesis sementara mengenai grafika 3D (vertex, matrix 4x4: model, view, projection</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan grafika 3D (vertex, matrix 4x4: model, view, projection secara tepat dalam rangkaian teknik analisis terkait grafika 3D (vertex, matrix 4x4: model, view, projection. Pada akhir subbab, pembaca sanggup membedakan grafika 3D (vertex dari matrix 4x4: model dan memilih pendekatan yang tepat untuk masing-masing di dalam teknik analisis terkait grafika 3D (vertex, matrix 4x4: model, view, projection.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai grafika 3D (vertex dalam teknik analisis terkait grafika 3D (vertex, matrix 4x4: model, view, projection</li>
    <li>Pokok matrix 4x4: model pada subbab ini</li>
    <li>Pokok view pada subbab ini</li>
    <li>Kerangka: Phong menaungi per piksel; Gouraud per verteks; dimensi hitung terkait: RT Cores Turing 2018 mempercepat ray tracing</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti grafika 3D (vertex, matrix 4x4: model, view, projection sebagaimana dirumuskan pakem kelompok Grafika Komputer dan Rendering: Lumen Unreal Engine 5 mendekati iluminasi global. Istilah penyusunnya — grafika 3D (vertex; matrix 4x4: model; view — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam teknik analisis terkait grafika 3D (vertex, matrix 4x4: model, view, projection. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur grafika 3D (vertex, matrix 4x4: model, view, projection diringkas oleh pakem kelompok berikut: rendering tertunda memisahkan geometri dan pencahayaan (G-buffer). Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi grafika 3D (vertex, matrix 4x4: model, view, projection pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus grafika 3D (vertex dari awal sampai akhir: rumusan soal, penerapan pakem pipeline hibrida meraster visibilitas utama, meray efek pilihan pada grafika 3D (vertex, matrix 4x4: model, view, projection, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data grafika 3D (vertex yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang grafika 3D (vertex, matrix 4x4: model, view, projection dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam teknik analisis terkait grafika 3D (vertex, matrix 4x4: model, view, projection. Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam grafika 3D (vertex, matrix 4x4: model, view, projection") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Perbandingan dengan pendekatan lain dalam grafika 3D (vertex, matrix 4x4: model, view, projection" sebagai bekal masuk; tanpa bekal itu, grafika 3D (vertex, matrix 4x4: model, view, projection kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal teknik analisis terkait grafika 3D (vertex, matrix 4x4: model, view, projection untuk dipakai pada bab berikutnya, "Keterkaitan depth buffer dengan bahasan lain di buku ini". Kedudukan subbab ini pada cabang Grafika, Antarmuka, dan Multimedia ditopang oleh pakem RT Cores Turing 2018 mempercepat ray tracing; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil grafika 3D (vertex, matrix 4x4: model, view, projection sebagai bahan mentahnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 19: Keterkaitan depth buffer dengan bahasan lain di buku ini</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Grafika 3D: Vertex, Matrix, dan Pipeline" (Bidang Ilmu Komputer, cabang Grafika, Antarmuka, dan Multimedia, kelompok Grafika Komputer dan Rendering). Isi bab bergerak melalui besaran penentu dan hubungan dasar depth buffer; Mekanisme depth buffer langkah demi langkah; Bukti, data, dan contoh pendukung depth buffer; Sejarah singkat pemahaman tentang depth buffer. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan keterkaitan depth buffer dengan bahasan lain di buku ini sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar depth buffer</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan depth buffer secara tepat dalam rangkaian keterkaitan depth buffer dengan bahasan lain di buku ini. Pada akhir subbab, pembaca sanggup membedakan depth buffer dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam keterkaitan depth buffer dengan bahasan lain di buku ini.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam keterkaitan depth buffer dengan bahasan lain di buku ini</li>
    <li>Pokok hubungan dasar depth buffer pada subbab ini</li>
    <li>Kerangka: pipeline hibrida meraster visibilitas utama, meray efek pilihan; kerangka kerja terkait: RT Cores Turing 2018 mempercepat ray tracing</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: depth buffer dipahami mengikuti pakem kelompok Grafika Komputer dan Rendering — rendering tertunda memisahkan geometri dan pencahayaan (G-buffer). Unsur istilah yang menyusunnya (depth buffer) diurai lebih dulu, sebab kekeliruan pada keterkaitan depth buffer dengan bahasan lain di buku ini umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada depth buffer bertumpu pada pakem kelompok ini: pipeline hibrida meraster visibilitas utama, meray efek pilihan. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal depth buffer dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi keterkaitan depth buffer dengan bahasan lain di buku ini diambil kasus yang memuat depth buffer, lalu depth buffer dikerjakan mengikuti pakem RT Cores Turing 2018 mempercepat ray tracing sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data depth buffer dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga depth buffer harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini keterkaitan depth buffer dengan bahasan lain di buku ini dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Mekanisme depth buffer langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, depth buffer meletakkan bekal bagi seluruh rangkaian keterkaitan depth buffer dengan bahasan lain di buku ini. Ke depan, hasilnya diteruskan ke "Mekanisme depth buffer langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Grafika, Antarmuka, dan Multimedia, subbab ini menempati simpul yang menghubungkan keterkaitan depth buffer dengan bahasan lain di buku ini dengan pakem Lumen Unreal Engine 5 mendekati iluminasi global; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada depth buffer, kekeliruan khas pembaca adalah tertukar antara depth buffer dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>B. Mekanisme depth buffer langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan depth buffer secara tepat dalam rangkaian keterkaitan depth buffer dengan bahasan lain di buku ini. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai depth buffer — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme depth buffer langkah demi langkah dalam keterkaitan depth buffer dengan bahasan lain di buku ini</li>
    <li>Kerangka: Lumen Unreal Engine 5 mendekati iluminasi global; kerangka kerja terkait: pipeline hibrida meraster visibilitas utama, meray efek pilihan</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: depth buffer dipahami mengikuti pakem kelompok Grafika Komputer dan Rendering — pipeline hibrida meraster visibilitas utama, meray efek pilihan. Istilah penyusunnya — depth buffer — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam keterkaitan depth buffer dengan bahasan lain di buku ini. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada depth buffer bertumpu pada pakem kelompok ini: RT Cores Turing 2018 mempercepat ray tracing. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal depth buffer dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi keterkaitan depth buffer dengan bahasan lain di buku ini diambil kasus yang memuat depth buffer, lalu depth buffer dikerjakan mengikuti pakem anggaran 16,7 milidetik per bingkai untuk 60 fps sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data depth buffer dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga depth buffer harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam keterkaitan depth buffer dengan bahasan lain di buku ini. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar depth buffer") dan subbab berikutnya ("Bukti, data, dan contoh pendukung depth buffer") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar depth buffer" sebagai bekal masuk; tanpa bekal itu, depth buffer kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung depth buffer", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Grafika, Antarmuka, dan Multimedia, subbab ini menempati simpul yang menghubungkan keterkaitan depth buffer dengan bahasan lain di buku ini dengan pakem rendering tertunda memisahkan geometri dan pencahayaan (G-buffer); menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada depth buffer, kekeliruan khas pembaca adalah tertukar antara depth buffer dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>C. Bukti, data, dan contoh pendukung depth buffer</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan depth buffer secara tepat dalam rangkaian keterkaitan depth buffer dengan bahasan lain di buku ini. Pada akhir subbab, pembaca sanggup membedakan depth buffer dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam keterkaitan depth buffer dengan bahasan lain di buku ini.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam keterkaitan depth buffer dengan bahasan lain di buku ini</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung depth buffer pada subbab ini</li>
    <li>Kerangka: anggaran 16,7 milidetik per bingkai untuk 60 fps; dimensi hitung terkait: Phong menaungi per piksel; Gouraud per verteks</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: depth buffer dipahami mengikuti pakem kelompok Grafika Komputer dan Rendering — Lumen Unreal Engine 5 mendekati iluminasi global. Unsur istilah yang menyusunnya (depth buffer) diurai lebih dulu, sebab kekeliruan pada keterkaitan depth buffer dengan bahasan lain di buku ini umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada depth buffer bertumpu pada pakem kelompok ini: rendering tertunda memisahkan geometri dan pencahayaan (G-buffer). Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal depth buffer dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi keterkaitan depth buffer dengan bahasan lain di buku ini diambil kasus yang memuat depth buffer, lalu depth buffer dikerjakan mengikuti pakem Phong menaungi per piksel; Gouraud per verteks sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data depth buffer dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga depth buffer harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam keterkaitan depth buffer dengan bahasan lain di buku ini. Ruang subbab sebelumnya ("Mekanisme depth buffer langkah demi langkah") dan subbab berikutnya ("Sejarah singkat pemahaman tentang depth buffer") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme depth buffer langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, depth buffer kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang depth buffer", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Grafika, Antarmuka, dan Multimedia, subbab ini menempati simpul yang menghubungkan keterkaitan depth buffer dengan bahasan lain di buku ini dengan pakem pipeline hibrida meraster visibilitas utama, meray efek pilihan; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>D. Sejarah singkat pemahaman tentang depth buffer</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan depth buffer secara tepat dalam rangkaian keterkaitan depth buffer dengan bahasan lain di buku ini. Pada akhir subbab, pembaca sanggup membedakan depth buffer dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam keterkaitan depth buffer dengan bahasan lain di buku ini.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang depth buffer dalam keterkaitan depth buffer dengan bahasan lain di buku ini</li>
    <li>Kerangka: Lumen Unreal Engine 5 mendekati iluminasi global; kerangka kerja terkait: Phong menaungi per piksel; Gouraud per verteks</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah depth buffer, dibaca persis dalam pakem kelompok Grafika Komputer dan Rendering: pipeline hibrida meraster visibilitas utama, meray efek pilihan. Unsur istilah yang menyusunnya (depth buffer) diurai lebih dulu, sebab kekeliruan pada keterkaitan depth buffer dengan bahasan lain di buku ini umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: Phong menaungi per piksel; Gouraud per verteks. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks depth buffer.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada depth buffer, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang keterkaitan depth buffer dengan bahasan lain di buku ini yang memuat depth buffer: diketahui dan ditanyakan ditulis lebih dulu, pakem rendering tertunda memisahkan geometri dan pencahayaan (G-buffer) diterapkan pada depth buffer baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada depth buffer diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada depth buffer, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam keterkaitan depth buffer dengan bahasan lain di buku ini. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung depth buffer") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam depth buffer") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung depth buffer" sebagai bekal masuk; tanpa bekal itu, depth buffer kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam depth buffer", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Grafika, Antarmuka, dan Multimedia, pokok ini bertumpu pada pakem Lumen Unreal Engine 5 mendekati iluminasi global dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>E. Perbandingan dengan pendekatan lain dalam depth buffer</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan depth buffer secara tepat dalam rangkaian keterkaitan depth buffer dengan bahasan lain di buku ini. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai depth buffer — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam depth buffer dalam keterkaitan depth buffer dengan bahasan lain di buku ini</li>
    <li>Kerangka: Lumen Unreal Engine 5 mendekati iluminasi global; dimensi hitung terkait: Phong menaungi per piksel; Gouraud per verteks</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: depth buffer dipahami mengikuti pakem kelompok Grafika Komputer dan Rendering — RT Cores Turing 2018 mempercepat ray tracing. Unsur istilah yang menyusunnya (depth buffer) diurai lebih dulu, sebab kekeliruan pada keterkaitan depth buffer dengan bahasan lain di buku ini umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada depth buffer bertumpu pada pakem kelompok ini: Phong menaungi per piksel; Gouraud per verteks. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal depth buffer dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi keterkaitan depth buffer dengan bahasan lain di buku ini diambil kasus yang memuat depth buffer, lalu depth buffer dikerjakan mengikuti pakem Lumen Unreal Engine 5 mendekati iluminasi global sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data depth buffer dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga depth buffer harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam keterkaitan depth buffer dengan bahasan lain di buku ini. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang depth buffer") dan subbab berikutnya ("Sintesis sementara mengenai depth buffer") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang depth buffer" sebagai bekal masuk; tanpa bekal itu, depth buffer kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai depth buffer", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Grafika, Antarmuka, dan Multimedia, subbab ini menempati simpul yang menghubungkan keterkaitan depth buffer dengan bahasan lain di buku ini dengan pakem anggaran 16,7 milidetik per bingkai untuk 60 fps; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>F. Sintesis sementara mengenai depth buffer</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan depth buffer secara tepat dalam rangkaian keterkaitan depth buffer dengan bahasan lain di buku ini. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil depth buffer dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai depth buffer dalam keterkaitan depth buffer dengan bahasan lain di buku ini</li>
    <li>Kerangka: pipeline hibrida meraster visibilitas utama, meray efek pilihan; dimensi hitung terkait: Lumen Unreal Engine 5 mendekati iluminasi global</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah depth buffer, dibaca persis dalam pakem kelompok Grafika Komputer dan Rendering: RT Cores Turing 2018 mempercepat ray tracing. Istilah penyusunnya — depth buffer — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam keterkaitan depth buffer dengan bahasan lain di buku ini. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: Phong menaungi per piksel; Gouraud per verteks. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks depth buffer.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada depth buffer, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang keterkaitan depth buffer dengan bahasan lain di buku ini yang memuat depth buffer: diketahui dan ditanyakan ditulis lebih dulu, pakem anggaran 16,7 milidetik per bingkai untuk 60 fps diterapkan pada depth buffer baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada depth buffer diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada depth buffer, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam keterkaitan depth buffer dengan bahasan lain di buku ini. Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam depth buffer") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Perbandingan dengan pendekatan lain dalam depth buffer" sebagai bekal masuk; tanpa bekal itu, depth buffer kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal keterkaitan depth buffer dengan bahasan lain di buku ini untuk dipakai pada bab berikutnya, "Model teoretis untuk grafika 3D (vertex, matrix 4x4: model, view, projection". Pada peta cabang Grafika, Antarmuka, dan Multimedia, pokok ini bertumpu pada pakem pipeline hibrida meraster visibilitas utama, meray efek pilihan dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 20: Model teoretis untuk grafika 3D (vertex, matrix 4x4: model, view, projection</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Grafika 3D: Vertex, Matrix, dan Pipeline" (Bidang Ilmu Komputer, cabang Grafika, Antarmuka, dan Multimedia, kelompok Grafika Komputer dan Rendering). Isi bab bergerak melalui pengertian grafika 3D (vertex, matrix 4x4: model, view, projection dan kedudukannya dalam bab ini; Mekanisme grafika 3D (vertex, matrix 4x4: model, view, projection langkah demi langkah; Batas keabsahan dan kegagalan model grafika 3D (vertex, matrix 4x4: model, view, projection; Salah tafsir yang lazim mengenai grafika 3D (vertex, matrix 4x4: model, view, projection. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan model teoretis untuk grafika 3D (vertex, matrix 4x4: model, view, projection sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian grafika 3D (vertex, matrix 4x4: model, view, projection dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan grafika 3D (vertex, matrix 4x4: model, view, projection secara tepat dalam rangkaian model teoretis untuk grafika 3D (vertex, matrix 4x4: model, view, projection. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai grafika 3D (vertex — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian grafika 3D (vertex dalam model teoretis untuk grafika 3D (vertex, matrix 4x4: model, view, projection</li>
    <li>Pokok matrix 4x4: model pada subbab ini</li>
    <li>Pokok view pada subbab ini</li>
    <li>Kerangka: RT Cores Turing 2018 mempercepat ray tracing; kerangka kerja terkait: anggaran 16,7 milidetik per bingkai untuk 60 fps</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: grafika 3D (vertex, matrix 4x4: model, view, projection dipahami mengikuti pakem kelompok Grafika Komputer dan Rendering — Lumen Unreal Engine 5 mendekati iluminasi global. Pembaca dikenalkan pada kosakata pokoknya — grafika 3D (vertex; matrix 4x4: model; view — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di model teoretis untuk grafika 3D (vertex, matrix 4x4: model, view, projection, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada grafika 3D (vertex, matrix 4x4: model, view, projection bertumpu pada pakem kelompok ini: RT Cores Turing 2018 mempercepat ray tracing. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal grafika 3D (vertex, matrix 4x4: model, view, projection dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi model teoretis untuk grafika 3D (vertex, matrix 4x4: model, view, projection diambil kasus yang memuat grafika 3D (vertex, lalu grafika 3D (vertex, matrix 4x4: model, view, projection dikerjakan mengikuti pakem Phong menaungi per piksel; Gouraud per verteks sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data grafika 3D (vertex dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga grafika 3D (vertex, matrix 4x4: model, view, projection harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam model teoretis untuk grafika 3D (vertex, matrix 4x4: model, view, projection. Ruang subbab berikutnya ("Mekanisme grafika 3D (vertex, matrix 4x4: model, view, projection langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, grafika 3D (vertex, matrix 4x4: model, view, projection meletakkan bekal bagi seluruh rangkaian model teoretis untuk grafika 3D (vertex, matrix 4x4: model, view, projection. Ke depan, hasilnya diteruskan ke "Mekanisme grafika 3D (vertex, matrix 4x4: model, view, projection langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Grafika, Antarmuka, dan Multimedia, subbab ini menempati simpul yang menghubungkan model teoretis untuk grafika 3D (vertex, matrix 4x4: model, view, projection dengan pakem pipeline hibrida meraster visibilitas utama, meray efek pilihan; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>B. Mekanisme grafika 3D (vertex, matrix 4x4: model, view, projection langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan grafika 3D (vertex, matrix 4x4: model, view, projection secara tepat dalam rangkaian model teoretis untuk grafika 3D (vertex, matrix 4x4: model, view, projection. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil grafika 3D (vertex dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme grafika 3D (vertex dalam model teoretis untuk grafika 3D (vertex, matrix 4x4: model, view, projection</li>
    <li>Pokok matrix 4x4: model pada subbab ini</li>
    <li>Pokok view pada subbab ini</li>
    <li>Kerangka: Phong menaungi per piksel; Gouraud per verteks; dimensi hitung terkait: pipeline hibrida meraster visibilitas utama, meray efek pilihan</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti grafika 3D (vertex, matrix 4x4: model, view, projection sebagaimana dirumuskan pakem kelompok Grafika Komputer dan Rendering: pipeline hibrida meraster visibilitas utama, meray efek pilihan. Istilah penyusunnya — grafika 3D (vertex; matrix 4x4: model; view — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam model teoretis untuk grafika 3D (vertex, matrix 4x4: model, view, projection. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur grafika 3D (vertex, matrix 4x4: model, view, projection diringkas oleh pakem kelompok berikut: Phong menaungi per piksel; Gouraud per verteks. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi grafika 3D (vertex, matrix 4x4: model, view, projection pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus grafika 3D (vertex dari awal sampai akhir: rumusan soal, penerapan pakem rendering tertunda memisahkan geometri dan pencahayaan (G-buffer) pada grafika 3D (vertex, matrix 4x4: model, view, projection, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data grafika 3D (vertex yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang grafika 3D (vertex, matrix 4x4: model, view, projection dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam model teoretis untuk grafika 3D (vertex, matrix 4x4: model, view, projection. Ruang subbab sebelumnya ("Pengertian grafika 3D (vertex, matrix 4x4: model, view, projection dan kedudukannya dalam bab ini") dan subbab berikutnya ("Batas keabsahan dan kegagalan model grafika 3D (vertex, matrix 4x4: model, view, projection") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian grafika 3D (vertex, matrix 4x4: model, view, projection dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, grafika 3D (vertex, matrix 4x4: model, view, projection kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model grafika 3D (vertex, matrix 4x4: model, view, projection", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Grafika, Antarmuka, dan Multimedia ditopang oleh pakem RT Cores Turing 2018 mempercepat ray tracing; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil grafika 3D (vertex, matrix 4x4: model, view, projection sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada grafika 3D (vertex, matrix 4x4: model, view, projection rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam model teoretis untuk grafika 3D (vertex, matrix 4x4: model, view, projection. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem Phong menaungi per piksel; Gouraud per verteks, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>C. Batas keabsahan dan kegagalan model grafika 3D (vertex, matrix 4x4: model, view, projection</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan grafika 3D (vertex, matrix 4x4: model, view, projection secara tepat dalam rangkaian model teoretis untuk grafika 3D (vertex, matrix 4x4: model, view, projection. Pada akhir subbab, pembaca sanggup membedakan grafika 3D (vertex dari matrix 4x4: model dan memilih pendekatan yang tepat untuk masing-masing di dalam model teoretis untuk grafika 3D (vertex, matrix 4x4: model, view, projection.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam model teoretis untuk grafika 3D (vertex, matrix 4x4: model, view, projection</li>
    <li>Pokok kegagalan model grafika 3D (vertex pada subbab ini</li>
    <li>Pokok matrix 4x4: model pada subbab ini</li>
    <li>Kerangka: Lumen Unreal Engine 5 mendekati iluminasi global; dimensi hitung terkait: Phong menaungi per piksel; Gouraud per verteks</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti grafika 3D (vertex, matrix 4x4: model, view, projection sebagaimana dirumuskan pakem kelompok Grafika Komputer dan Rendering: Phong menaungi per piksel; Gouraud per verteks. Unsur istilah yang menyusunnya (grafika 3D (vertex; matrix 4x4: model; view) diurai lebih dulu, sebab kekeliruan pada model teoretis untuk grafika 3D (vertex, matrix 4x4: model, view, projection umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur grafika 3D (vertex, matrix 4x4: model, view, projection diringkas oleh pakem kelompok berikut: RT Cores Turing 2018 mempercepat ray tracing. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi grafika 3D (vertex, matrix 4x4: model, view, projection pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus grafika 3D (vertex dari awal sampai akhir: rumusan soal, penerapan pakem anggaran 16,7 milidetik per bingkai untuk 60 fps pada grafika 3D (vertex, matrix 4x4: model, view, projection, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data grafika 3D (vertex yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang grafika 3D (vertex, matrix 4x4: model, view, projection dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam model teoretis untuk grafika 3D (vertex, matrix 4x4: model, view, projection. Ruang subbab sebelumnya ("Mekanisme grafika 3D (vertex, matrix 4x4: model, view, projection langkah demi langkah") dan subbab berikutnya ("Salah tafsir yang lazim mengenai grafika 3D (vertex, matrix 4x4: model, view, projection") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme grafika 3D (vertex, matrix 4x4: model, view, projection langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, grafika 3D (vertex, matrix 4x4: model, view, projection kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai grafika 3D (vertex, matrix 4x4: model, view, projection", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Grafika, Antarmuka, dan Multimedia ditopang oleh pakem pipeline hibrida meraster visibilitas utama, meray efek pilihan; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil grafika 3D (vertex, matrix 4x4: model, view, projection sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>D. Salah tafsir yang lazim mengenai grafika 3D (vertex, matrix 4x4: model, view, projection</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan grafika 3D (vertex, matrix 4x4: model, view, projection secara tepat dalam rangkaian model teoretis untuk grafika 3D (vertex, matrix 4x4: model, view, projection. Pada akhir subbab, pembaca sanggup membedakan grafika 3D (vertex dari matrix 4x4: model dan memilih pendekatan yang tepat untuk masing-masing di dalam model teoretis untuk grafika 3D (vertex, matrix 4x4: model, view, projection.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai grafika 3D (vertex dalam model teoretis untuk grafika 3D (vertex, matrix 4x4: model, view, projection</li>
    <li>Pokok matrix 4x4: model pada subbab ini</li>
    <li>Pokok view pada subbab ini</li>
    <li>Kerangka: rendering tertunda memisahkan geometri dan pencahayaan (G-buffer); kerangka kerja terkait: Lumen Unreal Engine 5 mendekati iluminasi global</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti grafika 3D (vertex, matrix 4x4: model, view, projection sebagaimana dirumuskan pakem kelompok Grafika Komputer dan Rendering: Phong menaungi per piksel; Gouraud per verteks. Pembaca dikenalkan pada kosakata pokoknya — grafika 3D (vertex; matrix 4x4: model; view — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di model teoretis untuk grafika 3D (vertex, matrix 4x4: model, view, projection, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur grafika 3D (vertex, matrix 4x4: model, view, projection diringkas oleh pakem kelompok berikut: anggaran 16,7 milidetik per bingkai untuk 60 fps. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi grafika 3D (vertex, matrix 4x4: model, view, projection pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus grafika 3D (vertex dari awal sampai akhir: rumusan soal, penerapan pakem rendering tertunda memisahkan geometri dan pencahayaan (G-buffer) pada grafika 3D (vertex, matrix 4x4: model, view, projection, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data grafika 3D (vertex yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang grafika 3D (vertex, matrix 4x4: model, view, projection dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini model teoretis untuk grafika 3D (vertex, matrix 4x4: model, view, projection dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model grafika 3D (vertex, matrix 4x4: model, view, projection") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan grafika 3D (vertex, matrix 4x4: model, view, projection") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model grafika 3D (vertex, matrix 4x4: model, view, projection" sebagai bekal masuk; tanpa bekal itu, grafika 3D (vertex, matrix 4x4: model, view, projection kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan grafika 3D (vertex, matrix 4x4: model, view, projection", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Grafika, Antarmuka, dan Multimedia ditopang oleh pakem pipeline hibrida meraster visibilitas utama, meray efek pilihan; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil grafika 3D (vertex, matrix 4x4: model, view, projection sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada grafika 3D (vertex, matrix 4x4: model, view, projection rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam model teoretis untuk grafika 3D (vertex, matrix 4x4: model, view, projection. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem anggaran 16,7 milidetik per bingkai untuk 60 fps, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>E. Teknik pengukuran yang terkait dengan grafika 3D (vertex, matrix 4x4: model, view, projection</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan grafika 3D (vertex, matrix 4x4: model, view, projection secara tepat dalam rangkaian model teoretis untuk grafika 3D (vertex, matrix 4x4: model, view, projection. Pada akhir subbab, pembaca sanggup membedakan grafika 3D (vertex dari matrix 4x4: model dan memilih pendekatan yang tepat untuk masing-masing di dalam model teoretis untuk grafika 3D (vertex, matrix 4x4: model, view, projection.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan grafika 3D (vertex dalam model teoretis untuk grafika 3D (vertex, matrix 4x4: model, view, projection</li>
    <li>Pokok matrix 4x4: model pada subbab ini</li>
    <li>Pokok view pada subbab ini</li>
    <li>Kerangka: rendering tertunda memisahkan geometri dan pencahayaan (G-buffer); dimensi hitung terkait: Phong menaungi per piksel; Gouraud per verteks</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah grafika 3D (vertex, matrix 4x4: model, view, projection, dibaca persis dalam pakem kelompok Grafika Komputer dan Rendering: anggaran 16,7 milidetik per bingkai untuk 60 fps. Istilah penyusunnya — grafika 3D (vertex; matrix 4x4: model; view — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam model teoretis untuk grafika 3D (vertex, matrix 4x4: model, view, projection. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: rendering tertunda memisahkan geometri dan pencahayaan (G-buffer). Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks grafika 3D (vertex, matrix 4x4: model, view, projection.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada grafika 3D (vertex, matrix 4x4: model, view, projection, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang model teoretis untuk grafika 3D (vertex, matrix 4x4: model, view, projection yang memuat grafika 3D (vertex: diketahui dan ditanyakan ditulis lebih dulu, pakem pipeline hibrida meraster visibilitas utama, meray efek pilihan diterapkan pada grafika 3D (vertex, matrix 4x4: model, view, projection baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada grafika 3D (vertex diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada grafika 3D (vertex, matrix 4x4: model, view, projection, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam model teoretis untuk grafika 3D (vertex, matrix 4x4: model, view, projection. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai grafika 3D (vertex, matrix 4x4: model, view, projection") dan subbab berikutnya ("Sintesis sementara mengenai grafika 3D (vertex, matrix 4x4: model, view, projection") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai grafika 3D (vertex, matrix 4x4: model, view, projection" sebagai bekal masuk; tanpa bekal itu, grafika 3D (vertex, matrix 4x4: model, view, projection kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai grafika 3D (vertex, matrix 4x4: model, view, projection", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Grafika, Antarmuka, dan Multimedia, pokok ini bertumpu pada pakem Phong menaungi per piksel; Gouraud per verteks dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada grafika 3D (vertex, matrix 4x4: model, view, projection ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (rendering tertunda memisahkan geometri dan pencahayaan (G-buffer)); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>F. Sintesis sementara mengenai grafika 3D (vertex, matrix 4x4: model, view, projection</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan grafika 3D (vertex, matrix 4x4: model, view, projection secara tepat dalam rangkaian model teoretis untuk grafika 3D (vertex, matrix 4x4: model, view, projection. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil grafika 3D (vertex dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai grafika 3D (vertex dalam model teoretis untuk grafika 3D (vertex, matrix 4x4: model, view, projection</li>
    <li>Pokok matrix 4x4: model pada subbab ini</li>
    <li>Pokok view pada subbab ini</li>
    <li>Kerangka: Lumen Unreal Engine 5 mendekati iluminasi global; kerangka kerja terkait: Phong menaungi per piksel; Gouraud per verteks</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: grafika 3D (vertex, matrix 4x4: model, view, projection dipahami mengikuti pakem kelompok Grafika Komputer dan Rendering — anggaran 16,7 milidetik per bingkai untuk 60 fps. Istilah penyusunnya — grafika 3D (vertex; matrix 4x4: model; view — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam model teoretis untuk grafika 3D (vertex, matrix 4x4: model, view, projection. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada grafika 3D (vertex, matrix 4x4: model, view, projection bertumpu pada pakem kelompok ini: Phong menaungi per piksel; Gouraud per verteks. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal grafika 3D (vertex, matrix 4x4: model, view, projection dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi model teoretis untuk grafika 3D (vertex, matrix 4x4: model, view, projection diambil kasus yang memuat grafika 3D (vertex, lalu grafika 3D (vertex, matrix 4x4: model, view, projection dikerjakan mengikuti pakem pipeline hibrida meraster visibilitas utama, meray efek pilihan sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data grafika 3D (vertex dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga grafika 3D (vertex, matrix 4x4: model, view, projection harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini model teoretis untuk grafika 3D (vertex, matrix 4x4: model, view, projection dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan grafika 3D (vertex, matrix 4x4: model, view, projection") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan grafika 3D (vertex, matrix 4x4: model, view, projection" sebagai bekal masuk; tanpa bekal itu, grafika 3D (vertex, matrix 4x4: model, view, projection kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal model teoretis untuk grafika 3D (vertex, matrix 4x4: model, view, projection untuk dipakai pada bab berikutnya, "Parameter penentu dan sensitivitasnya pada rasterization pipeline". Dalam susunan cabang Grafika, Antarmuka, dan Multimedia, subbab ini menempati simpul yang menghubungkan model teoretis untuk grafika 3D (vertex, matrix 4x4: model, view, projection dengan pakem RT Cores Turing 2018 mempercepat ray tracing; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 21: Parameter penentu dan sensitivitasnya pada rasterization pipeline</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Grafika 3D: Vertex, Matrix, dan Pipeline" (Bidang Ilmu Komputer, cabang Grafika, Antarmuka, dan Multimedia, kelompok Grafika Komputer dan Rendering). Isi bab bergerak melalui bukti, data, dan contoh pendukung rasterization pipeline; Penerapan rasterization pipeline pada kasus nyata; Batas keabsahan dan kegagalan model rasterization pipeline; Salah tafsir yang lazim mengenai rasterization pipeline. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan parameter penentu dan sensitivitasnya pada rasterization pipeline sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Bukti, data, dan contoh pendukung rasterization pipeline</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan rasterization pipeline secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada rasterization pipeline. Pada akhir subbab, pembaca sanggup membedakan rasterization pipeline dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam parameter penentu dan sensitivitasnya pada rasterization pipeline.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam parameter penentu dan sensitivitasnya pada rasterization pipeline</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung rasterization pipeline pada subbab ini</li>
    <li>Kerangka: pipeline hibrida meraster visibilitas utama, meray efek pilihan; kerangka kerja terkait: Lumen Unreal Engine 5 mendekati iluminasi global</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti rasterization pipeline sebagaimana dirumuskan pakem kelompok Grafika Komputer dan Rendering: pipeline hibrida meraster visibilitas utama, meray efek pilihan. Unsur istilah yang menyusunnya (rasterization pipeline) diurai lebih dulu, sebab kekeliruan pada parameter penentu dan sensitivitasnya pada rasterization pipeline umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur rasterization pipeline diringkas oleh pakem kelompok berikut: RT Cores Turing 2018 mempercepat ray tracing. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi rasterization pipeline pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus rasterization pipeline dari awal sampai akhir: rumusan soal, penerapan pakem rendering tertunda memisahkan geometri dan pencahayaan (G-buffer) pada rasterization pipeline, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data rasterization pipeline yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang rasterization pipeline dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam parameter penentu dan sensitivitasnya pada rasterization pipeline. Ruang subbab berikutnya ("Penerapan rasterization pipeline pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, rasterization pipeline meletakkan bekal bagi seluruh rangkaian parameter penentu dan sensitivitasnya pada rasterization pipeline. Ke depan, hasilnya diteruskan ke "Penerapan rasterization pipeline pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Grafika, Antarmuka, dan Multimedia ditopang oleh pakem anggaran 16,7 milidetik per bingkai untuk 60 fps; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil rasterization pipeline sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>B. Penerapan rasterization pipeline pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan rasterization pipeline secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada rasterization pipeline. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil rasterization pipeline dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan rasterization pipeline pada kasus nyata dalam parameter penentu dan sensitivitasnya pada rasterization pipeline</li>
    <li>Kerangka: Phong menaungi per piksel; Gouraud per verteks; dimensi hitung terkait: Lumen Unreal Engine 5 mendekati iluminasi global</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah rasterization pipeline, dibaca persis dalam pakem kelompok Grafika Komputer dan Rendering: pipeline hibrida meraster visibilitas utama, meray efek pilihan. Istilah penyusunnya — rasterization pipeline — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam parameter penentu dan sensitivitasnya pada rasterization pipeline. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: anggaran 16,7 milidetik per bingkai untuk 60 fps. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks rasterization pipeline.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada rasterization pipeline, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang parameter penentu dan sensitivitasnya pada rasterization pipeline yang memuat rasterization pipeline: diketahui dan ditanyakan ditulis lebih dulu, pakem Lumen Unreal Engine 5 mendekati iluminasi global diterapkan pada rasterization pipeline baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada rasterization pipeline diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada rasterization pipeline, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam parameter penentu dan sensitivitasnya pada rasterization pipeline. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung rasterization pipeline") dan subbab berikutnya ("Batas keabsahan dan kegagalan model rasterization pipeline") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung rasterization pipeline" sebagai bekal masuk; tanpa bekal itu, rasterization pipeline kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model rasterization pipeline", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Grafika, Antarmuka, dan Multimedia, pokok ini bertumpu pada pakem rendering tertunda memisahkan geometri dan pencahayaan (G-buffer) dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada rasterization pipeline ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (anggaran 16,7 milidetik per bingkai untuk 60 fps); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>C. Batas keabsahan dan kegagalan model rasterization pipeline</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan rasterization pipeline secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada rasterization pipeline. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai rasterization pipeline — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam parameter penentu dan sensitivitasnya pada rasterization pipeline</li>
    <li>Pokok kegagalan model rasterization pipeline pada subbab ini</li>
    <li>Kerangka: Phong menaungi per piksel; Gouraud per verteks; kerangka kerja terkait: rendering tertunda memisahkan geometri dan pencahayaan (G-buffer)</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah rasterization pipeline, dibaca persis dalam pakem kelompok Grafika Komputer dan Rendering: pipeline hibrida meraster visibilitas utama, meray efek pilihan. Istilah penyusunnya — rasterization pipeline — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam parameter penentu dan sensitivitasnya pada rasterization pipeline. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: Lumen Unreal Engine 5 mendekati iluminasi global. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks rasterization pipeline.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada rasterization pipeline, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang parameter penentu dan sensitivitasnya pada rasterization pipeline yang memuat rasterization pipeline: diketahui dan ditanyakan ditulis lebih dulu, pakem Phong menaungi per piksel; Gouraud per verteks diterapkan pada rasterization pipeline baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada rasterization pipeline diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada rasterization pipeline, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam parameter penentu dan sensitivitasnya pada rasterization pipeline. Ruang subbab sebelumnya ("Penerapan rasterization pipeline pada kasus nyata") dan subbab berikutnya ("Salah tafsir yang lazim mengenai rasterization pipeline") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan rasterization pipeline pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, rasterization pipeline kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai rasterization pipeline", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Grafika, Antarmuka, dan Multimedia, pokok ini bertumpu pada pakem anggaran 16,7 milidetik per bingkai untuk 60 fps dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>D. Salah tafsir yang lazim mengenai rasterization pipeline</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan rasterization pipeline secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada rasterization pipeline. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil rasterization pipeline dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai rasterization pipeline dalam parameter penentu dan sensitivitasnya pada rasterization pipeline</li>
    <li>Kerangka: anggaran 16,7 milidetik per bingkai untuk 60 fps; kerangka kerja terkait: rendering tertunda memisahkan geometri dan pencahayaan (G-buffer)</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti rasterization pipeline sebagaimana dirumuskan pakem kelompok Grafika Komputer dan Rendering: pipeline hibrida meraster visibilitas utama, meray efek pilihan. Unsur istilah yang menyusunnya (rasterization pipeline) diurai lebih dulu, sebab kekeliruan pada parameter penentu dan sensitivitasnya pada rasterization pipeline umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur rasterization pipeline diringkas oleh pakem kelompok berikut: RT Cores Turing 2018 mempercepat ray tracing. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi rasterization pipeline pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus rasterization pipeline dari awal sampai akhir: rumusan soal, penerapan pakem Lumen Unreal Engine 5 mendekati iluminasi global pada rasterization pipeline, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data rasterization pipeline yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang rasterization pipeline dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam parameter penentu dan sensitivitasnya pada rasterization pipeline. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model rasterization pipeline") dan subbab berikutnya ("Pertanyaan terbuka terkait rasterization pipeline") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model rasterization pipeline" sebagai bekal masuk; tanpa bekal itu, rasterization pipeline kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait rasterization pipeline", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Grafika, Antarmuka, dan Multimedia ditopang oleh pakem rendering tertunda memisahkan geometri dan pencahayaan (G-buffer); dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil rasterization pipeline sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada rasterization pipeline rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam parameter penentu dan sensitivitasnya pada rasterization pipeline. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem RT Cores Turing 2018 mempercepat ray tracing, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>E. Pertanyaan terbuka terkait rasterization pipeline</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan rasterization pipeline secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada rasterization pipeline. Pada akhir subbab, pembaca sanggup membedakan rasterization pipeline dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam parameter penentu dan sensitivitasnya pada rasterization pipeline.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait rasterization pipeline dalam parameter penentu dan sensitivitasnya pada rasterization pipeline</li>
    <li>Kerangka: Lumen Unreal Engine 5 mendekati iluminasi global; dimensi hitung terkait: pipeline hibrida meraster visibilitas utama, meray efek pilihan</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: rasterization pipeline dipahami mengikuti pakem kelompok Grafika Komputer dan Rendering — pipeline hibrida meraster visibilitas utama, meray efek pilihan. Pembaca dikenalkan pada kosakata pokoknya — rasterization pipeline — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di parameter penentu dan sensitivitasnya pada rasterization pipeline, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada rasterization pipeline bertumpu pada pakem kelompok ini: RT Cores Turing 2018 mempercepat ray tracing. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal rasterization pipeline dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi parameter penentu dan sensitivitasnya pada rasterization pipeline diambil kasus yang memuat rasterization pipeline, lalu rasterization pipeline dikerjakan mengikuti pakem rendering tertunda memisahkan geometri dan pencahayaan (G-buffer) sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data rasterization pipeline dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga rasterization pipeline harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam parameter penentu dan sensitivitasnya pada rasterization pipeline. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai rasterization pipeline") dan subbab berikutnya ("Sintesis sementara mengenai rasterization pipeline") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai rasterization pipeline" sebagai bekal masuk; tanpa bekal itu, rasterization pipeline kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai rasterization pipeline", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Grafika, Antarmuka, dan Multimedia, subbab ini menempati simpul yang menghubungkan parameter penentu dan sensitivitasnya pada rasterization pipeline dengan pakem Phong menaungi per piksel; Gouraud per verteks; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>F. Sintesis sementara mengenai rasterization pipeline</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan rasterization pipeline secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada rasterization pipeline. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai rasterization pipeline — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai rasterization pipeline dalam parameter penentu dan sensitivitasnya pada rasterization pipeline</li>
    <li>Kerangka: pipeline hibrida meraster visibilitas utama, meray efek pilihan; dimensi hitung terkait: anggaran 16,7 milidetik per bingkai untuk 60 fps</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: rasterization pipeline dipahami mengikuti pakem kelompok Grafika Komputer dan Rendering — pipeline hibrida meraster visibilitas utama, meray efek pilihan. Unsur istilah yang menyusunnya (rasterization pipeline) diurai lebih dulu, sebab kekeliruan pada parameter penentu dan sensitivitasnya pada rasterization pipeline umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada rasterization pipeline bertumpu pada pakem kelompok ini: Phong menaungi per piksel; Gouraud per verteks. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal rasterization pipeline dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi parameter penentu dan sensitivitasnya pada rasterization pipeline diambil kasus yang memuat rasterization pipeline, lalu rasterization pipeline dikerjakan mengikuti pakem RT Cores Turing 2018 mempercepat ray tracing sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data rasterization pipeline dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga rasterization pipeline harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini parameter penentu dan sensitivitasnya pada rasterization pipeline dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait rasterization pipeline") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait rasterization pipeline" sebagai bekal masuk; tanpa bekal itu, rasterization pipeline kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal parameter penentu dan sensitivitasnya pada rasterization pipeline untuk dipakai pada bab berikutnya, "Studi kasus: z-buffer) pada sistem nyata". Dalam susunan cabang Grafika, Antarmuka, dan Multimedia, subbab ini menempati simpul yang menghubungkan parameter penentu dan sensitivitasnya pada rasterization pipeline dengan pakem Lumen Unreal Engine 5 mendekati iluminasi global; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 22: Studi kasus: z-buffer) pada sistem nyata</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Grafika 3D: Vertex, Matrix, dan Pipeline" (Bidang Ilmu Komputer, cabang Grafika, Antarmuka, dan Multimedia, kelompok Grafika Komputer dan Rendering). Isi bab bergerak melalui pengertian z-buffer) dan kedudukannya dalam bab ini; Mekanisme z-buffer) langkah demi langkah; Salah tafsir yang lazim mengenai z-buffer); Sejarah singkat pemahaman tentang z-buffer). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan studi kasus: z-buffer) pada sistem nyata sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian z-buffer) dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan z-buffer) secara tepat dalam rangkaian studi kasus: z-buffer) pada sistem nyata. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil z-buffer) dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian z-buffer) dalam studi kasus: z-buffer) pada sistem nyata</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: RT Cores Turing 2018 mempercepat ray tracing; kerangka kerja terkait: Lumen Unreal Engine 5 mendekati iluminasi global</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti z-buffer) sebagaimana dirumuskan pakem kelompok Grafika Komputer dan Rendering: pipeline hibrida meraster visibilitas utama, meray efek pilihan. Pembaca dikenalkan pada kosakata pokoknya — z-buffer) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di studi kasus: z-buffer) pada sistem nyata, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur z-buffer) diringkas oleh pakem kelompok berikut: Phong menaungi per piksel; Gouraud per verteks. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi z-buffer) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus z-buffer) dari awal sampai akhir: rumusan soal, penerapan pakem rendering tertunda memisahkan geometri dan pencahayaan (G-buffer) pada z-buffer), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data z-buffer) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang z-buffer) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam studi kasus: z-buffer) pada sistem nyata. Ruang subbab berikutnya ("Mekanisme z-buffer) langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, z-buffer) meletakkan bekal bagi seluruh rangkaian studi kasus: z-buffer) pada sistem nyata. Ke depan, hasilnya diteruskan ke "Mekanisme z-buffer) langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Grafika, Antarmuka, dan Multimedia ditopang oleh pakem RT Cores Turing 2018 mempercepat ray tracing; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil z-buffer) sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>B. Mekanisme z-buffer) langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan z-buffer) secara tepat dalam rangkaian studi kasus: z-buffer) pada sistem nyata. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil z-buffer) dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme z-buffer) langkah demi langkah dalam studi kasus: z-buffer) pada sistem nyata</li>
    <li>Kerangka: pipeline hibrida meraster visibilitas utama, meray efek pilihan; dimensi hitung terkait: Lumen Unreal Engine 5 mendekati iluminasi global</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti z-buffer) sebagaimana dirumuskan pakem kelompok Grafika Komputer dan Rendering: Lumen Unreal Engine 5 mendekati iluminasi global. Istilah penyusunnya — z-buffer) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam studi kasus: z-buffer) pada sistem nyata. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur z-buffer) diringkas oleh pakem kelompok berikut: anggaran 16,7 milidetik per bingkai untuk 60 fps. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi z-buffer) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus z-buffer) dari awal sampai akhir: rumusan soal, penerapan pakem pipeline hibrida meraster visibilitas utama, meray efek pilihan pada z-buffer), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data z-buffer) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang z-buffer) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam studi kasus: z-buffer) pada sistem nyata. Ruang subbab sebelumnya ("Pengertian z-buffer) dan kedudukannya dalam bab ini") dan subbab berikutnya ("Salah tafsir yang lazim mengenai z-buffer)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian z-buffer) dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, z-buffer) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai z-buffer)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Grafika, Antarmuka, dan Multimedia ditopang oleh pakem rendering tertunda memisahkan geometri dan pencahayaan (G-buffer); dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil z-buffer) sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada z-buffer) rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam studi kasus: z-buffer) pada sistem nyata. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem anggaran 16,7 milidetik per bingkai untuk 60 fps, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>C. Salah tafsir yang lazim mengenai z-buffer)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan z-buffer) secara tepat dalam rangkaian studi kasus: z-buffer) pada sistem nyata. Pada akhir subbab, pembaca sanggup membedakan z-buffer) dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam studi kasus: z-buffer) pada sistem nyata.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai z-buffer) dalam studi kasus: z-buffer) pada sistem nyata</li>
    <li>Kerangka: anggaran 16,7 milidetik per bingkai untuk 60 fps; dimensi hitung terkait: Lumen Unreal Engine 5 mendekati iluminasi global</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: z-buffer) dipahami mengikuti pakem kelompok Grafika Komputer dan Rendering — Phong menaungi per piksel; Gouraud per verteks. Istilah penyusunnya — z-buffer) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam studi kasus: z-buffer) pada sistem nyata. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada z-buffer) bertumpu pada pakem kelompok ini: rendering tertunda memisahkan geometri dan pencahayaan (G-buffer). Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal z-buffer) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi studi kasus: z-buffer) pada sistem nyata diambil kasus yang memuat z-buffer), lalu z-buffer) dikerjakan mengikuti pakem anggaran 16,7 milidetik per bingkai untuk 60 fps sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data z-buffer) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga z-buffer) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam studi kasus: z-buffer) pada sistem nyata. Ruang subbab sebelumnya ("Mekanisme z-buffer) langkah demi langkah") dan subbab berikutnya ("Sejarah singkat pemahaman tentang z-buffer)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme z-buffer) langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, z-buffer) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang z-buffer)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Grafika, Antarmuka, dan Multimedia, subbab ini menempati simpul yang menghubungkan studi kasus: z-buffer) pada sistem nyata dengan pakem Lumen Unreal Engine 5 mendekati iluminasi global; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada z-buffer), kekeliruan khas pembaca adalah tertukar antara z-buffer) dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>D. Sejarah singkat pemahaman tentang z-buffer)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan z-buffer) secara tepat dalam rangkaian studi kasus: z-buffer) pada sistem nyata. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai z-buffer) — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang z-buffer) dalam studi kasus: z-buffer) pada sistem nyata</li>
    <li>Kerangka: RT Cores Turing 2018 mempercepat ray tracing; dimensi hitung terkait: rendering tertunda memisahkan geometri dan pencahayaan (G-buffer)</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: z-buffer) dipahami mengikuti pakem kelompok Grafika Komputer dan Rendering — Phong menaungi per piksel; Gouraud per verteks. Unsur istilah yang menyusunnya (z-buffer)) diurai lebih dulu, sebab kekeliruan pada studi kasus: z-buffer) pada sistem nyata umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada z-buffer) bertumpu pada pakem kelompok ini: Lumen Unreal Engine 5 mendekati iluminasi global. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal z-buffer) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi studi kasus: z-buffer) pada sistem nyata diambil kasus yang memuat z-buffer), lalu z-buffer) dikerjakan mengikuti pakem RT Cores Turing 2018 mempercepat ray tracing sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data z-buffer) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga z-buffer) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam studi kasus: z-buffer) pada sistem nyata. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai z-buffer)") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan z-buffer)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai z-buffer)" sebagai bekal masuk; tanpa bekal itu, z-buffer) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan z-buffer)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Grafika, Antarmuka, dan Multimedia, subbab ini menempati simpul yang menghubungkan studi kasus: z-buffer) pada sistem nyata dengan pakem rendering tertunda memisahkan geometri dan pencahayaan (G-buffer); menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>E. Teknik pengukuran yang terkait dengan z-buffer)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan z-buffer) secara tepat dalam rangkaian studi kasus: z-buffer) pada sistem nyata. Pada akhir subbab, pembaca sanggup membedakan z-buffer) dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam studi kasus: z-buffer) pada sistem nyata.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan z-buffer) dalam studi kasus: z-buffer) pada sistem nyata</li>
    <li>Kerangka: pipeline hibrida meraster visibilitas utama, meray efek pilihan; kerangka kerja terkait: anggaran 16,7 milidetik per bingkai untuk 60 fps</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: z-buffer) dipahami mengikuti pakem kelompok Grafika Komputer dan Rendering — pipeline hibrida meraster visibilitas utama, meray efek pilihan. Unsur istilah yang menyusunnya (z-buffer)) diurai lebih dulu, sebab kekeliruan pada studi kasus: z-buffer) pada sistem nyata umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada z-buffer) bertumpu pada pakem kelompok ini: RT Cores Turing 2018 mempercepat ray tracing. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal z-buffer) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi studi kasus: z-buffer) pada sistem nyata diambil kasus yang memuat z-buffer), lalu z-buffer) dikerjakan mengikuti pakem Phong menaungi per piksel; Gouraud per verteks sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data z-buffer) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga z-buffer) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam studi kasus: z-buffer) pada sistem nyata. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang z-buffer)") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam z-buffer)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang z-buffer)" sebagai bekal masuk; tanpa bekal itu, z-buffer) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam z-buffer)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Grafika, Antarmuka, dan Multimedia, subbab ini menempati simpul yang menghubungkan studi kasus: z-buffer) pada sistem nyata dengan pakem anggaran 16,7 milidetik per bingkai untuk 60 fps; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada z-buffer), kekeliruan khas pembaca adalah tertukar antara z-buffer) dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>F. Perbandingan dengan pendekatan lain dalam z-buffer)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan z-buffer) secara tepat dalam rangkaian studi kasus: z-buffer) pada sistem nyata. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai z-buffer) — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam z-buffer) dalam studi kasus: z-buffer) pada sistem nyata</li>
    <li>Kerangka: anggaran 16,7 milidetik per bingkai untuk 60 fps; kerangka kerja terkait: Phong menaungi per piksel; Gouraud per verteks</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah z-buffer), dibaca persis dalam pakem kelompok Grafika Komputer dan Rendering: anggaran 16,7 milidetik per bingkai untuk 60 fps. Pembaca dikenalkan pada kosakata pokoknya — z-buffer) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di studi kasus: z-buffer) pada sistem nyata, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: rendering tertunda memisahkan geometri dan pencahayaan (G-buffer). Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks z-buffer).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada z-buffer), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang studi kasus: z-buffer) pada sistem nyata yang memuat z-buffer): diketahui dan ditanyakan ditulis lebih dulu, pakem RT Cores Turing 2018 mempercepat ray tracing diterapkan pada z-buffer) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada z-buffer) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada z-buffer), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam studi kasus: z-buffer) pada sistem nyata. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan z-buffer)") dan subbab berikutnya ("Sintesis sementara mengenai z-buffer)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan z-buffer)" sebagai bekal masuk; tanpa bekal itu, z-buffer) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai z-buffer)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Grafika, Antarmuka, dan Multimedia, pokok ini bertumpu pada pakem Lumen Unreal Engine 5 mendekati iluminasi global dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>G. Sintesis sementara mengenai z-buffer)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan z-buffer) secara tepat dalam rangkaian studi kasus: z-buffer) pada sistem nyata. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil z-buffer) dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai z-buffer) dalam studi kasus: z-buffer) pada sistem nyata</li>
    <li>Kerangka: Lumen Unreal Engine 5 mendekati iluminasi global; dimensi hitung terkait: Phong menaungi per piksel; Gouraud per verteks</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah z-buffer), dibaca persis dalam pakem kelompok Grafika Komputer dan Rendering: rendering tertunda memisahkan geometri dan pencahayaan (G-buffer). Unsur istilah yang menyusunnya (z-buffer)) diurai lebih dulu, sebab kekeliruan pada studi kasus: z-buffer) pada sistem nyata umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: pipeline hibrida meraster visibilitas utama, meray efek pilihan. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks z-buffer).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada z-buffer), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang studi kasus: z-buffer) pada sistem nyata yang memuat z-buffer): diketahui dan ditanyakan ditulis lebih dulu, pakem Lumen Unreal Engine 5 mendekati iluminasi global diterapkan pada z-buffer) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada z-buffer) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada z-buffer), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini studi kasus: z-buffer) pada sistem nyata dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam z-buffer)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Perbandingan dengan pendekatan lain dalam z-buffer)" sebagai bekal masuk; tanpa bekal itu, z-buffer) kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal studi kasus: z-buffer) pada sistem nyata untuk dipakai pada bab berikutnya, "Sintesis dan pertanyaan terbuka: grafika 3D: Vertex, Matrix, dan Pipeline". Pada peta cabang Grafika, Antarmuka, dan Multimedia, pokok ini bertumpu pada pakem RT Cores Turing 2018 mempercepat ray tracing dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 23: Sintesis dan pertanyaan terbuka: grafika 3D: Vertex, Matrix, dan Pipeline</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Grafika 3D: Vertex, Matrix, dan Pipeline" (Bidang Ilmu Komputer, cabang Grafika, Antarmuka, dan Multimedia, kelompok Grafika Komputer dan Rendering). Isi bab bergerak melalui pengertian sintesis dan pertanyaan terbuka buku ini dan kedudukannya dalam bab ini; Bukti, data, dan contoh pendukung sintesis dan pertanyaan terbuka buku ini; Batas keabsahan dan kegagalan model sintesis dan pertanyaan terbuka buku ini; Pertanyaan terbuka terkait sintesis dan pertanyaan terbuka buku ini. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan sintesis dan pertanyaan terbuka: grafika 3D: Vertex, Matrix, dan Pipeline sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian sintesis dan pertanyaan terbuka buku ini dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: grafika 3D: Vertex, Matrix, dan Pipeline. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok sintesis tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian sintesis dalam sintesis dan pertanyaan terbuka: grafika 3D: Vertex, Matrix, dan Pipeline</li>
    <li>Pokok pertanyaan terbuka buku ini pada subbab ini</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: anggaran 16,7 milidetik per bingkai untuk 60 fps; dimensi hitung terkait: RT Cores Turing 2018 mempercepat ray tracing</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti sintesis dan pertanyaan terbuka buku ini sebagaimana dirumuskan pakem kelompok Grafika Komputer dan Rendering: pipeline hibrida meraster visibilitas utama, meray efek pilihan. Unsur istilah yang menyusunnya (sintesis; pertanyaan terbuka buku ini) diurai lebih dulu, sebab kekeliruan pada sintesis dan pertanyaan terbuka: grafika 3D: Vertex, Matrix, dan Pipeline umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur sintesis dan pertanyaan terbuka buku ini diringkas oleh pakem kelompok berikut: RT Cores Turing 2018 mempercepat ray tracing. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi sintesis dan pertanyaan terbuka buku ini pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus sintesis dari awal sampai akhir: rumusan soal, penerapan pakem anggaran 16,7 milidetik per bingkai untuk 60 fps pada sintesis dan pertanyaan terbuka buku ini, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data sintesis yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang sintesis dan pertanyaan terbuka buku ini dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam sintesis dan pertanyaan terbuka: grafika 3D: Vertex, Matrix, dan Pipeline. Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, sintesis dan pertanyaan terbuka buku ini meletakkan bekal bagi seluruh rangkaian sintesis dan pertanyaan terbuka: grafika 3D: Vertex, Matrix, dan Pipeline. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung sintesis dan pertanyaan terbuka buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Grafika, Antarmuka, dan Multimedia ditopang oleh pakem Phong menaungi per piksel; Gouraud per verteks; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil sintesis dan pertanyaan terbuka buku ini sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung sintesis dan pertanyaan terbuka buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: grafika 3D: Vertex, Matrix, dan Pipeline. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok sintesis tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam sintesis dan pertanyaan terbuka: grafika 3D: Vertex, Matrix, dan Pipeline</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung sintesis pada subbab ini</li>
    <li>Kerangka: pipeline hibrida meraster visibilitas utama, meray efek pilihan; dimensi hitung terkait: rendering tertunda memisahkan geometri dan pencahayaan (G-buffer)</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti sintesis dan pertanyaan terbuka buku ini sebagaimana dirumuskan pakem kelompok Grafika Komputer dan Rendering: pipeline hibrida meraster visibilitas utama, meray efek pilihan. Istilah penyusunnya — sintesis; pertanyaan terbuka buku ini — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam sintesis dan pertanyaan terbuka: grafika 3D: Vertex, Matrix, dan Pipeline. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur sintesis dan pertanyaan terbuka buku ini diringkas oleh pakem kelompok berikut: Phong menaungi per piksel; Gouraud per verteks. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi sintesis dan pertanyaan terbuka buku ini pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus sintesis dari awal sampai akhir: rumusan soal, penerapan pakem Lumen Unreal Engine 5 mendekati iluminasi global pada sintesis dan pertanyaan terbuka buku ini, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data sintesis yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang sintesis dan pertanyaan terbuka buku ini dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini sintesis dan pertanyaan terbuka: grafika 3D: Vertex, Matrix, dan Pipeline dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pengertian sintesis dan pertanyaan terbuka buku ini dan kedudukannya dalam bab ini") dan subbab berikutnya ("Batas keabsahan dan kegagalan model sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian sintesis dan pertanyaan terbuka buku ini dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, sintesis dan pertanyaan terbuka buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model sintesis dan pertanyaan terbuka buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Grafika, Antarmuka, dan Multimedia ditopang oleh pakem anggaran 16,7 milidetik per bingkai untuk 60 fps; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil sintesis dan pertanyaan terbuka buku ini sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>C. Batas keabsahan dan kegagalan model sintesis dan pertanyaan terbuka buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: grafika 3D: Vertex, Matrix, dan Pipeline. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok sintesis tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam sintesis dan pertanyaan terbuka: grafika 3D: Vertex, Matrix, dan Pipeline</li>
    <li>Pokok kegagalan model sintesis pada subbab ini</li>
    <li>Pokok pertanyaan terbuka buku ini pada subbab ini</li>
    <li>Kerangka: pipeline hibrida meraster visibilitas utama, meray efek pilihan; kerangka kerja terkait: anggaran 16,7 milidetik per bingkai untuk 60 fps</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah sintesis dan pertanyaan terbuka buku ini, dibaca persis dalam pakem kelompok Grafika Komputer dan Rendering: pipeline hibrida meraster visibilitas utama, meray efek pilihan. Pembaca dikenalkan pada kosakata pokoknya — sintesis; pertanyaan terbuka buku ini — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di sintesis dan pertanyaan terbuka: grafika 3D: Vertex, Matrix, dan Pipeline, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: rendering tertunda memisahkan geometri dan pencahayaan (G-buffer). Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks sintesis dan pertanyaan terbuka buku ini.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada sintesis dan pertanyaan terbuka buku ini, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang sintesis dan pertanyaan terbuka: grafika 3D: Vertex, Matrix, dan Pipeline yang memuat sintesis: diketahui dan ditanyakan ditulis lebih dulu, pakem RT Cores Turing 2018 mempercepat ray tracing diterapkan pada sintesis dan pertanyaan terbuka buku ini baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada sintesis diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada sintesis dan pertanyaan terbuka buku ini, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam sintesis dan pertanyaan terbuka: grafika 3D: Vertex, Matrix, dan Pipeline. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung sintesis dan pertanyaan terbuka buku ini") dan subbab berikutnya ("Pertanyaan terbuka terkait sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung sintesis dan pertanyaan terbuka buku ini" sebagai bekal masuk; tanpa bekal itu, sintesis dan pertanyaan terbuka buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait sintesis dan pertanyaan terbuka buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Grafika, Antarmuka, dan Multimedia, pokok ini bertumpu pada pakem Phong menaungi per piksel; Gouraud per verteks dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>D. Pertanyaan terbuka terkait sintesis dan pertanyaan terbuka buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: grafika 3D: Vertex, Matrix, dan Pipeline. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil sintesis dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait sintesis dalam sintesis dan pertanyaan terbuka: grafika 3D: Vertex, Matrix, dan Pipeline</li>
    <li>Pokok pertanyaan terbuka buku ini pada subbab ini</li>
    <li>Kerangka: rendering tertunda memisahkan geometri dan pencahayaan (G-buffer); kerangka kerja terkait: Phong menaungi per piksel; Gouraud per verteks</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: sintesis dan pertanyaan terbuka buku ini dipahami mengikuti pakem kelompok Grafika Komputer dan Rendering — pipeline hibrida meraster visibilitas utama, meray efek pilihan. Pembaca dikenalkan pada kosakata pokoknya — sintesis; pertanyaan terbuka buku ini — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di sintesis dan pertanyaan terbuka: grafika 3D: Vertex, Matrix, dan Pipeline, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada sintesis dan pertanyaan terbuka buku ini bertumpu pada pakem kelompok ini: Phong menaungi per piksel; Gouraud per verteks. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal sintesis dan pertanyaan terbuka buku ini dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi sintesis dan pertanyaan terbuka: grafika 3D: Vertex, Matrix, dan Pipeline diambil kasus yang memuat sintesis, lalu sintesis dan pertanyaan terbuka buku ini dikerjakan mengikuti pakem rendering tertunda memisahkan geometri dan pencahayaan (G-buffer) sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data sintesis dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga sintesis dan pertanyaan terbuka buku ini harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam sintesis dan pertanyaan terbuka: grafika 3D: Vertex, Matrix, dan Pipeline. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model sintesis dan pertanyaan terbuka buku ini") dan subbab berikutnya ("Sejarah singkat pemahaman tentang sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model sintesis dan pertanyaan terbuka buku ini" sebagai bekal masuk; tanpa bekal itu, sintesis dan pertanyaan terbuka buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang sintesis dan pertanyaan terbuka buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Grafika, Antarmuka, dan Multimedia, subbab ini menempati simpul yang menghubungkan sintesis dan pertanyaan terbuka: grafika 3D: Vertex, Matrix, dan Pipeline dengan pakem anggaran 16,7 milidetik per bingkai untuk 60 fps; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>E. Sejarah singkat pemahaman tentang sintesis dan pertanyaan terbuka buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: grafika 3D: Vertex, Matrix, dan Pipeline. Pada akhir subbab, pembaca sanggup membedakan sintesis dari pertanyaan terbuka buku ini dan memilih pendekatan yang tepat untuk masing-masing di dalam sintesis dan pertanyaan terbuka: grafika 3D: Vertex, Matrix, dan Pipeline.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang sintesis dalam sintesis dan pertanyaan terbuka: grafika 3D: Vertex, Matrix, dan Pipeline</li>
    <li>Pokok pertanyaan terbuka buku ini pada subbab ini</li>
    <li>Kerangka: anggaran 16,7 milidetik per bingkai untuk 60 fps; dimensi hitung terkait: Phong menaungi per piksel; Gouraud per verteks</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: sintesis dan pertanyaan terbuka buku ini dipahami mengikuti pakem kelompok Grafika Komputer dan Rendering — pipeline hibrida meraster visibilitas utama, meray efek pilihan. Pembaca dikenalkan pada kosakata pokoknya — sintesis; pertanyaan terbuka buku ini — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di sintesis dan pertanyaan terbuka: grafika 3D: Vertex, Matrix, dan Pipeline, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada sintesis dan pertanyaan terbuka buku ini bertumpu pada pakem kelompok ini: Lumen Unreal Engine 5 mendekati iluminasi global. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal sintesis dan pertanyaan terbuka buku ini dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi sintesis dan pertanyaan terbuka: grafika 3D: Vertex, Matrix, dan Pipeline diambil kasus yang memuat sintesis, lalu sintesis dan pertanyaan terbuka buku ini dikerjakan mengikuti pakem rendering tertunda memisahkan geometri dan pencahayaan (G-buffer) sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data sintesis dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga sintesis dan pertanyaan terbuka buku ini harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini sintesis dan pertanyaan terbuka: grafika 3D: Vertex, Matrix, dan Pipeline dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait sintesis dan pertanyaan terbuka buku ini") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait sintesis dan pertanyaan terbuka buku ini" sebagai bekal masuk; tanpa bekal itu, sintesis dan pertanyaan terbuka buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan sintesis dan pertanyaan terbuka buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Grafika, Antarmuka, dan Multimedia, subbab ini menempati simpul yang menghubungkan sintesis dan pertanyaan terbuka: grafika 3D: Vertex, Matrix, dan Pipeline dengan pakem RT Cores Turing 2018 mempercepat ray tracing; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>F. Teknik pengukuran yang terkait dengan sintesis dan pertanyaan terbuka buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: grafika 3D: Vertex, Matrix, dan Pipeline. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil sintesis dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan sintesis dalam sintesis dan pertanyaan terbuka: grafika 3D: Vertex, Matrix, dan Pipeline</li>
    <li>Pokok pertanyaan terbuka buku ini pada subbab ini</li>
    <li>Kerangka: anggaran 16,7 milidetik per bingkai untuk 60 fps; kerangka kerja terkait: RT Cores Turing 2018 mempercepat ray tracing</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti sintesis dan pertanyaan terbuka buku ini sebagaimana dirumuskan pakem kelompok Grafika Komputer dan Rendering: pipeline hibrida meraster visibilitas utama, meray efek pilihan. Pembaca dikenalkan pada kosakata pokoknya — sintesis; pertanyaan terbuka buku ini — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di sintesis dan pertanyaan terbuka: grafika 3D: Vertex, Matrix, dan Pipeline, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur sintesis dan pertanyaan terbuka buku ini diringkas oleh pakem kelompok berikut: Phong menaungi per piksel; Gouraud per verteks. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi sintesis dan pertanyaan terbuka buku ini pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus sintesis dari awal sampai akhir: rumusan soal, penerapan pakem RT Cores Turing 2018 mempercepat ray tracing pada sintesis dan pertanyaan terbuka buku ini, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data sintesis yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang sintesis dan pertanyaan terbuka buku ini dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam sintesis dan pertanyaan terbuka: grafika 3D: Vertex, Matrix, dan Pipeline. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang sintesis dan pertanyaan terbuka buku ini") dan subbab berikutnya ("Sintesis sementara mengenai sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang sintesis dan pertanyaan terbuka buku ini" sebagai bekal masuk; tanpa bekal itu, sintesis dan pertanyaan terbuka buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai sintesis dan pertanyaan terbuka buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Grafika, Antarmuka, dan Multimedia ditopang oleh pakem Lumen Unreal Engine 5 mendekati iluminasi global; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil sintesis dan pertanyaan terbuka buku ini sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada sintesis dan pertanyaan terbuka buku ini rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam sintesis dan pertanyaan terbuka: grafika 3D: Vertex, Matrix, dan Pipeline. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem Phong menaungi per piksel; Gouraud per verteks, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>G. Sintesis sementara mengenai sintesis dan pertanyaan terbuka buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: grafika 3D: Vertex, Matrix, dan Pipeline. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil sintesis dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai sintesis dalam sintesis dan pertanyaan terbuka: grafika 3D: Vertex, Matrix, dan Pipeline</li>
    <li>Pokok pertanyaan terbuka buku ini pada subbab ini</li>
    <li>Kerangka: pipeline hibrida meraster visibilitas utama, meray efek pilihan; kerangka kerja terkait: Lumen Unreal Engine 5 mendekati iluminasi global</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: sintesis dan pertanyaan terbuka buku ini dipahami mengikuti pakem kelompok Grafika Komputer dan Rendering — pipeline hibrida meraster visibilitas utama, meray efek pilihan. Pembaca dikenalkan pada kosakata pokoknya — sintesis; pertanyaan terbuka buku ini — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di sintesis dan pertanyaan terbuka: grafika 3D: Vertex, Matrix, dan Pipeline, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada sintesis dan pertanyaan terbuka buku ini bertumpu pada pakem kelompok ini: RT Cores Turing 2018 mempercepat ray tracing. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal sintesis dan pertanyaan terbuka buku ini dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi sintesis dan pertanyaan terbuka: grafika 3D: Vertex, Matrix, dan Pipeline diambil kasus yang memuat sintesis, lalu sintesis dan pertanyaan terbuka buku ini dikerjakan mengikuti pakem Phong menaungi per piksel; Gouraud per verteks sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data sintesis dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga sintesis dan pertanyaan terbuka buku ini harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini sintesis dan pertanyaan terbuka: grafika 3D: Vertex, Matrix, dan Pipeline dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan sintesis dan pertanyaan terbuka buku ini" sebagai bekal masuk; tanpa bekal itu, sintesis dan pertanyaan terbuka buku ini kehilangan titik berangkatnya. Sebagai subbab penutup, pokok ini menjadi bekal akhir buku dan jembatan ke buku lain dalam kelompok Grafika Komputer dan Rendering. Dalam susunan cabang Grafika, Antarmuka, dan Multimedia, subbab ini menempati simpul yang menghubungkan sintesis dan pertanyaan terbuka: grafika 3D: Vertex, Matrix, dan Pipeline dengan pakem Lumen Unreal Engine 5 mendekati iluminasi global; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>
