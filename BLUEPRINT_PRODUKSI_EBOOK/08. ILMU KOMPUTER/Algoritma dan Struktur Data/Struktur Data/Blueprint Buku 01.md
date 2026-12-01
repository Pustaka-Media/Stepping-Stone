<h1>Array, Linked List, dan Deque</h1>

<h2>Daftar Bab Buku 01</h2>

<p><strong>Batas Cakupan:</strong> Array (statik, dinamis); singly/doubly/circular linked list; deque; aplikasi (buffer, antrean). TIDAK membahas tree dan graph (dibahas di Buku 04; dibahas di Buku 11, rumpun Desain dan Analisis Algoritma (Graph Algorithms: BFS, DFS, dan Dijkstra))</p>

<details>
<summary><h2>Bab 1: Peta dan kedudukan bahasan: array, Linked List, dan Deque</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Array, Linked List, dan Deque" (Bidang Ilmu Komputer, cabang Algoritma dan Struktur Data, kelompok Struktur Data). Isi bab bergerak melalui besaran penentu dan hubungan dasar peta dan kedudukan bahasan buku ini; Mekanisme peta dan kedudukan bahasan buku ini langkah demi langkah; Batas keabsahan dan kegagalan model peta dan kedudukan bahasan buku ini; Pertanyaan terbuka terkait peta dan kedudukan bahasan buku ini. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan peta dan kedudukan bahasan: array, Linked List, dan Deque sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar peta dan kedudukan bahasan buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: array, Linked List, dan Deque. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok peta tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam peta dan kedudukan bahasan: array, Linked List, dan Deque</li>
    <li>Pokok hubungan dasar peta pada subbab ini</li>
    <li>Pokok kedudukan bahasan buku ini pada subbab ini</li>
    <li>Kerangka: trie mengakses kata dalam O(L) panjang kata; dimensi hitung terkait: tabel hash rata-rata O(1), bergantung fungsi hash</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: peta dan kedudukan bahasan buku ini dipahami mengikuti pakem kelompok Struktur Data — tabel hash rata-rata O(1), bergantung fungsi hash. Istilah penyusunnya — peta; kedudukan bahasan buku ini — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam peta dan kedudukan bahasan: array, Linked List, dan Deque. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada peta dan kedudukan bahasan buku ini bertumpu pada pakem kelompok ini: union-find dengan kompresi jalur hampir konstan. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal peta dan kedudukan bahasan buku ini dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi peta dan kedudukan bahasan: array, Linked List, dan Deque diambil kasus yang memuat peta, lalu peta dan kedudukan bahasan buku ini dikerjakan mengikuti pakem BST seimbang menjamin operasi O(log n) sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data peta dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga peta dan kedudukan bahasan buku ini harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam peta dan kedudukan bahasan: array, Linked List, dan Deque. Ruang subbab berikutnya ("Mekanisme peta dan kedudukan bahasan buku ini langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, peta dan kedudukan bahasan buku ini meletakkan bekal bagi seluruh rangkaian peta dan kedudukan bahasan: array, Linked List, dan Deque. Ke depan, hasilnya diteruskan ke "Mekanisme peta dan kedudukan bahasan buku ini langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Algoritma dan Struktur Data, subbab ini menempati simpul yang menghubungkan peta dan kedudukan bahasan: array, Linked List, dan Deque dengan pakem heap: intip O(1), sisip dan hapus O(log n); menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada peta dan kedudukan bahasan buku ini, kekeliruan khas pembaca adalah tertukar antara peta dan kedudukan bahasan buku ini, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>B. Mekanisme peta dan kedudukan bahasan buku ini langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: array, Linked List, dan Deque. Pada akhir subbab, pembaca sanggup membedakan peta dari kedudukan bahasan buku ini dan memilih pendekatan yang tepat untuk masing-masing di dalam peta dan kedudukan bahasan: array, Linked List, dan Deque.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme peta dalam peta dan kedudukan bahasan: array, Linked List, dan Deque</li>
    <li>Pokok kedudukan bahasan buku ini langkah demi langkah pada subbab ini</li>
    <li>Kerangka: BST seimbang menjamin operasi O(log n); dimensi hitung terkait: trie mengakses kata dalam O(L) panjang kata</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti peta dan kedudukan bahasan buku ini sebagaimana dirumuskan pakem kelompok Struktur Data: heap: intip O(1), sisip dan hapus O(log n). Unsur istilah yang menyusunnya (peta; kedudukan bahasan buku ini) diurai lebih dulu, sebab kekeliruan pada peta dan kedudukan bahasan: array, Linked List, dan Deque umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur peta dan kedudukan bahasan buku ini diringkas oleh pakem kelompok berikut: tabel hash rata-rata O(1), bergantung fungsi hash. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi peta dan kedudukan bahasan buku ini pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus peta dari awal sampai akhir: rumusan soal, penerapan pakem union-find dengan kompresi jalur hampir konstan pada peta dan kedudukan bahasan buku ini, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data peta yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang peta dan kedudukan bahasan buku ini dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini peta dan kedudukan bahasan: array, Linked List, dan Deque dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar peta dan kedudukan bahasan buku ini") dan subbab berikutnya ("Batas keabsahan dan kegagalan model peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar peta dan kedudukan bahasan buku ini" sebagai bekal masuk; tanpa bekal itu, peta dan kedudukan bahasan buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model peta dan kedudukan bahasan buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Algoritma dan Struktur Data ditopang oleh pakem trie mengakses kata dalam O(L) panjang kata; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil peta dan kedudukan bahasan buku ini sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada peta dan kedudukan bahasan buku ini rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam peta dan kedudukan bahasan: array, Linked List, dan Deque. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem tabel hash rata-rata O(1), bergantung fungsi hash, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>C. Batas keabsahan dan kegagalan model peta dan kedudukan bahasan buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: array, Linked List, dan Deque. Pada akhir subbab, pembaca sanggup membedakan peta dari kedudukan bahasan buku ini dan memilih pendekatan yang tepat untuk masing-masing di dalam peta dan kedudukan bahasan: array, Linked List, dan Deque.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam peta dan kedudukan bahasan: array, Linked List, dan Deque</li>
    <li>Pokok kegagalan model peta pada subbab ini</li>
    <li>Pokok kedudukan bahasan buku ini pada subbab ini</li>
    <li>Kerangka: heap: intip O(1), sisip dan hapus O(log n); dimensi hitung terkait: union-find dengan kompresi jalur hampir konstan</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah peta dan kedudukan bahasan buku ini, dibaca persis dalam pakem kelompok Struktur Data: tabel hash rata-rata O(1), bergantung fungsi hash. Unsur istilah yang menyusunnya (peta; kedudukan bahasan buku ini) diurai lebih dulu, sebab kekeliruan pada peta dan kedudukan bahasan: array, Linked List, dan Deque umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: stack LIFO: push dan pop O(1) di ujung sama. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks peta dan kedudukan bahasan buku ini.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada peta dan kedudukan bahasan buku ini, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang peta dan kedudukan bahasan: array, Linked List, dan Deque yang memuat peta: diketahui dan ditanyakan ditulis lebih dulu, pakem union-find dengan kompresi jalur hampir konstan diterapkan pada peta dan kedudukan bahasan buku ini baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada peta diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada peta dan kedudukan bahasan buku ini, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam peta dan kedudukan bahasan: array, Linked List, dan Deque. Ruang subbab sebelumnya ("Mekanisme peta dan kedudukan bahasan buku ini langkah demi langkah") dan subbab berikutnya ("Pertanyaan terbuka terkait peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme peta dan kedudukan bahasan buku ini langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, peta dan kedudukan bahasan buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait peta dan kedudukan bahasan buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Algoritma dan Struktur Data, pokok ini bertumpu pada pakem BST seimbang menjamin operasi O(log n) dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>D. Pertanyaan terbuka terkait peta dan kedudukan bahasan buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: array, Linked List, dan Deque. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok peta tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait peta dalam peta dan kedudukan bahasan: array, Linked List, dan Deque</li>
    <li>Pokok kedudukan bahasan buku ini pada subbab ini</li>
    <li>Kerangka: heap: intip O(1), sisip dan hapus O(log n); kerangka kerja terkait: BST seimbang menjamin operasi O(log n)</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah peta dan kedudukan bahasan buku ini, dibaca persis dalam pakem kelompok Struktur Data: tabel hash rata-rata O(1), bergantung fungsi hash. Pembaca dikenalkan pada kosakata pokoknya — peta; kedudukan bahasan buku ini — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di peta dan kedudukan bahasan: array, Linked List, dan Deque, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: heap: intip O(1), sisip dan hapus O(log n). Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks peta dan kedudukan bahasan buku ini.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada peta dan kedudukan bahasan buku ini, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang peta dan kedudukan bahasan: array, Linked List, dan Deque yang memuat peta: diketahui dan ditanyakan ditulis lebih dulu, pakem stack LIFO: push dan pop O(1) di ujung sama diterapkan pada peta dan kedudukan bahasan buku ini baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada peta diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada peta dan kedudukan bahasan buku ini, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini peta dan kedudukan bahasan: array, Linked List, dan Deque dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model peta dan kedudukan bahasan buku ini") dan subbab berikutnya ("Sejarah singkat pemahaman tentang peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model peta dan kedudukan bahasan buku ini" sebagai bekal masuk; tanpa bekal itu, peta dan kedudukan bahasan buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang peta dan kedudukan bahasan buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Algoritma dan Struktur Data, pokok ini bertumpu pada pakem BST seimbang menjamin operasi O(log n) dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>E. Sejarah singkat pemahaman tentang peta dan kedudukan bahasan buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: array, Linked List, dan Deque. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok peta tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang peta dalam peta dan kedudukan bahasan: array, Linked List, dan Deque</li>
    <li>Pokok kedudukan bahasan buku ini pada subbab ini</li>
    <li>Kerangka: tabel hash rata-rata O(1), bergantung fungsi hash; kerangka kerja terkait: trie mengakses kata dalam O(L) panjang kata</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah peta dan kedudukan bahasan buku ini, dibaca persis dalam pakem kelompok Struktur Data: BST seimbang menjamin operasi O(log n). Istilah penyusunnya — peta; kedudukan bahasan buku ini — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam peta dan kedudukan bahasan: array, Linked List, dan Deque. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: tabel hash rata-rata O(1), bergantung fungsi hash. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks peta dan kedudukan bahasan buku ini.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada peta dan kedudukan bahasan buku ini, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang peta dan kedudukan bahasan: array, Linked List, dan Deque yang memuat peta: diketahui dan ditanyakan ditulis lebih dulu, pakem union-find dengan kompresi jalur hampir konstan diterapkan pada peta dan kedudukan bahasan buku ini baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada peta diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada peta dan kedudukan bahasan buku ini, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini peta dan kedudukan bahasan: array, Linked List, dan Deque dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait peta dan kedudukan bahasan buku ini") dan subbab berikutnya ("Sintesis sementara mengenai peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait peta dan kedudukan bahasan buku ini" sebagai bekal masuk; tanpa bekal itu, peta dan kedudukan bahasan buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai peta dan kedudukan bahasan buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Algoritma dan Struktur Data, pokok ini bertumpu pada pakem heap: intip O(1), sisip dan hapus O(log n) dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>F. Sintesis sementara mengenai peta dan kedudukan bahasan buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: array, Linked List, dan Deque. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil peta dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai peta dalam peta dan kedudukan bahasan: array, Linked List, dan Deque</li>
    <li>Pokok kedudukan bahasan buku ini pada subbab ini</li>
    <li>Kerangka: heap: intip O(1), sisip dan hapus O(log n); kerangka kerja terkait: BST seimbang menjamin operasi O(log n)</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti peta dan kedudukan bahasan buku ini sebagaimana dirumuskan pakem kelompok Struktur Data: tabel hash rata-rata O(1), bergantung fungsi hash. Unsur istilah yang menyusunnya (peta; kedudukan bahasan buku ini) diurai lebih dulu, sebab kekeliruan pada peta dan kedudukan bahasan: array, Linked List, dan Deque umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur peta dan kedudukan bahasan buku ini diringkas oleh pakem kelompok berikut: heap: intip O(1), sisip dan hapus O(log n). Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi peta dan kedudukan bahasan buku ini pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus peta dari awal sampai akhir: rumusan soal, penerapan pakem stack LIFO: push dan pop O(1) di ujung sama pada peta dan kedudukan bahasan buku ini, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data peta yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang peta dan kedudukan bahasan buku ini dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam peta dan kedudukan bahasan: array, Linked List, dan Deque. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang peta dan kedudukan bahasan buku ini" sebagai bekal masuk; tanpa bekal itu, peta dan kedudukan bahasan buku ini kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal peta dan kedudukan bahasan: array, Linked List, dan Deque untuk dipakai pada bab berikutnya, "Mekanisme di balik aplikasi (buffer, antrean)". Kedudukan subbab ini pada cabang Algoritma dan Struktur Data ditopang oleh pakem BST seimbang menjamin operasi O(log n); dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil peta dan kedudukan bahasan buku ini sebagai bahan mentahnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 2: Mekanisme di balik aplikasi (buffer, antrean)</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Array, Linked List, dan Deque" (Bidang Ilmu Komputer, cabang Algoritma dan Struktur Data, kelompok Struktur Data). Isi bab bergerak melalui besaran penentu dan hubungan dasar aplikasi (buffer, antrean); Bukti, data, dan contoh pendukung aplikasi (buffer, antrean); Batas keabsahan dan kegagalan model aplikasi (buffer, antrean); Salah tafsir yang lazim mengenai aplikasi (buffer, antrean). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan mekanisme di balik aplikasi (buffer, antrean) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar aplikasi (buffer, antrean)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (buffer, antrean) secara tepat dalam rangkaian mekanisme di balik aplikasi (buffer, antrean). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai aplikasi (buffer — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam mekanisme di balik aplikasi (buffer, antrean)</li>
    <li>Pokok hubungan dasar aplikasi (buffer pada subbab ini</li>
    <li>Pokok antrean) pada subbab ini</li>
    <li>Kerangka: trie mengakses kata dalam O(L) panjang kata; dimensi hitung terkait: union-find dengan kompresi jalur hampir konstan</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aplikasi (buffer, antrean) sebagaimana dirumuskan pakem kelompok Struktur Data: heap: intip O(1), sisip dan hapus O(log n). Pembaca dikenalkan pada kosakata pokoknya — aplikasi (buffer; antrean) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di mekanisme di balik aplikasi (buffer, antrean), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aplikasi (buffer, antrean) diringkas oleh pakem kelompok berikut: union-find dengan kompresi jalur hampir konstan. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aplikasi (buffer, antrean) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aplikasi (buffer dari awal sampai akhir: rumusan soal, penerapan pakem trie mengakses kata dalam O(L) panjang kata pada aplikasi (buffer, antrean), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aplikasi (buffer yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aplikasi (buffer, antrean) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini mekanisme di balik aplikasi (buffer, antrean) dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung aplikasi (buffer, antrean)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, aplikasi (buffer, antrean) meletakkan bekal bagi seluruh rangkaian mekanisme di balik aplikasi (buffer, antrean). Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung aplikasi (buffer, antrean)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Algoritma dan Struktur Data ditopang oleh pakem stack LIFO: push dan pop O(1) di ujung sama; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aplikasi (buffer, antrean) sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada aplikasi (buffer, antrean) rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam mekanisme di balik aplikasi (buffer, antrean). Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem union-find dengan kompresi jalur hampir konstan, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung aplikasi (buffer, antrean)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (buffer, antrean) secara tepat dalam rangkaian mekanisme di balik aplikasi (buffer, antrean). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok aplikasi (buffer tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam mekanisme di balik aplikasi (buffer, antrean)</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung aplikasi (buffer pada subbab ini</li>
    <li>Kerangka: union-find dengan kompresi jalur hampir konstan; dimensi hitung terkait: stack LIFO: push dan pop O(1) di ujung sama</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aplikasi (buffer, antrean) sebagaimana dirumuskan pakem kelompok Struktur Data: stack LIFO: push dan pop O(1) di ujung sama. Pembaca dikenalkan pada kosakata pokoknya — aplikasi (buffer; antrean) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di mekanisme di balik aplikasi (buffer, antrean), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aplikasi (buffer, antrean) diringkas oleh pakem kelompok berikut: BST seimbang menjamin operasi O(log n). Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aplikasi (buffer, antrean) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aplikasi (buffer dari awal sampai akhir: rumusan soal, penerapan pakem tabel hash rata-rata O(1), bergantung fungsi hash pada aplikasi (buffer, antrean), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aplikasi (buffer yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aplikasi (buffer, antrean) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam mekanisme di balik aplikasi (buffer, antrean). Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar aplikasi (buffer, antrean)") dan subbab berikutnya ("Batas keabsahan dan kegagalan model aplikasi (buffer, antrean)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar aplikasi (buffer, antrean)" sebagai bekal masuk; tanpa bekal itu, aplikasi (buffer, antrean) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model aplikasi (buffer, antrean)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Algoritma dan Struktur Data ditopang oleh pakem trie mengakses kata dalam O(L) panjang kata; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aplikasi (buffer, antrean) sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>C. Batas keabsahan dan kegagalan model aplikasi (buffer, antrean)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (buffer, antrean) secara tepat dalam rangkaian mekanisme di balik aplikasi (buffer, antrean). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil aplikasi (buffer dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam mekanisme di balik aplikasi (buffer, antrean)</li>
    <li>Pokok kegagalan model aplikasi (buffer pada subbab ini</li>
    <li>Pokok antrean) pada subbab ini</li>
    <li>Kerangka: heap: intip O(1), sisip dan hapus O(log n); dimensi hitung terkait: tabel hash rata-rata O(1), bergantung fungsi hash</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi (buffer, antrean), dibaca persis dalam pakem kelompok Struktur Data: union-find dengan kompresi jalur hampir konstan. Pembaca dikenalkan pada kosakata pokoknya — aplikasi (buffer; antrean) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di mekanisme di balik aplikasi (buffer, antrean), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: trie mengakses kata dalam O(L) panjang kata. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi (buffer, antrean).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi (buffer, antrean), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang mekanisme di balik aplikasi (buffer, antrean) yang memuat aplikasi (buffer: diketahui dan ditanyakan ditulis lebih dulu, pakem tabel hash rata-rata O(1), bergantung fungsi hash diterapkan pada aplikasi (buffer, antrean) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi (buffer diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi (buffer, antrean), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam mekanisme di balik aplikasi (buffer, antrean). Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung aplikasi (buffer, antrean)") dan subbab berikutnya ("Salah tafsir yang lazim mengenai aplikasi (buffer, antrean)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung aplikasi (buffer, antrean)" sebagai bekal masuk; tanpa bekal itu, aplikasi (buffer, antrean) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai aplikasi (buffer, antrean)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Algoritma dan Struktur Data, pokok ini bertumpu pada pakem BST seimbang menjamin operasi O(log n) dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>D. Salah tafsir yang lazim mengenai aplikasi (buffer, antrean)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (buffer, antrean) secara tepat dalam rangkaian mekanisme di balik aplikasi (buffer, antrean). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok aplikasi (buffer tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai aplikasi (buffer dalam mekanisme di balik aplikasi (buffer, antrean)</li>
    <li>Pokok antrean) pada subbab ini</li>
    <li>Kerangka: tabel hash rata-rata O(1), bergantung fungsi hash; dimensi hitung terkait: heap: intip O(1), sisip dan hapus O(log n)</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi (buffer, antrean), dibaca persis dalam pakem kelompok Struktur Data: heap: intip O(1), sisip dan hapus O(log n). Istilah penyusunnya — aplikasi (buffer; antrean) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam mekanisme di balik aplikasi (buffer, antrean). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: trie mengakses kata dalam O(L) panjang kata. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi (buffer, antrean).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi (buffer, antrean), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang mekanisme di balik aplikasi (buffer, antrean) yang memuat aplikasi (buffer: diketahui dan ditanyakan ditulis lebih dulu, pakem tabel hash rata-rata O(1), bergantung fungsi hash diterapkan pada aplikasi (buffer, antrean) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi (buffer diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi (buffer, antrean), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam mekanisme di balik aplikasi (buffer, antrean). Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model aplikasi (buffer, antrean)") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan aplikasi (buffer, antrean)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model aplikasi (buffer, antrean)" sebagai bekal masuk; tanpa bekal itu, aplikasi (buffer, antrean) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan aplikasi (buffer, antrean)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Algoritma dan Struktur Data, pokok ini bertumpu pada pakem union-find dengan kompresi jalur hampir konstan dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada aplikasi (buffer, antrean) ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (trie mengakses kata dalam O(L) panjang kata); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>E. Teknik pengukuran yang terkait dengan aplikasi (buffer, antrean)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (buffer, antrean) secara tepat dalam rangkaian mekanisme di balik aplikasi (buffer, antrean). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil aplikasi (buffer dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan aplikasi (buffer dalam mekanisme di balik aplikasi (buffer, antrean)</li>
    <li>Pokok antrean) pada subbab ini</li>
    <li>Kerangka: BST seimbang menjamin operasi O(log n); kerangka kerja terkait: trie mengakses kata dalam O(L) panjang kata</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aplikasi (buffer, antrean) sebagaimana dirumuskan pakem kelompok Struktur Data: BST seimbang menjamin operasi O(log n). Pembaca dikenalkan pada kosakata pokoknya — aplikasi (buffer; antrean) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di mekanisme di balik aplikasi (buffer, antrean), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aplikasi (buffer, antrean) diringkas oleh pakem kelompok berikut: heap: intip O(1), sisip dan hapus O(log n). Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aplikasi (buffer, antrean) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aplikasi (buffer dari awal sampai akhir: rumusan soal, penerapan pakem union-find dengan kompresi jalur hampir konstan pada aplikasi (buffer, antrean), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aplikasi (buffer yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aplikasi (buffer, antrean) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam mekanisme di balik aplikasi (buffer, antrean). Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai aplikasi (buffer, antrean)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai aplikasi (buffer, antrean)" sebagai bekal masuk; tanpa bekal itu, aplikasi (buffer, antrean) kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal mekanisme di balik aplikasi (buffer, antrean) untuk dipakai pada bab berikutnya, "Perbandingan pendekatan dalam memahami aplikasi (buffer, antrean)". Kedudukan subbab ini pada cabang Algoritma dan Struktur Data ditopang oleh pakem stack LIFO: push dan pop O(1) di ujung sama; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aplikasi (buffer, antrean) sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada aplikasi (buffer, antrean) rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam mekanisme di balik aplikasi (buffer, antrean). Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem heap: intip O(1), sisip dan hapus O(log n), dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

</details>

<details>
<summary><h2>Bab 3: Perbandingan pendekatan dalam memahami aplikasi (buffer, antrean)</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Array, Linked List, dan Deque" (Bidang Ilmu Komputer, cabang Algoritma dan Struktur Data, kelompok Struktur Data). Isi bab bergerak melalui besaran penentu dan hubungan dasar aplikasi (buffer, antrean); Bukti, data, dan contoh pendukung aplikasi (buffer, antrean); Batas keabsahan dan kegagalan model aplikasi (buffer, antrean); Salah tafsir yang lazim mengenai aplikasi (buffer, antrean). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan perbandingan pendekatan dalam memahami aplikasi (buffer, antrean) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar aplikasi (buffer, antrean)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (buffer, antrean) secara tepat dalam rangkaian perbandingan pendekatan dalam memahami aplikasi (buffer, antrean). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok aplikasi (buffer tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam perbandingan pendekatan dalam memahami aplikasi (buffer, antrean)</li>
    <li>Pokok hubungan dasar aplikasi (buffer pada subbab ini</li>
    <li>Pokok antrean) pada subbab ini</li>
    <li>Kerangka: BST seimbang menjamin operasi O(log n); kerangka kerja terkait: union-find dengan kompresi jalur hampir konstan</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi (buffer, antrean) dipahami mengikuti pakem kelompok Struktur Data — BST seimbang menjamin operasi O(log n). Istilah penyusunnya — aplikasi (buffer; antrean) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam perbandingan pendekatan dalam memahami aplikasi (buffer, antrean). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi (buffer, antrean) bertumpu pada pakem kelompok ini: stack LIFO: push dan pop O(1) di ujung sama. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi (buffer, antrean) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi perbandingan pendekatan dalam memahami aplikasi (buffer, antrean) diambil kasus yang memuat aplikasi (buffer, lalu aplikasi (buffer, antrean) dikerjakan mengikuti pakem union-find dengan kompresi jalur hampir konstan sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi (buffer dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi (buffer, antrean) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam perbandingan pendekatan dalam memahami aplikasi (buffer, antrean). Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung aplikasi (buffer, antrean)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, aplikasi (buffer, antrean) meletakkan bekal bagi seluruh rangkaian perbandingan pendekatan dalam memahami aplikasi (buffer, antrean). Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung aplikasi (buffer, antrean)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Algoritma dan Struktur Data, subbab ini menempati simpul yang menghubungkan perbandingan pendekatan dalam memahami aplikasi (buffer, antrean) dengan pakem tabel hash rata-rata O(1), bergantung fungsi hash; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada aplikasi (buffer, antrean), kekeliruan khas pembaca adalah tertukar antara aplikasi (buffer dan antrean), serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung aplikasi (buffer, antrean)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (buffer, antrean) secara tepat dalam rangkaian perbandingan pendekatan dalam memahami aplikasi (buffer, antrean). Pada akhir subbab, pembaca sanggup membedakan aplikasi (buffer dari antrean) dan memilih pendekatan yang tepat untuk masing-masing di dalam perbandingan pendekatan dalam memahami aplikasi (buffer, antrean).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam perbandingan pendekatan dalam memahami aplikasi (buffer, antrean)</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung aplikasi (buffer pada subbab ini</li>
    <li>Kerangka: tabel hash rata-rata O(1), bergantung fungsi hash; dimensi hitung terkait: heap: intip O(1), sisip dan hapus O(log n)</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi (buffer, antrean) dipahami mengikuti pakem kelompok Struktur Data — tabel hash rata-rata O(1), bergantung fungsi hash. Unsur istilah yang menyusunnya (aplikasi (buffer; antrean)) diurai lebih dulu, sebab kekeliruan pada perbandingan pendekatan dalam memahami aplikasi (buffer, antrean) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi (buffer, antrean) bertumpu pada pakem kelompok ini: stack LIFO: push dan pop O(1) di ujung sama. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi (buffer, antrean) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi perbandingan pendekatan dalam memahami aplikasi (buffer, antrean) diambil kasus yang memuat aplikasi (buffer, lalu aplikasi (buffer, antrean) dikerjakan mengikuti pakem BST seimbang menjamin operasi O(log n) sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi (buffer dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi (buffer, antrean) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini perbandingan pendekatan dalam memahami aplikasi (buffer, antrean) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar aplikasi (buffer, antrean)") dan subbab berikutnya ("Batas keabsahan dan kegagalan model aplikasi (buffer, antrean)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar aplikasi (buffer, antrean)" sebagai bekal masuk; tanpa bekal itu, aplikasi (buffer, antrean) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model aplikasi (buffer, antrean)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Algoritma dan Struktur Data, subbab ini menempati simpul yang menghubungkan perbandingan pendekatan dalam memahami aplikasi (buffer, antrean) dengan pakem heap: intip O(1), sisip dan hapus O(log n); menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>C. Batas keabsahan dan kegagalan model aplikasi (buffer, antrean)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (buffer, antrean) secara tepat dalam rangkaian perbandingan pendekatan dalam memahami aplikasi (buffer, antrean). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil aplikasi (buffer dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam perbandingan pendekatan dalam memahami aplikasi (buffer, antrean)</li>
    <li>Pokok kegagalan model aplikasi (buffer pada subbab ini</li>
    <li>Pokok antrean) pada subbab ini</li>
    <li>Kerangka: BST seimbang menjamin operasi O(log n); kerangka kerja terkait: stack LIFO: push dan pop O(1) di ujung sama</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi (buffer, antrean), dibaca persis dalam pakem kelompok Struktur Data: BST seimbang menjamin operasi O(log n). Unsur istilah yang menyusunnya (aplikasi (buffer; antrean)) diurai lebih dulu, sebab kekeliruan pada perbandingan pendekatan dalam memahami aplikasi (buffer, antrean) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: trie mengakses kata dalam O(L) panjang kata. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi (buffer, antrean).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi (buffer, antrean), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang perbandingan pendekatan dalam memahami aplikasi (buffer, antrean) yang memuat aplikasi (buffer: diketahui dan ditanyakan ditulis lebih dulu, pakem tabel hash rata-rata O(1), bergantung fungsi hash diterapkan pada aplikasi (buffer, antrean) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi (buffer diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi (buffer, antrean), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini perbandingan pendekatan dalam memahami aplikasi (buffer, antrean) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung aplikasi (buffer, antrean)") dan subbab berikutnya ("Salah tafsir yang lazim mengenai aplikasi (buffer, antrean)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung aplikasi (buffer, antrean)" sebagai bekal masuk; tanpa bekal itu, aplikasi (buffer, antrean) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai aplikasi (buffer, antrean)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Algoritma dan Struktur Data, pokok ini bertumpu pada pakem heap: intip O(1), sisip dan hapus O(log n) dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>D. Salah tafsir yang lazim mengenai aplikasi (buffer, antrean)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (buffer, antrean) secara tepat dalam rangkaian perbandingan pendekatan dalam memahami aplikasi (buffer, antrean). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil aplikasi (buffer dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai aplikasi (buffer dalam perbandingan pendekatan dalam memahami aplikasi (buffer, antrean)</li>
    <li>Pokok antrean) pada subbab ini</li>
    <li>Kerangka: BST seimbang menjamin operasi O(log n); dimensi hitung terkait: stack LIFO: push dan pop O(1) di ujung sama</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi (buffer, antrean), dibaca persis dalam pakem kelompok Struktur Data: tabel hash rata-rata O(1), bergantung fungsi hash. Pembaca dikenalkan pada kosakata pokoknya — aplikasi (buffer; antrean) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di perbandingan pendekatan dalam memahami aplikasi (buffer, antrean), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: stack LIFO: push dan pop O(1) di ujung sama. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi (buffer, antrean).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi (buffer, antrean), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang perbandingan pendekatan dalam memahami aplikasi (buffer, antrean) yang memuat aplikasi (buffer: diketahui dan ditanyakan ditulis lebih dulu, pakem BST seimbang menjamin operasi O(log n) diterapkan pada aplikasi (buffer, antrean) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi (buffer diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi (buffer, antrean), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam perbandingan pendekatan dalam memahami aplikasi (buffer, antrean). Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model aplikasi (buffer, antrean)") dan subbab berikutnya ("Pertanyaan terbuka terkait aplikasi (buffer, antrean)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model aplikasi (buffer, antrean)" sebagai bekal masuk; tanpa bekal itu, aplikasi (buffer, antrean) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait aplikasi (buffer, antrean)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Algoritma dan Struktur Data, pokok ini bertumpu pada pakem heap: intip O(1), sisip dan hapus O(log n) dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada aplikasi (buffer, antrean) ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (stack LIFO: push dan pop O(1) di ujung sama); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>E. Pertanyaan terbuka terkait aplikasi (buffer, antrean)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (buffer, antrean) secara tepat dalam rangkaian perbandingan pendekatan dalam memahami aplikasi (buffer, antrean). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai aplikasi (buffer — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait aplikasi (buffer dalam perbandingan pendekatan dalam memahami aplikasi (buffer, antrean)</li>
    <li>Pokok antrean) pada subbab ini</li>
    <li>Kerangka: tabel hash rata-rata O(1), bergantung fungsi hash; kerangka kerja terkait: BST seimbang menjamin operasi O(log n)</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi (buffer, antrean), dibaca persis dalam pakem kelompok Struktur Data: stack LIFO: push dan pop O(1) di ujung sama. Istilah penyusunnya — aplikasi (buffer; antrean) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam perbandingan pendekatan dalam memahami aplikasi (buffer, antrean). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: heap: intip O(1), sisip dan hapus O(log n). Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi (buffer, antrean).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi (buffer, antrean), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang perbandingan pendekatan dalam memahami aplikasi (buffer, antrean) yang memuat aplikasi (buffer: diketahui dan ditanyakan ditulis lebih dulu, pakem trie mengakses kata dalam O(L) panjang kata diterapkan pada aplikasi (buffer, antrean) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi (buffer diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi (buffer, antrean), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam perbandingan pendekatan dalam memahami aplikasi (buffer, antrean). Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai aplikasi (buffer, antrean)") dan subbab berikutnya ("Sejarah singkat pemahaman tentang aplikasi (buffer, antrean)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai aplikasi (buffer, antrean)" sebagai bekal masuk; tanpa bekal itu, aplikasi (buffer, antrean) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang aplikasi (buffer, antrean)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Algoritma dan Struktur Data, pokok ini bertumpu pada pakem BST seimbang menjamin operasi O(log n) dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>F. Sejarah singkat pemahaman tentang aplikasi (buffer, antrean)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (buffer, antrean) secara tepat dalam rangkaian perbandingan pendekatan dalam memahami aplikasi (buffer, antrean). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok aplikasi (buffer tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang aplikasi (buffer dalam perbandingan pendekatan dalam memahami aplikasi (buffer, antrean)</li>
    <li>Pokok antrean) pada subbab ini</li>
    <li>Kerangka: union-find dengan kompresi jalur hampir konstan; dimensi hitung terkait: BST seimbang menjamin operasi O(log n)</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi (buffer, antrean) dipahami mengikuti pakem kelompok Struktur Data — BST seimbang menjamin operasi O(log n). Pembaca dikenalkan pada kosakata pokoknya — aplikasi (buffer; antrean) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di perbandingan pendekatan dalam memahami aplikasi (buffer, antrean), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi (buffer, antrean) bertumpu pada pakem kelompok ini: tabel hash rata-rata O(1), bergantung fungsi hash. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi (buffer, antrean) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi perbandingan pendekatan dalam memahami aplikasi (buffer, antrean) diambil kasus yang memuat aplikasi (buffer, lalu aplikasi (buffer, antrean) dikerjakan mengikuti pakem union-find dengan kompresi jalur hampir konstan sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi (buffer dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi (buffer, antrean) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam perbandingan pendekatan dalam memahami aplikasi (buffer, antrean). Ruang subbab sebelumnya ("Pertanyaan terbuka terkait aplikasi (buffer, antrean)") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan aplikasi (buffer, antrean)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait aplikasi (buffer, antrean)" sebagai bekal masuk; tanpa bekal itu, aplikasi (buffer, antrean) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan aplikasi (buffer, antrean)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Algoritma dan Struktur Data, subbab ini menempati simpul yang menghubungkan perbandingan pendekatan dalam memahami aplikasi (buffer, antrean) dengan pakem heap: intip O(1), sisip dan hapus O(log n); menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>G. Teknik pengukuran yang terkait dengan aplikasi (buffer, antrean)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (buffer, antrean) secara tepat dalam rangkaian perbandingan pendekatan dalam memahami aplikasi (buffer, antrean). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil aplikasi (buffer dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan aplikasi (buffer dalam perbandingan pendekatan dalam memahami aplikasi (buffer, antrean)</li>
    <li>Pokok antrean) pada subbab ini</li>
    <li>Kerangka: tabel hash rata-rata O(1), bergantung fungsi hash; kerangka kerja terkait: stack LIFO: push dan pop O(1) di ujung sama</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi (buffer, antrean), dibaca persis dalam pakem kelompok Struktur Data: BST seimbang menjamin operasi O(log n). Pembaca dikenalkan pada kosakata pokoknya — aplikasi (buffer; antrean) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di perbandingan pendekatan dalam memahami aplikasi (buffer, antrean), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: tabel hash rata-rata O(1), bergantung fungsi hash. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi (buffer, antrean).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi (buffer, antrean), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang perbandingan pendekatan dalam memahami aplikasi (buffer, antrean) yang memuat aplikasi (buffer: diketahui dan ditanyakan ditulis lebih dulu, pakem heap: intip O(1), sisip dan hapus O(log n) diterapkan pada aplikasi (buffer, antrean) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi (buffer diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi (buffer, antrean), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam perbandingan pendekatan dalam memahami aplikasi (buffer, antrean). Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang aplikasi (buffer, antrean)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang aplikasi (buffer, antrean)" sebagai bekal masuk; tanpa bekal itu, aplikasi (buffer, antrean) kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal perbandingan pendekatan dalam memahami aplikasi (buffer, antrean) untuk dipakai pada bab berikutnya, "Keterkaitan deque dengan bahasan lain di buku ini". Pada peta cabang Algoritma dan Struktur Data, pokok ini bertumpu pada pakem trie mengakses kata dalam O(L) panjang kata dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada aplikasi (buffer, antrean) ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (tabel hash rata-rata O(1), bergantung fungsi hash); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

</details>

<details>
<summary><h2>Bab 4: Keterkaitan deque dengan bahasan lain di buku ini</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Array, Linked List, dan Deque" (Bidang Ilmu Komputer, cabang Algoritma dan Struktur Data, kelompok Struktur Data). Isi bab bergerak melalui besaran penentu dan hubungan dasar deque; Bukti, data, dan contoh pendukung deque; Penerapan deque pada kasus nyata; Batas keabsahan dan kegagalan model deque. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan keterkaitan deque dengan bahasan lain di buku ini sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar deque</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan deque secara tepat dalam rangkaian keterkaitan deque dengan bahasan lain di buku ini. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai deque — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam keterkaitan deque dengan bahasan lain di buku ini</li>
    <li>Pokok hubungan dasar deque pada subbab ini</li>
    <li>Kerangka: BST seimbang menjamin operasi O(log n); kerangka kerja terkait: trie mengakses kata dalam O(L) panjang kata</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti deque sebagaimana dirumuskan pakem kelompok Struktur Data: union-find dengan kompresi jalur hampir konstan. Unsur istilah yang menyusunnya (deque) diurai lebih dulu, sebab kekeliruan pada keterkaitan deque dengan bahasan lain di buku ini umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur deque diringkas oleh pakem kelompok berikut: BST seimbang menjamin operasi O(log n). Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi deque pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus deque dari awal sampai akhir: rumusan soal, penerapan pakem trie mengakses kata dalam O(L) panjang kata pada deque, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data deque yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang deque dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam keterkaitan deque dengan bahasan lain di buku ini. Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung deque") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, deque meletakkan bekal bagi seluruh rangkaian keterkaitan deque dengan bahasan lain di buku ini. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung deque", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Algoritma dan Struktur Data ditopang oleh pakem stack LIFO: push dan pop O(1) di ujung sama; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil deque sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada deque rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam keterkaitan deque dengan bahasan lain di buku ini. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem BST seimbang menjamin operasi O(log n), dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung deque</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan deque secara tepat dalam rangkaian keterkaitan deque dengan bahasan lain di buku ini. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok deque tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam keterkaitan deque dengan bahasan lain di buku ini</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung deque pada subbab ini</li>
    <li>Kerangka: trie mengakses kata dalam O(L) panjang kata; kerangka kerja terkait: union-find dengan kompresi jalur hampir konstan</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: deque dipahami mengikuti pakem kelompok Struktur Data — BST seimbang menjamin operasi O(log n). Pembaca dikenalkan pada kosakata pokoknya — deque — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di keterkaitan deque dengan bahasan lain di buku ini, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada deque bertumpu pada pakem kelompok ini: stack LIFO: push dan pop O(1) di ujung sama. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal deque dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi keterkaitan deque dengan bahasan lain di buku ini diambil kasus yang memuat deque, lalu deque dikerjakan mengikuti pakem union-find dengan kompresi jalur hampir konstan sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data deque dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga deque harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini keterkaitan deque dengan bahasan lain di buku ini dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar deque") dan subbab berikutnya ("Penerapan deque pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar deque" sebagai bekal masuk; tanpa bekal itu, deque kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan deque pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Algoritma dan Struktur Data, subbab ini menempati simpul yang menghubungkan keterkaitan deque dengan bahasan lain di buku ini dengan pakem tabel hash rata-rata O(1), bergantung fungsi hash; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>C. Penerapan deque pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan deque secara tepat dalam rangkaian keterkaitan deque dengan bahasan lain di buku ini. Pada akhir subbab, pembaca sanggup membedakan deque dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam keterkaitan deque dengan bahasan lain di buku ini.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan deque pada kasus nyata dalam keterkaitan deque dengan bahasan lain di buku ini</li>
    <li>Kerangka: tabel hash rata-rata O(1), bergantung fungsi hash; kerangka kerja terkait: trie mengakses kata dalam O(L) panjang kata</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti deque sebagaimana dirumuskan pakem kelompok Struktur Data: trie mengakses kata dalam O(L) panjang kata. Pembaca dikenalkan pada kosakata pokoknya — deque — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di keterkaitan deque dengan bahasan lain di buku ini, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur deque diringkas oleh pakem kelompok berikut: union-find dengan kompresi jalur hampir konstan. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi deque pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus deque dari awal sampai akhir: rumusan soal, penerapan pakem heap: intip O(1), sisip dan hapus O(log n) pada deque, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data deque yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang deque dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini keterkaitan deque dengan bahasan lain di buku ini dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung deque") dan subbab berikutnya ("Batas keabsahan dan kegagalan model deque") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung deque" sebagai bekal masuk; tanpa bekal itu, deque kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model deque", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Algoritma dan Struktur Data ditopang oleh pakem stack LIFO: push dan pop O(1) di ujung sama; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil deque sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada deque rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam keterkaitan deque dengan bahasan lain di buku ini. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem union-find dengan kompresi jalur hampir konstan, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>D. Batas keabsahan dan kegagalan model deque</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan deque secara tepat dalam rangkaian keterkaitan deque dengan bahasan lain di buku ini. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok deque tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam keterkaitan deque dengan bahasan lain di buku ini</li>
    <li>Pokok kegagalan model deque pada subbab ini</li>
    <li>Kerangka: stack LIFO: push dan pop O(1) di ujung sama; kerangka kerja terkait: BST seimbang menjamin operasi O(log n)</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: deque dipahami mengikuti pakem kelompok Struktur Data — BST seimbang menjamin operasi O(log n). Unsur istilah yang menyusunnya (deque) diurai lebih dulu, sebab kekeliruan pada keterkaitan deque dengan bahasan lain di buku ini umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada deque bertumpu pada pakem kelompok ini: trie mengakses kata dalam O(L) panjang kata. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal deque dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi keterkaitan deque dengan bahasan lain di buku ini diambil kasus yang memuat deque, lalu deque dikerjakan mengikuti pakem heap: intip O(1), sisip dan hapus O(log n) sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data deque dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga deque harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam keterkaitan deque dengan bahasan lain di buku ini. Ruang subbab sebelumnya ("Penerapan deque pada kasus nyata") dan subbab berikutnya ("Salah tafsir yang lazim mengenai deque") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan deque pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, deque kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai deque", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Algoritma dan Struktur Data, subbab ini menempati simpul yang menghubungkan keterkaitan deque dengan bahasan lain di buku ini dengan pakem stack LIFO: push dan pop O(1) di ujung sama; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>E. Salah tafsir yang lazim mengenai deque</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan deque secara tepat dalam rangkaian keterkaitan deque dengan bahasan lain di buku ini. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok deque tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai deque dalam keterkaitan deque dengan bahasan lain di buku ini</li>
    <li>Kerangka: union-find dengan kompresi jalur hampir konstan; kerangka kerja terkait: trie mengakses kata dalam O(L) panjang kata</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: deque dipahami mengikuti pakem kelompok Struktur Data — stack LIFO: push dan pop O(1) di ujung sama. Unsur istilah yang menyusunnya (deque) diurai lebih dulu, sebab kekeliruan pada keterkaitan deque dengan bahasan lain di buku ini umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada deque bertumpu pada pakem kelompok ini: BST seimbang menjamin operasi O(log n). Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal deque dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi keterkaitan deque dengan bahasan lain di buku ini diambil kasus yang memuat deque, lalu deque dikerjakan mengikuti pakem tabel hash rata-rata O(1), bergantung fungsi hash sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data deque dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga deque harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam keterkaitan deque dengan bahasan lain di buku ini. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model deque") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan deque") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model deque" sebagai bekal masuk; tanpa bekal itu, deque kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan deque", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Algoritma dan Struktur Data, subbab ini menempati simpul yang menghubungkan keterkaitan deque dengan bahasan lain di buku ini dengan pakem union-find dengan kompresi jalur hampir konstan; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada deque, kekeliruan khas pembaca adalah tertukar antara deque dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>F. Teknik pengukuran yang terkait dengan deque</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan deque secara tepat dalam rangkaian keterkaitan deque dengan bahasan lain di buku ini. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai deque — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan deque dalam keterkaitan deque dengan bahasan lain di buku ini</li>
    <li>Kerangka: union-find dengan kompresi jalur hampir konstan; dimensi hitung terkait: stack LIFO: push dan pop O(1) di ujung sama</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti deque sebagaimana dirumuskan pakem kelompok Struktur Data: union-find dengan kompresi jalur hampir konstan. Unsur istilah yang menyusunnya (deque) diurai lebih dulu, sebab kekeliruan pada keterkaitan deque dengan bahasan lain di buku ini umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur deque diringkas oleh pakem kelompok berikut: BST seimbang menjamin operasi O(log n). Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi deque pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus deque dari awal sampai akhir: rumusan soal, penerapan pakem heap: intip O(1), sisip dan hapus O(log n) pada deque, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data deque yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang deque dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam keterkaitan deque dengan bahasan lain di buku ini. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai deque") dan subbab berikutnya ("Sintesis sementara mengenai deque") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai deque" sebagai bekal masuk; tanpa bekal itu, deque kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai deque", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Algoritma dan Struktur Data ditopang oleh pakem tabel hash rata-rata O(1), bergantung fungsi hash; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil deque sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada deque rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam keterkaitan deque dengan bahasan lain di buku ini. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem BST seimbang menjamin operasi O(log n), dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>G. Sintesis sementara mengenai deque</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan deque secara tepat dalam rangkaian keterkaitan deque dengan bahasan lain di buku ini. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok deque tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai deque dalam keterkaitan deque dengan bahasan lain di buku ini</li>
    <li>Kerangka: union-find dengan kompresi jalur hampir konstan; kerangka kerja terkait: tabel hash rata-rata O(1), bergantung fungsi hash</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah deque, dibaca persis dalam pakem kelompok Struktur Data: trie mengakses kata dalam O(L) panjang kata. Istilah penyusunnya — deque — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam keterkaitan deque dengan bahasan lain di buku ini. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: stack LIFO: push dan pop O(1) di ujung sama. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks deque.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada deque, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang keterkaitan deque dengan bahasan lain di buku ini yang memuat deque: diketahui dan ditanyakan ditulis lebih dulu, pakem BST seimbang menjamin operasi O(log n) diterapkan pada deque baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada deque diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada deque, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini keterkaitan deque dengan bahasan lain di buku ini dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan deque") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan deque" sebagai bekal masuk; tanpa bekal itu, deque kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal keterkaitan deque dengan bahasan lain di buku ini untuk dipakai pada bab berikutnya, "Besaran dan hubungan kunci pada singly/doubly/circular linked list". Pada peta cabang Algoritma dan Struktur Data, pokok ini bertumpu pada pakem tabel hash rata-rata O(1), bergantung fungsi hash dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 5: Besaran dan hubungan kunci pada singly/doubly/circular linked list</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Array, Linked List, dan Deque" (Bidang Ilmu Komputer, cabang Algoritma dan Struktur Data, kelompok Struktur Data). Isi bab bergerak melalui pengertian singly/doubly/circular linked list dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar singly/doubly/circular linked list; Bukti, data, dan contoh pendukung singly/doubly/circular linked list; Batas keabsahan dan kegagalan model singly/doubly/circular linked list. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan besaran dan hubungan kunci pada singly/doubly/circular linked list sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian singly/doubly/circular linked list dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan singly/doubly/circular linked list secara tepat dalam rangkaian besaran dan hubungan kunci pada singly/doubly/circular linked list. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai singly/doubly/circular linked list — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian singly/doubly/circular linked list dalam besaran dan hubungan kunci pada singly/doubly/circular linked list</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: heap: intip O(1), sisip dan hapus O(log n); dimensi hitung terkait: union-find dengan kompresi jalur hampir konstan</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah singly/doubly/circular linked list, dibaca persis dalam pakem kelompok Struktur Data: trie mengakses kata dalam O(L) panjang kata. Istilah penyusunnya — singly/doubly/circular linked list — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam besaran dan hubungan kunci pada singly/doubly/circular linked list. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: union-find dengan kompresi jalur hampir konstan. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks singly/doubly/circular linked list.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada singly/doubly/circular linked list, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang besaran dan hubungan kunci pada singly/doubly/circular linked list yang memuat singly/doubly/circular linked list: diketahui dan ditanyakan ditulis lebih dulu, pakem heap: intip O(1), sisip dan hapus O(log n) diterapkan pada singly/doubly/circular linked list baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada singly/doubly/circular linked list diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada singly/doubly/circular linked list, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam besaran dan hubungan kunci pada singly/doubly/circular linked list. Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar singly/doubly/circular linked list") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, singly/doubly/circular linked list meletakkan bekal bagi seluruh rangkaian besaran dan hubungan kunci pada singly/doubly/circular linked list. Ke depan, hasilnya diteruskan ke "Besaran penentu dan hubungan dasar singly/doubly/circular linked list", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Algoritma dan Struktur Data, pokok ini bertumpu pada pakem stack LIFO: push dan pop O(1) di ujung sama dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar singly/doubly/circular linked list</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan singly/doubly/circular linked list secara tepat dalam rangkaian besaran dan hubungan kunci pada singly/doubly/circular linked list. Pada akhir subbab, pembaca sanggup membedakan singly/doubly/circular linked list dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam besaran dan hubungan kunci pada singly/doubly/circular linked list.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam besaran dan hubungan kunci pada singly/doubly/circular linked list</li>
    <li>Pokok hubungan dasar singly/doubly/circular linked list pada subbab ini</li>
    <li>Kerangka: trie mengakses kata dalam O(L) panjang kata; kerangka kerja terkait: union-find dengan kompresi jalur hampir konstan</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah singly/doubly/circular linked list, dibaca persis dalam pakem kelompok Struktur Data: BST seimbang menjamin operasi O(log n). Istilah penyusunnya — singly/doubly/circular linked list — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam besaran dan hubungan kunci pada singly/doubly/circular linked list. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: tabel hash rata-rata O(1), bergantung fungsi hash. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks singly/doubly/circular linked list.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada singly/doubly/circular linked list, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang besaran dan hubungan kunci pada singly/doubly/circular linked list yang memuat singly/doubly/circular linked list: diketahui dan ditanyakan ditulis lebih dulu, pakem heap: intip O(1), sisip dan hapus O(log n) diterapkan pada singly/doubly/circular linked list baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada singly/doubly/circular linked list diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada singly/doubly/circular linked list, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam besaran dan hubungan kunci pada singly/doubly/circular linked list. Ruang subbab sebelumnya ("Pengertian singly/doubly/circular linked list dan kedudukannya dalam bab ini") dan subbab berikutnya ("Bukti, data, dan contoh pendukung singly/doubly/circular linked list") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian singly/doubly/circular linked list dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, singly/doubly/circular linked list kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung singly/doubly/circular linked list", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Algoritma dan Struktur Data, pokok ini bertumpu pada pakem trie mengakses kata dalam O(L) panjang kata dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada singly/doubly/circular linked list ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (tabel hash rata-rata O(1), bergantung fungsi hash); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>C. Bukti, data, dan contoh pendukung singly/doubly/circular linked list</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan singly/doubly/circular linked list secara tepat dalam rangkaian besaran dan hubungan kunci pada singly/doubly/circular linked list. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil singly/doubly/circular linked list dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam besaran dan hubungan kunci pada singly/doubly/circular linked list</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung singly/doubly/circular linked list pada subbab ini</li>
    <li>Kerangka: BST seimbang menjamin operasi O(log n); kerangka kerja terkait: union-find dengan kompresi jalur hampir konstan</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti singly/doubly/circular linked list sebagaimana dirumuskan pakem kelompok Struktur Data: BST seimbang menjamin operasi O(log n). Unsur istilah yang menyusunnya (singly/doubly/circular linked list) diurai lebih dulu, sebab kekeliruan pada besaran dan hubungan kunci pada singly/doubly/circular linked list umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur singly/doubly/circular linked list diringkas oleh pakem kelompok berikut: tabel hash rata-rata O(1), bergantung fungsi hash. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi singly/doubly/circular linked list pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus singly/doubly/circular linked list dari awal sampai akhir: rumusan soal, penerapan pakem heap: intip O(1), sisip dan hapus O(log n) pada singly/doubly/circular linked list, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data singly/doubly/circular linked list yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang singly/doubly/circular linked list dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini besaran dan hubungan kunci pada singly/doubly/circular linked list dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar singly/doubly/circular linked list") dan subbab berikutnya ("Batas keabsahan dan kegagalan model singly/doubly/circular linked list") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar singly/doubly/circular linked list" sebagai bekal masuk; tanpa bekal itu, singly/doubly/circular linked list kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model singly/doubly/circular linked list", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Algoritma dan Struktur Data ditopang oleh pakem union-find dengan kompresi jalur hampir konstan; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil singly/doubly/circular linked list sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>D. Batas keabsahan dan kegagalan model singly/doubly/circular linked list</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan singly/doubly/circular linked list secara tepat dalam rangkaian besaran dan hubungan kunci pada singly/doubly/circular linked list. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai singly/doubly/circular linked list — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam besaran dan hubungan kunci pada singly/doubly/circular linked list</li>
    <li>Pokok kegagalan model singly/doubly/circular linked list pada subbab ini</li>
    <li>Kerangka: union-find dengan kompresi jalur hampir konstan; dimensi hitung terkait: trie mengakses kata dalam O(L) panjang kata</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti singly/doubly/circular linked list sebagaimana dirumuskan pakem kelompok Struktur Data: heap: intip O(1), sisip dan hapus O(log n). Pembaca dikenalkan pada kosakata pokoknya — singly/doubly/circular linked list — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di besaran dan hubungan kunci pada singly/doubly/circular linked list, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur singly/doubly/circular linked list diringkas oleh pakem kelompok berikut: BST seimbang menjamin operasi O(log n). Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi singly/doubly/circular linked list pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus singly/doubly/circular linked list dari awal sampai akhir: rumusan soal, penerapan pakem tabel hash rata-rata O(1), bergantung fungsi hash pada singly/doubly/circular linked list, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data singly/doubly/circular linked list yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang singly/doubly/circular linked list dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam besaran dan hubungan kunci pada singly/doubly/circular linked list. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung singly/doubly/circular linked list") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan singly/doubly/circular linked list") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung singly/doubly/circular linked list" sebagai bekal masuk; tanpa bekal itu, singly/doubly/circular linked list kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan singly/doubly/circular linked list", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Algoritma dan Struktur Data ditopang oleh pakem union-find dengan kompresi jalur hampir konstan; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil singly/doubly/circular linked list sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>E. Teknik pengukuran yang terkait dengan singly/doubly/circular linked list</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan singly/doubly/circular linked list secara tepat dalam rangkaian besaran dan hubungan kunci pada singly/doubly/circular linked list. Pada akhir subbab, pembaca sanggup membedakan singly/doubly/circular linked list dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam besaran dan hubungan kunci pada singly/doubly/circular linked list.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan singly/doubly/circular linked list dalam besaran dan hubungan kunci pada singly/doubly/circular linked list</li>
    <li>Kerangka: stack LIFO: push dan pop O(1) di ujung sama; dimensi hitung terkait: tabel hash rata-rata O(1), bergantung fungsi hash</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah singly/doubly/circular linked list, dibaca persis dalam pakem kelompok Struktur Data: union-find dengan kompresi jalur hampir konstan. Unsur istilah yang menyusunnya (singly/doubly/circular linked list) diurai lebih dulu, sebab kekeliruan pada besaran dan hubungan kunci pada singly/doubly/circular linked list umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: BST seimbang menjamin operasi O(log n). Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks singly/doubly/circular linked list.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada singly/doubly/circular linked list, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang besaran dan hubungan kunci pada singly/doubly/circular linked list yang memuat singly/doubly/circular linked list: diketahui dan ditanyakan ditulis lebih dulu, pakem stack LIFO: push dan pop O(1) di ujung sama diterapkan pada singly/doubly/circular linked list baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada singly/doubly/circular linked list diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada singly/doubly/circular linked list, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam besaran dan hubungan kunci pada singly/doubly/circular linked list. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model singly/doubly/circular linked list") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam singly/doubly/circular linked list") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model singly/doubly/circular linked list" sebagai bekal masuk; tanpa bekal itu, singly/doubly/circular linked list kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam singly/doubly/circular linked list", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Algoritma dan Struktur Data, pokok ini bertumpu pada pakem heap: intip O(1), sisip dan hapus O(log n) dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada singly/doubly/circular linked list ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (BST seimbang menjamin operasi O(log n)); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>F. Perbandingan dengan pendekatan lain dalam singly/doubly/circular linked list</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan singly/doubly/circular linked list secara tepat dalam rangkaian besaran dan hubungan kunci pada singly/doubly/circular linked list. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil singly/doubly/circular linked list dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam singly/doubly/circular linked list dalam besaran dan hubungan kunci pada singly/doubly/circular linked list</li>
    <li>Kerangka: stack LIFO: push dan pop O(1) di ujung sama; kerangka kerja terkait: trie mengakses kata dalam O(L) panjang kata</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: singly/doubly/circular linked list dipahami mengikuti pakem kelompok Struktur Data — tabel hash rata-rata O(1), bergantung fungsi hash. Pembaca dikenalkan pada kosakata pokoknya — singly/doubly/circular linked list — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di besaran dan hubungan kunci pada singly/doubly/circular linked list, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada singly/doubly/circular linked list bertumpu pada pakem kelompok ini: heap: intip O(1), sisip dan hapus O(log n). Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal singly/doubly/circular linked list dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi besaran dan hubungan kunci pada singly/doubly/circular linked list diambil kasus yang memuat singly/doubly/circular linked list, lalu singly/doubly/circular linked list dikerjakan mengikuti pakem stack LIFO: push dan pop O(1) di ujung sama sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data singly/doubly/circular linked list dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga singly/doubly/circular linked list harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini besaran dan hubungan kunci pada singly/doubly/circular linked list dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan singly/doubly/circular linked list") dan subbab berikutnya ("Sintesis sementara mengenai singly/doubly/circular linked list") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan singly/doubly/circular linked list" sebagai bekal masuk; tanpa bekal itu, singly/doubly/circular linked list kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai singly/doubly/circular linked list", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Algoritma dan Struktur Data, subbab ini menempati simpul yang menghubungkan besaran dan hubungan kunci pada singly/doubly/circular linked list dengan pakem trie mengakses kata dalam O(L) panjang kata; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>G. Sintesis sementara mengenai singly/doubly/circular linked list</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan singly/doubly/circular linked list secara tepat dalam rangkaian besaran dan hubungan kunci pada singly/doubly/circular linked list. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok singly/doubly/circular linked list tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai singly/doubly/circular linked list dalam besaran dan hubungan kunci pada singly/doubly/circular linked list</li>
    <li>Kerangka: union-find dengan kompresi jalur hampir konstan; kerangka kerja terkait: BST seimbang menjamin operasi O(log n)</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti singly/doubly/circular linked list sebagaimana dirumuskan pakem kelompok Struktur Data: union-find dengan kompresi jalur hampir konstan. Unsur istilah yang menyusunnya (singly/doubly/circular linked list) diurai lebih dulu, sebab kekeliruan pada besaran dan hubungan kunci pada singly/doubly/circular linked list umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur singly/doubly/circular linked list diringkas oleh pakem kelompok berikut: BST seimbang menjamin operasi O(log n). Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi singly/doubly/circular linked list pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus singly/doubly/circular linked list dari awal sampai akhir: rumusan soal, penerapan pakem heap: intip O(1), sisip dan hapus O(log n) pada singly/doubly/circular linked list, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data singly/doubly/circular linked list yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang singly/doubly/circular linked list dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini besaran dan hubungan kunci pada singly/doubly/circular linked list dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam singly/doubly/circular linked list") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Perbandingan dengan pendekatan lain dalam singly/doubly/circular linked list" sebagai bekal masuk; tanpa bekal itu, singly/doubly/circular linked list kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal besaran dan hubungan kunci pada singly/doubly/circular linked list untuk dipakai pada bab berikutnya, "Parameter penentu dan sensitivitasnya pada singly/doubly/circular linked list". Kedudukan subbab ini pada cabang Algoritma dan Struktur Data ditopang oleh pakem stack LIFO: push dan pop O(1) di ujung sama; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil singly/doubly/circular linked list sebagai bahan mentahnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 6: Parameter penentu dan sensitivitasnya pada singly/doubly/circular linked list</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Array, Linked List, dan Deque" (Bidang Ilmu Komputer, cabang Algoritma dan Struktur Data, kelompok Struktur Data). Isi bab bergerak melalui mekanisme singly/doubly/circular linked list langkah demi langkah; Bukti, data, dan contoh pendukung singly/doubly/circular linked list; Penerapan singly/doubly/circular linked list pada kasus nyata; Salah tafsir yang lazim mengenai singly/doubly/circular linked list. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan parameter penentu dan sensitivitasnya pada singly/doubly/circular linked list sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Mekanisme singly/doubly/circular linked list langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan singly/doubly/circular linked list secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada singly/doubly/circular linked list. Pada akhir subbab, pembaca sanggup membedakan singly/doubly/circular linked list dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam parameter penentu dan sensitivitasnya pada singly/doubly/circular linked list.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme singly/doubly/circular linked list langkah demi langkah dalam parameter penentu dan sensitivitasnya pada singly/doubly/circular linked list</li>
    <li>Kerangka: BST seimbang menjamin operasi O(log n); kerangka kerja terkait: stack LIFO: push dan pop O(1) di ujung sama</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti singly/doubly/circular linked list sebagaimana dirumuskan pakem kelompok Struktur Data: BST seimbang menjamin operasi O(log n). Pembaca dikenalkan pada kosakata pokoknya — singly/doubly/circular linked list — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di parameter penentu dan sensitivitasnya pada singly/doubly/circular linked list, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur singly/doubly/circular linked list diringkas oleh pakem kelompok berikut: union-find dengan kompresi jalur hampir konstan. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi singly/doubly/circular linked list pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus singly/doubly/circular linked list dari awal sampai akhir: rumusan soal, penerapan pakem trie mengakses kata dalam O(L) panjang kata pada singly/doubly/circular linked list, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data singly/doubly/circular linked list yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang singly/doubly/circular linked list dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini parameter penentu dan sensitivitasnya pada singly/doubly/circular linked list dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung singly/doubly/circular linked list") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, singly/doubly/circular linked list meletakkan bekal bagi seluruh rangkaian parameter penentu dan sensitivitasnya pada singly/doubly/circular linked list. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung singly/doubly/circular linked list", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Algoritma dan Struktur Data ditopang oleh pakem heap: intip O(1), sisip dan hapus O(log n); dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil singly/doubly/circular linked list sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada singly/doubly/circular linked list rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam parameter penentu dan sensitivitasnya pada singly/doubly/circular linked list. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem union-find dengan kompresi jalur hampir konstan, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung singly/doubly/circular linked list</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan singly/doubly/circular linked list secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada singly/doubly/circular linked list. Pada akhir subbab, pembaca sanggup membedakan singly/doubly/circular linked list dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam parameter penentu dan sensitivitasnya pada singly/doubly/circular linked list.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam parameter penentu dan sensitivitasnya pada singly/doubly/circular linked list</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung singly/doubly/circular linked list pada subbab ini</li>
    <li>Kerangka: BST seimbang menjamin operasi O(log n); dimensi hitung terkait: trie mengakses kata dalam O(L) panjang kata</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti singly/doubly/circular linked list sebagaimana dirumuskan pakem kelompok Struktur Data: union-find dengan kompresi jalur hampir konstan. Unsur istilah yang menyusunnya (singly/doubly/circular linked list) diurai lebih dulu, sebab kekeliruan pada parameter penentu dan sensitivitasnya pada singly/doubly/circular linked list umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur singly/doubly/circular linked list diringkas oleh pakem kelompok berikut: BST seimbang menjamin operasi O(log n). Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi singly/doubly/circular linked list pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus singly/doubly/circular linked list dari awal sampai akhir: rumusan soal, penerapan pakem tabel hash rata-rata O(1), bergantung fungsi hash pada singly/doubly/circular linked list, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data singly/doubly/circular linked list yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang singly/doubly/circular linked list dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam parameter penentu dan sensitivitasnya pada singly/doubly/circular linked list. Ruang subbab sebelumnya ("Mekanisme singly/doubly/circular linked list langkah demi langkah") dan subbab berikutnya ("Penerapan singly/doubly/circular linked list pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme singly/doubly/circular linked list langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, singly/doubly/circular linked list kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan singly/doubly/circular linked list pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Algoritma dan Struktur Data ditopang oleh pakem heap: intip O(1), sisip dan hapus O(log n); dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil singly/doubly/circular linked list sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>C. Penerapan singly/doubly/circular linked list pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan singly/doubly/circular linked list secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada singly/doubly/circular linked list. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil singly/doubly/circular linked list dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan singly/doubly/circular linked list pada kasus nyata dalam parameter penentu dan sensitivitasnya pada singly/doubly/circular linked list</li>
    <li>Kerangka: stack LIFO: push dan pop O(1) di ujung sama; dimensi hitung terkait: heap: intip O(1), sisip dan hapus O(log n)</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti singly/doubly/circular linked list sebagaimana dirumuskan pakem kelompok Struktur Data: trie mengakses kata dalam O(L) panjang kata. Unsur istilah yang menyusunnya (singly/doubly/circular linked list) diurai lebih dulu, sebab kekeliruan pada parameter penentu dan sensitivitasnya pada singly/doubly/circular linked list umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur singly/doubly/circular linked list diringkas oleh pakem kelompok berikut: tabel hash rata-rata O(1), bergantung fungsi hash. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi singly/doubly/circular linked list pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus singly/doubly/circular linked list dari awal sampai akhir: rumusan soal, penerapan pakem BST seimbang menjamin operasi O(log n) pada singly/doubly/circular linked list, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data singly/doubly/circular linked list yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang singly/doubly/circular linked list dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam parameter penentu dan sensitivitasnya pada singly/doubly/circular linked list. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung singly/doubly/circular linked list") dan subbab berikutnya ("Salah tafsir yang lazim mengenai singly/doubly/circular linked list") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung singly/doubly/circular linked list" sebagai bekal masuk; tanpa bekal itu, singly/doubly/circular linked list kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai singly/doubly/circular linked list", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Algoritma dan Struktur Data ditopang oleh pakem heap: intip O(1), sisip dan hapus O(log n); dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil singly/doubly/circular linked list sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada singly/doubly/circular linked list rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam parameter penentu dan sensitivitasnya pada singly/doubly/circular linked list. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem tabel hash rata-rata O(1), bergantung fungsi hash, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>D. Salah tafsir yang lazim mengenai singly/doubly/circular linked list</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan singly/doubly/circular linked list secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada singly/doubly/circular linked list. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai singly/doubly/circular linked list — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai singly/doubly/circular linked list dalam parameter penentu dan sensitivitasnya pada singly/doubly/circular linked list</li>
    <li>Kerangka: BST seimbang menjamin operasi O(log n); dimensi hitung terkait: trie mengakses kata dalam O(L) panjang kata</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: singly/doubly/circular linked list dipahami mengikuti pakem kelompok Struktur Data — BST seimbang menjamin operasi O(log n). Pembaca dikenalkan pada kosakata pokoknya — singly/doubly/circular linked list — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di parameter penentu dan sensitivitasnya pada singly/doubly/circular linked list, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada singly/doubly/circular linked list bertumpu pada pakem kelompok ini: union-find dengan kompresi jalur hampir konstan. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal singly/doubly/circular linked list dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi parameter penentu dan sensitivitasnya pada singly/doubly/circular linked list diambil kasus yang memuat singly/doubly/circular linked list, lalu singly/doubly/circular linked list dikerjakan mengikuti pakem stack LIFO: push dan pop O(1) di ujung sama sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data singly/doubly/circular linked list dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga singly/doubly/circular linked list harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam parameter penentu dan sensitivitasnya pada singly/doubly/circular linked list. Ruang subbab sebelumnya ("Penerapan singly/doubly/circular linked list pada kasus nyata") dan subbab berikutnya ("Sejarah singkat pemahaman tentang singly/doubly/circular linked list") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan singly/doubly/circular linked list pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, singly/doubly/circular linked list kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang singly/doubly/circular linked list", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Algoritma dan Struktur Data, subbab ini menempati simpul yang menghubungkan parameter penentu dan sensitivitasnya pada singly/doubly/circular linked list dengan pakem tabel hash rata-rata O(1), bergantung fungsi hash; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada singly/doubly/circular linked list, kekeliruan khas pembaca adalah tertukar antara singly/doubly/circular linked list dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>E. Sejarah singkat pemahaman tentang singly/doubly/circular linked list</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan singly/doubly/circular linked list secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada singly/doubly/circular linked list. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok singly/doubly/circular linked list tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang singly/doubly/circular linked list dalam parameter penentu dan sensitivitasnya pada singly/doubly/circular linked list</li>
    <li>Kerangka: union-find dengan kompresi jalur hampir konstan; kerangka kerja terkait: stack LIFO: push dan pop O(1) di ujung sama</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: singly/doubly/circular linked list dipahami mengikuti pakem kelompok Struktur Data — union-find dengan kompresi jalur hampir konstan. Unsur istilah yang menyusunnya (singly/doubly/circular linked list) diurai lebih dulu, sebab kekeliruan pada parameter penentu dan sensitivitasnya pada singly/doubly/circular linked list umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada singly/doubly/circular linked list bertumpu pada pakem kelompok ini: heap: intip O(1), sisip dan hapus O(log n). Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal singly/doubly/circular linked list dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi parameter penentu dan sensitivitasnya pada singly/doubly/circular linked list diambil kasus yang memuat singly/doubly/circular linked list, lalu singly/doubly/circular linked list dikerjakan mengikuti pakem BST seimbang menjamin operasi O(log n) sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data singly/doubly/circular linked list dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga singly/doubly/circular linked list harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini parameter penentu dan sensitivitasnya pada singly/doubly/circular linked list dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai singly/doubly/circular linked list") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam singly/doubly/circular linked list") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai singly/doubly/circular linked list" sebagai bekal masuk; tanpa bekal itu, singly/doubly/circular linked list kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam singly/doubly/circular linked list", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Algoritma dan Struktur Data, subbab ini menempati simpul yang menghubungkan parameter penentu dan sensitivitasnya pada singly/doubly/circular linked list dengan pakem tabel hash rata-rata O(1), bergantung fungsi hash; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>F. Perbandingan dengan pendekatan lain dalam singly/doubly/circular linked list</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan singly/doubly/circular linked list secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada singly/doubly/circular linked list. Pada akhir subbab, pembaca sanggup membedakan singly/doubly/circular linked list dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam parameter penentu dan sensitivitasnya pada singly/doubly/circular linked list.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam singly/doubly/circular linked list dalam parameter penentu dan sensitivitasnya pada singly/doubly/circular linked list</li>
    <li>Kerangka: union-find dengan kompresi jalur hampir konstan; dimensi hitung terkait: tabel hash rata-rata O(1), bergantung fungsi hash</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: singly/doubly/circular linked list dipahami mengikuti pakem kelompok Struktur Data — heap: intip O(1), sisip dan hapus O(log n). Istilah penyusunnya — singly/doubly/circular linked list — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam parameter penentu dan sensitivitasnya pada singly/doubly/circular linked list. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada singly/doubly/circular linked list bertumpu pada pakem kelompok ini: stack LIFO: push dan pop O(1) di ujung sama. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal singly/doubly/circular linked list dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi parameter penentu dan sensitivitasnya pada singly/doubly/circular linked list diambil kasus yang memuat singly/doubly/circular linked list, lalu singly/doubly/circular linked list dikerjakan mengikuti pakem union-find dengan kompresi jalur hampir konstan sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data singly/doubly/circular linked list dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga singly/doubly/circular linked list harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini parameter penentu dan sensitivitasnya pada singly/doubly/circular linked list dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang singly/doubly/circular linked list") dan subbab berikutnya ("Sintesis sementara mengenai singly/doubly/circular linked list") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang singly/doubly/circular linked list" sebagai bekal masuk; tanpa bekal itu, singly/doubly/circular linked list kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai singly/doubly/circular linked list", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Algoritma dan Struktur Data, subbab ini menempati simpul yang menghubungkan parameter penentu dan sensitivitasnya pada singly/doubly/circular linked list dengan pakem trie mengakses kata dalam O(L) panjang kata; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>G. Sintesis sementara mengenai singly/doubly/circular linked list</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan singly/doubly/circular linked list secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada singly/doubly/circular linked list. Pada akhir subbab, pembaca sanggup membedakan singly/doubly/circular linked list dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam parameter penentu dan sensitivitasnya pada singly/doubly/circular linked list.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai singly/doubly/circular linked list dalam parameter penentu dan sensitivitasnya pada singly/doubly/circular linked list</li>
    <li>Kerangka: stack LIFO: push dan pop O(1) di ujung sama; dimensi hitung terkait: union-find dengan kompresi jalur hampir konstan</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah singly/doubly/circular linked list, dibaca persis dalam pakem kelompok Struktur Data: BST seimbang menjamin operasi O(log n). Istilah penyusunnya — singly/doubly/circular linked list — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam parameter penentu dan sensitivitasnya pada singly/doubly/circular linked list. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: union-find dengan kompresi jalur hampir konstan. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks singly/doubly/circular linked list.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada singly/doubly/circular linked list, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang parameter penentu dan sensitivitasnya pada singly/doubly/circular linked list yang memuat singly/doubly/circular linked list: diketahui dan ditanyakan ditulis lebih dulu, pakem tabel hash rata-rata O(1), bergantung fungsi hash diterapkan pada singly/doubly/circular linked list baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada singly/doubly/circular linked list diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada singly/doubly/circular linked list, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam parameter penentu dan sensitivitasnya pada singly/doubly/circular linked list. Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam singly/doubly/circular linked list") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Perbandingan dengan pendekatan lain dalam singly/doubly/circular linked list" sebagai bekal masuk; tanpa bekal itu, singly/doubly/circular linked list kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal parameter penentu dan sensitivitasnya pada singly/doubly/circular linked list untuk dipakai pada bab berikutnya, "Teknik analisis terkait deque". Pada peta cabang Algoritma dan Struktur Data, pokok ini bertumpu pada pakem trie mengakses kata dalam O(L) panjang kata dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 7: Teknik analisis terkait deque</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Array, Linked List, dan Deque" (Bidang Ilmu Komputer, cabang Algoritma dan Struktur Data, kelompok Struktur Data). Isi bab bergerak melalui besaran penentu dan hubungan dasar deque; Mekanisme deque langkah demi langkah; Penerapan deque pada kasus nyata; Salah tafsir yang lazim mengenai deque. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan teknik analisis terkait deque sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar deque</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan deque secara tepat dalam rangkaian teknik analisis terkait deque. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok deque tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam teknik analisis terkait deque</li>
    <li>Pokok hubungan dasar deque pada subbab ini</li>
    <li>Kerangka: stack LIFO: push dan pop O(1) di ujung sama; dimensi hitung terkait: tabel hash rata-rata O(1), bergantung fungsi hash</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah deque, dibaca persis dalam pakem kelompok Struktur Data: trie mengakses kata dalam O(L) panjang kata. Istilah penyusunnya — deque — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam teknik analisis terkait deque. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: BST seimbang menjamin operasi O(log n). Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks deque.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada deque, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang teknik analisis terkait deque yang memuat deque: diketahui dan ditanyakan ditulis lebih dulu, pakem stack LIFO: push dan pop O(1) di ujung sama diterapkan pada deque baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada deque diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada deque, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam teknik analisis terkait deque. Ruang subbab berikutnya ("Mekanisme deque langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, deque meletakkan bekal bagi seluruh rangkaian teknik analisis terkait deque. Ke depan, hasilnya diteruskan ke "Mekanisme deque langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Algoritma dan Struktur Data, pokok ini bertumpu pada pakem tabel hash rata-rata O(1), bergantung fungsi hash dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada deque ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (BST seimbang menjamin operasi O(log n)); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>B. Mekanisme deque langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan deque secara tepat dalam rangkaian teknik analisis terkait deque. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil deque dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme deque langkah demi langkah dalam teknik analisis terkait deque</li>
    <li>Kerangka: heap: intip O(1), sisip dan hapus O(log n); kerangka kerja terkait: union-find dengan kompresi jalur hampir konstan</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah deque, dibaca persis dalam pakem kelompok Struktur Data: tabel hash rata-rata O(1), bergantung fungsi hash. Pembaca dikenalkan pada kosakata pokoknya — deque — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di teknik analisis terkait deque, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: heap: intip O(1), sisip dan hapus O(log n). Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks deque.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada deque, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang teknik analisis terkait deque yang memuat deque: diketahui dan ditanyakan ditulis lebih dulu, pakem union-find dengan kompresi jalur hampir konstan diterapkan pada deque baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada deque diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada deque, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam teknik analisis terkait deque. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar deque") dan subbab berikutnya ("Penerapan deque pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar deque" sebagai bekal masuk; tanpa bekal itu, deque kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan deque pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Algoritma dan Struktur Data, pokok ini bertumpu pada pakem trie mengakses kata dalam O(L) panjang kata dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada deque ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (heap: intip O(1), sisip dan hapus O(log n)); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>C. Penerapan deque pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan deque secara tepat dalam rangkaian teknik analisis terkait deque. Pada akhir subbab, pembaca sanggup membedakan deque dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam teknik analisis terkait deque.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan deque pada kasus nyata dalam teknik analisis terkait deque</li>
    <li>Kerangka: BST seimbang menjamin operasi O(log n); kerangka kerja terkait: heap: intip O(1), sisip dan hapus O(log n)</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: deque dipahami mengikuti pakem kelompok Struktur Data — trie mengakses kata dalam O(L) panjang kata. Unsur istilah yang menyusunnya (deque) diurai lebih dulu, sebab kekeliruan pada teknik analisis terkait deque umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada deque bertumpu pada pakem kelompok ini: stack LIFO: push dan pop O(1) di ujung sama. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal deque dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi teknik analisis terkait deque diambil kasus yang memuat deque, lalu deque dikerjakan mengikuti pakem tabel hash rata-rata O(1), bergantung fungsi hash sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data deque dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga deque harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam teknik analisis terkait deque. Ruang subbab sebelumnya ("Mekanisme deque langkah demi langkah") dan subbab berikutnya ("Salah tafsir yang lazim mengenai deque") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme deque langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, deque kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai deque", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Algoritma dan Struktur Data, subbab ini menempati simpul yang menghubungkan teknik analisis terkait deque dengan pakem heap: intip O(1), sisip dan hapus O(log n); menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada deque, kekeliruan khas pembaca adalah tertukar antara deque dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>D. Salah tafsir yang lazim mengenai deque</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan deque secara tepat dalam rangkaian teknik analisis terkait deque. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil deque dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai deque dalam teknik analisis terkait deque</li>
    <li>Kerangka: BST seimbang menjamin operasi O(log n); dimensi hitung terkait: tabel hash rata-rata O(1), bergantung fungsi hash</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: deque dipahami mengikuti pakem kelompok Struktur Data — BST seimbang menjamin operasi O(log n). Pembaca dikenalkan pada kosakata pokoknya — deque — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di teknik analisis terkait deque, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada deque bertumpu pada pakem kelompok ini: tabel hash rata-rata O(1), bergantung fungsi hash. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal deque dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi teknik analisis terkait deque diambil kasus yang memuat deque, lalu deque dikerjakan mengikuti pakem union-find dengan kompresi jalur hampir konstan sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data deque dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga deque harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam teknik analisis terkait deque. Ruang subbab sebelumnya ("Penerapan deque pada kasus nyata") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan deque") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan deque pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, deque kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan deque", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Algoritma dan Struktur Data, subbab ini menempati simpul yang menghubungkan teknik analisis terkait deque dengan pakem stack LIFO: push dan pop O(1) di ujung sama; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada deque, kekeliruan khas pembaca adalah tertukar antara deque dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>E. Teknik pengukuran yang terkait dengan deque</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan deque secara tepat dalam rangkaian teknik analisis terkait deque. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai deque — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan deque dalam teknik analisis terkait deque</li>
    <li>Kerangka: tabel hash rata-rata O(1), bergantung fungsi hash; kerangka kerja terkait: stack LIFO: push dan pop O(1) di ujung sama</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: deque dipahami mengikuti pakem kelompok Struktur Data — stack LIFO: push dan pop O(1) di ujung sama. Unsur istilah yang menyusunnya (deque) diurai lebih dulu, sebab kekeliruan pada teknik analisis terkait deque umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada deque bertumpu pada pakem kelompok ini: tabel hash rata-rata O(1), bergantung fungsi hash. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal deque dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi teknik analisis terkait deque diambil kasus yang memuat deque, lalu deque dikerjakan mengikuti pakem union-find dengan kompresi jalur hampir konstan sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data deque dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga deque harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini teknik analisis terkait deque dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai deque") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai deque" sebagai bekal masuk; tanpa bekal itu, deque kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal teknik analisis terkait deque untuk dipakai pada bab berikutnya, "Pendalaman: deque". Dalam susunan cabang Algoritma dan Struktur Data, subbab ini menempati simpul yang menghubungkan teknik analisis terkait deque dengan pakem trie mengakses kata dalam O(L) panjang kata; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada deque, kekeliruan khas pembaca adalah tertukar antara deque dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 8: Pendalaman: deque</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Array, Linked List, dan Deque" (Bidang Ilmu Komputer, cabang Algoritma dan Struktur Data, kelompok Struktur Data). Isi bab bergerak melalui pengertian deque dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar deque; Mekanisme deque langkah demi langkah; Salah tafsir yang lazim mengenai deque. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan pendalaman: deque sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian deque dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan deque secara tepat dalam rangkaian pendalaman: deque. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil deque dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian deque dalam pendalaman: deque</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: tabel hash rata-rata O(1), bergantung fungsi hash; kerangka kerja terkait: trie mengakses kata dalam O(L) panjang kata</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah deque, dibaca persis dalam pakem kelompok Struktur Data: stack LIFO: push dan pop O(1) di ujung sama. Unsur istilah yang menyusunnya (deque) diurai lebih dulu, sebab kekeliruan pada pendalaman: deque umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: trie mengakses kata dalam O(L) panjang kata. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks deque.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada deque, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang pendalaman: deque yang memuat deque: diketahui dan ditanyakan ditulis lebih dulu, pakem heap: intip O(1), sisip dan hapus O(log n) diterapkan pada deque baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada deque diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada deque, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pendalaman: deque. Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar deque") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, deque meletakkan bekal bagi seluruh rangkaian pendalaman: deque. Ke depan, hasilnya diteruskan ke "Besaran penentu dan hubungan dasar deque", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Algoritma dan Struktur Data, pokok ini bertumpu pada pakem tabel hash rata-rata O(1), bergantung fungsi hash dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar deque</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan deque secara tepat dalam rangkaian pendalaman: deque. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil deque dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam pendalaman: deque</li>
    <li>Pokok hubungan dasar deque pada subbab ini</li>
    <li>Kerangka: heap: intip O(1), sisip dan hapus O(log n); kerangka kerja terkait: trie mengakses kata dalam O(L) panjang kata</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: deque dipahami mengikuti pakem kelompok Struktur Data — tabel hash rata-rata O(1), bergantung fungsi hash. Unsur istilah yang menyusunnya (deque) diurai lebih dulu, sebab kekeliruan pada pendalaman: deque umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada deque bertumpu pada pakem kelompok ini: stack LIFO: push dan pop O(1) di ujung sama. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal deque dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi pendalaman: deque diambil kasus yang memuat deque, lalu deque dikerjakan mengikuti pakem union-find dengan kompresi jalur hampir konstan sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data deque dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga deque harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pendalaman: deque. Ruang subbab sebelumnya ("Pengertian deque dan kedudukannya dalam bab ini") dan subbab berikutnya ("Mekanisme deque langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian deque dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, deque kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Mekanisme deque langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Algoritma dan Struktur Data, subbab ini menempati simpul yang menghubungkan pendalaman: deque dengan pakem BST seimbang menjamin operasi O(log n); menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada deque, kekeliruan khas pembaca adalah tertukar antara deque dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>C. Mekanisme deque langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan deque secara tepat dalam rangkaian pendalaman: deque. Pada akhir subbab, pembaca sanggup membedakan deque dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam pendalaman: deque.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme deque langkah demi langkah dalam pendalaman: deque</li>
    <li>Kerangka: heap: intip O(1), sisip dan hapus O(log n); dimensi hitung terkait: tabel hash rata-rata O(1), bergantung fungsi hash</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti deque sebagaimana dirumuskan pakem kelompok Struktur Data: stack LIFO: push dan pop O(1) di ujung sama. Istilah penyusunnya — deque — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam pendalaman: deque. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur deque diringkas oleh pakem kelompok berikut: tabel hash rata-rata O(1), bergantung fungsi hash. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi deque pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus deque dari awal sampai akhir: rumusan soal, penerapan pakem heap: intip O(1), sisip dan hapus O(log n) pada deque, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data deque yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang deque dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini pendalaman: deque dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar deque") dan subbab berikutnya ("Salah tafsir yang lazim mengenai deque") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar deque" sebagai bekal masuk; tanpa bekal itu, deque kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai deque", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Algoritma dan Struktur Data ditopang oleh pakem trie mengakses kata dalam O(L) panjang kata; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil deque sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada deque rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam pendalaman: deque. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem tabel hash rata-rata O(1), bergantung fungsi hash, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>D. Salah tafsir yang lazim mengenai deque</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan deque secara tepat dalam rangkaian pendalaman: deque. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil deque dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai deque dalam pendalaman: deque</li>
    <li>Kerangka: heap: intip O(1), sisip dan hapus O(log n); kerangka kerja terkait: trie mengakses kata dalam O(L) panjang kata</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: deque dipahami mengikuti pakem kelompok Struktur Data — stack LIFO: push dan pop O(1) di ujung sama. Pembaca dikenalkan pada kosakata pokoknya — deque — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di pendalaman: deque, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada deque bertumpu pada pakem kelompok ini: trie mengakses kata dalam O(L) panjang kata. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal deque dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi pendalaman: deque diambil kasus yang memuat deque, lalu deque dikerjakan mengikuti pakem BST seimbang menjamin operasi O(log n) sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data deque dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga deque harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini pendalaman: deque dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Mekanisme deque langkah demi langkah") dan subbab berikutnya ("Pertanyaan terbuka terkait deque") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme deque langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, deque kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait deque", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Algoritma dan Struktur Data, subbab ini menempati simpul yang menghubungkan pendalaman: deque dengan pakem heap: intip O(1), sisip dan hapus O(log n); menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada deque, kekeliruan khas pembaca adalah tertukar antara deque dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>E. Pertanyaan terbuka terkait deque</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan deque secara tepat dalam rangkaian pendalaman: deque. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai deque — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait deque dalam pendalaman: deque</li>
    <li>Kerangka: tabel hash rata-rata O(1), bergantung fungsi hash; kerangka kerja terkait: heap: intip O(1), sisip dan hapus O(log n)</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti deque sebagaimana dirumuskan pakem kelompok Struktur Data: union-find dengan kompresi jalur hampir konstan. Istilah penyusunnya — deque — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam pendalaman: deque. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur deque diringkas oleh pakem kelompok berikut: BST seimbang menjamin operasi O(log n). Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi deque pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus deque dari awal sampai akhir: rumusan soal, penerapan pakem trie mengakses kata dalam O(L) panjang kata pada deque, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data deque yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang deque dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pendalaman: deque. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai deque") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai deque" sebagai bekal masuk; tanpa bekal itu, deque kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal pendalaman: deque untuk dipakai pada bab berikutnya, "Studi kasus: singly/doubly/circular linked list pada sistem nyata". Kedudukan subbab ini pada cabang Algoritma dan Struktur Data ditopang oleh pakem heap: intip O(1), sisip dan hapus O(log n); dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil deque sebagai bahan mentahnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 9: Studi kasus: singly/doubly/circular linked list pada sistem nyata</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Array, Linked List, dan Deque" (Bidang Ilmu Komputer, cabang Algoritma dan Struktur Data, kelompok Struktur Data). Isi bab bergerak melalui pengertian singly/doubly/circular linked list dan kedudukannya dalam bab ini; Bukti, data, dan contoh pendukung singly/doubly/circular linked list; Penerapan singly/doubly/circular linked list pada kasus nyata; Batas keabsahan dan kegagalan model singly/doubly/circular linked list. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan studi kasus: singly/doubly/circular linked list pada sistem nyata sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian singly/doubly/circular linked list dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan singly/doubly/circular linked list secara tepat dalam rangkaian studi kasus: singly/doubly/circular linked list pada sistem nyata. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok singly/doubly/circular linked list tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian singly/doubly/circular linked list dalam studi kasus: singly/doubly/circular linked list pada sistem nyata</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: union-find dengan kompresi jalur hampir konstan; kerangka kerja terkait: BST seimbang menjamin operasi O(log n)</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: singly/doubly/circular linked list dipahami mengikuti pakem kelompok Struktur Data — heap: intip O(1), sisip dan hapus O(log n). Pembaca dikenalkan pada kosakata pokoknya — singly/doubly/circular linked list — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di studi kasus: singly/doubly/circular linked list pada sistem nyata, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada singly/doubly/circular linked list bertumpu pada pakem kelompok ini: BST seimbang menjamin operasi O(log n). Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal singly/doubly/circular linked list dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi studi kasus: singly/doubly/circular linked list pada sistem nyata diambil kasus yang memuat singly/doubly/circular linked list, lalu singly/doubly/circular linked list dikerjakan mengikuti pakem trie mengakses kata dalam O(L) panjang kata sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data singly/doubly/circular linked list dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga singly/doubly/circular linked list harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini studi kasus: singly/doubly/circular linked list pada sistem nyata dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung singly/doubly/circular linked list") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, singly/doubly/circular linked list meletakkan bekal bagi seluruh rangkaian studi kasus: singly/doubly/circular linked list pada sistem nyata. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung singly/doubly/circular linked list", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Algoritma dan Struktur Data, subbab ini menempati simpul yang menghubungkan studi kasus: singly/doubly/circular linked list pada sistem nyata dengan pakem union-find dengan kompresi jalur hampir konstan; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung singly/doubly/circular linked list</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan singly/doubly/circular linked list secara tepat dalam rangkaian studi kasus: singly/doubly/circular linked list pada sistem nyata. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai singly/doubly/circular linked list — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam studi kasus: singly/doubly/circular linked list pada sistem nyata</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung singly/doubly/circular linked list pada subbab ini</li>
    <li>Kerangka: union-find dengan kompresi jalur hampir konstan; dimensi hitung terkait: BST seimbang menjamin operasi O(log n)</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: singly/doubly/circular linked list dipahami mengikuti pakem kelompok Struktur Data — heap: intip O(1), sisip dan hapus O(log n). Unsur istilah yang menyusunnya (singly/doubly/circular linked list) diurai lebih dulu, sebab kekeliruan pada studi kasus: singly/doubly/circular linked list pada sistem nyata umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada singly/doubly/circular linked list bertumpu pada pakem kelompok ini: BST seimbang menjamin operasi O(log n). Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal singly/doubly/circular linked list dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi studi kasus: singly/doubly/circular linked list pada sistem nyata diambil kasus yang memuat singly/doubly/circular linked list, lalu singly/doubly/circular linked list dikerjakan mengikuti pakem trie mengakses kata dalam O(L) panjang kata sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data singly/doubly/circular linked list dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga singly/doubly/circular linked list harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam studi kasus: singly/doubly/circular linked list pada sistem nyata. Ruang subbab sebelumnya ("Pengertian singly/doubly/circular linked list dan kedudukannya dalam bab ini") dan subbab berikutnya ("Penerapan singly/doubly/circular linked list pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian singly/doubly/circular linked list dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, singly/doubly/circular linked list kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan singly/doubly/circular linked list pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Algoritma dan Struktur Data, subbab ini menempati simpul yang menghubungkan studi kasus: singly/doubly/circular linked list pada sistem nyata dengan pakem tabel hash rata-rata O(1), bergantung fungsi hash; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>C. Penerapan singly/doubly/circular linked list pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan singly/doubly/circular linked list secara tepat dalam rangkaian studi kasus: singly/doubly/circular linked list pada sistem nyata. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai singly/doubly/circular linked list — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan singly/doubly/circular linked list pada kasus nyata dalam studi kasus: singly/doubly/circular linked list pada sistem nyata</li>
    <li>Kerangka: BST seimbang menjamin operasi O(log n); kerangka kerja terkait: tabel hash rata-rata O(1), bergantung fungsi hash</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: singly/doubly/circular linked list dipahami mengikuti pakem kelompok Struktur Data — heap: intip O(1), sisip dan hapus O(log n). Istilah penyusunnya — singly/doubly/circular linked list — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam studi kasus: singly/doubly/circular linked list pada sistem nyata. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada singly/doubly/circular linked list bertumpu pada pakem kelompok ini: tabel hash rata-rata O(1), bergantung fungsi hash. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal singly/doubly/circular linked list dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi studi kasus: singly/doubly/circular linked list pada sistem nyata diambil kasus yang memuat singly/doubly/circular linked list, lalu singly/doubly/circular linked list dikerjakan mengikuti pakem stack LIFO: push dan pop O(1) di ujung sama sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data singly/doubly/circular linked list dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga singly/doubly/circular linked list harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam studi kasus: singly/doubly/circular linked list pada sistem nyata. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung singly/doubly/circular linked list") dan subbab berikutnya ("Batas keabsahan dan kegagalan model singly/doubly/circular linked list") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung singly/doubly/circular linked list" sebagai bekal masuk; tanpa bekal itu, singly/doubly/circular linked list kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model singly/doubly/circular linked list", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Algoritma dan Struktur Data, subbab ini menempati simpul yang menghubungkan studi kasus: singly/doubly/circular linked list pada sistem nyata dengan pakem trie mengakses kata dalam O(L) panjang kata; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada singly/doubly/circular linked list, kekeliruan khas pembaca adalah tertukar antara singly/doubly/circular linked list dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>D. Batas keabsahan dan kegagalan model singly/doubly/circular linked list</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan singly/doubly/circular linked list secara tepat dalam rangkaian studi kasus: singly/doubly/circular linked list pada sistem nyata. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai singly/doubly/circular linked list — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam studi kasus: singly/doubly/circular linked list pada sistem nyata</li>
    <li>Pokok kegagalan model singly/doubly/circular linked list pada subbab ini</li>
    <li>Kerangka: stack LIFO: push dan pop O(1) di ujung sama; kerangka kerja terkait: tabel hash rata-rata O(1), bergantung fungsi hash</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah singly/doubly/circular linked list, dibaca persis dalam pakem kelompok Struktur Data: trie mengakses kata dalam O(L) panjang kata. Istilah penyusunnya — singly/doubly/circular linked list — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam studi kasus: singly/doubly/circular linked list pada sistem nyata. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: tabel hash rata-rata O(1), bergantung fungsi hash. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks singly/doubly/circular linked list.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada singly/doubly/circular linked list, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang studi kasus: singly/doubly/circular linked list pada sistem nyata yang memuat singly/doubly/circular linked list: diketahui dan ditanyakan ditulis lebih dulu, pakem BST seimbang menjamin operasi O(log n) diterapkan pada singly/doubly/circular linked list baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada singly/doubly/circular linked list diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada singly/doubly/circular linked list, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini studi kasus: singly/doubly/circular linked list pada sistem nyata dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Penerapan singly/doubly/circular linked list pada kasus nyata") dan subbab berikutnya ("Sintesis sementara mengenai singly/doubly/circular linked list") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan singly/doubly/circular linked list pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, singly/doubly/circular linked list kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai singly/doubly/circular linked list", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Algoritma dan Struktur Data, pokok ini bertumpu pada pakem stack LIFO: push dan pop O(1) di ujung sama dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>E. Sintesis sementara mengenai singly/doubly/circular linked list</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan singly/doubly/circular linked list secara tepat dalam rangkaian studi kasus: singly/doubly/circular linked list pada sistem nyata. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok singly/doubly/circular linked list tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai singly/doubly/circular linked list dalam studi kasus: singly/doubly/circular linked list pada sistem nyata</li>
    <li>Kerangka: trie mengakses kata dalam O(L) panjang kata; dimensi hitung terkait: BST seimbang menjamin operasi O(log n)</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah singly/doubly/circular linked list, dibaca persis dalam pakem kelompok Struktur Data: stack LIFO: push dan pop O(1) di ujung sama. Istilah penyusunnya — singly/doubly/circular linked list — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam studi kasus: singly/doubly/circular linked list pada sistem nyata. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: BST seimbang menjamin operasi O(log n). Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks singly/doubly/circular linked list.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada singly/doubly/circular linked list, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang studi kasus: singly/doubly/circular linked list pada sistem nyata yang memuat singly/doubly/circular linked list: diketahui dan ditanyakan ditulis lebih dulu, pakem trie mengakses kata dalam O(L) panjang kata diterapkan pada singly/doubly/circular linked list baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada singly/doubly/circular linked list diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada singly/doubly/circular linked list, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam studi kasus: singly/doubly/circular linked list pada sistem nyata. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model singly/doubly/circular linked list") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model singly/doubly/circular linked list" sebagai bekal masuk; tanpa bekal itu, singly/doubly/circular linked list kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal studi kasus: singly/doubly/circular linked list pada sistem nyata untuk dipakai pada bab berikutnya, "Bukti dan data mengenai aplikasi (buffer, antrean)". Pada peta cabang Algoritma dan Struktur Data, pokok ini bertumpu pada pakem tabel hash rata-rata O(1), bergantung fungsi hash dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 10: Bukti dan data mengenai aplikasi (buffer, antrean)</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Array, Linked List, dan Deque" (Bidang Ilmu Komputer, cabang Algoritma dan Struktur Data, kelompok Struktur Data). Isi bab bergerak melalui pengertian aplikasi (buffer, antrean) dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar aplikasi (buffer, antrean); Batas keabsahan dan kegagalan model aplikasi (buffer, antrean); Pertanyaan terbuka terkait aplikasi (buffer, antrean). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan bukti dan data mengenai aplikasi (buffer, antrean) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian aplikasi (buffer, antrean) dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (buffer, antrean) secara tepat dalam rangkaian bukti dan data mengenai aplikasi (buffer, antrean). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok aplikasi (buffer tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian aplikasi (buffer dalam bukti dan data mengenai aplikasi (buffer, antrean)</li>
    <li>Pokok antrean) pada subbab ini</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: tabel hash rata-rata O(1), bergantung fungsi hash; kerangka kerja terkait: heap: intip O(1), sisip dan hapus O(log n)</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi (buffer, antrean), dibaca persis dalam pakem kelompok Struktur Data: stack LIFO: push dan pop O(1) di ujung sama. Pembaca dikenalkan pada kosakata pokoknya — aplikasi (buffer; antrean) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di bukti dan data mengenai aplikasi (buffer, antrean), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: BST seimbang menjamin operasi O(log n). Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi (buffer, antrean).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi (buffer, antrean), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang bukti dan data mengenai aplikasi (buffer, antrean) yang memuat aplikasi (buffer: diketahui dan ditanyakan ditulis lebih dulu, pakem tabel hash rata-rata O(1), bergantung fungsi hash diterapkan pada aplikasi (buffer, antrean) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi (buffer diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi (buffer, antrean), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam bukti dan data mengenai aplikasi (buffer, antrean). Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar aplikasi (buffer, antrean)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, aplikasi (buffer, antrean) meletakkan bekal bagi seluruh rangkaian bukti dan data mengenai aplikasi (buffer, antrean). Ke depan, hasilnya diteruskan ke "Besaran penentu dan hubungan dasar aplikasi (buffer, antrean)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Algoritma dan Struktur Data, pokok ini bertumpu pada pakem trie mengakses kata dalam O(L) panjang kata dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar aplikasi (buffer, antrean)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (buffer, antrean) secara tepat dalam rangkaian bukti dan data mengenai aplikasi (buffer, antrean). Pada akhir subbab, pembaca sanggup membedakan aplikasi (buffer dari antrean) dan memilih pendekatan yang tepat untuk masing-masing di dalam bukti dan data mengenai aplikasi (buffer, antrean).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam bukti dan data mengenai aplikasi (buffer, antrean)</li>
    <li>Pokok hubungan dasar aplikasi (buffer pada subbab ini</li>
    <li>Pokok antrean) pada subbab ini</li>
    <li>Kerangka: BST seimbang menjamin operasi O(log n); dimensi hitung terkait: union-find dengan kompresi jalur hampir konstan</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi (buffer, antrean) dipahami mengikuti pakem kelompok Struktur Data — heap: intip O(1), sisip dan hapus O(log n). Istilah penyusunnya — aplikasi (buffer; antrean) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam bukti dan data mengenai aplikasi (buffer, antrean). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi (buffer, antrean) bertumpu pada pakem kelompok ini: union-find dengan kompresi jalur hampir konstan. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi (buffer, antrean) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi bukti dan data mengenai aplikasi (buffer, antrean) diambil kasus yang memuat aplikasi (buffer, lalu aplikasi (buffer, antrean) dikerjakan mengikuti pakem trie mengakses kata dalam O(L) panjang kata sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi (buffer dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi (buffer, antrean) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini bukti dan data mengenai aplikasi (buffer, antrean) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pengertian aplikasi (buffer, antrean) dan kedudukannya dalam bab ini") dan subbab berikutnya ("Batas keabsahan dan kegagalan model aplikasi (buffer, antrean)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian aplikasi (buffer, antrean) dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, aplikasi (buffer, antrean) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model aplikasi (buffer, antrean)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Algoritma dan Struktur Data, subbab ini menempati simpul yang menghubungkan bukti dan data mengenai aplikasi (buffer, antrean) dengan pakem tabel hash rata-rata O(1), bergantung fungsi hash; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada aplikasi (buffer, antrean), kekeliruan khas pembaca adalah tertukar antara aplikasi (buffer dan antrean), serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>C. Batas keabsahan dan kegagalan model aplikasi (buffer, antrean)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (buffer, antrean) secara tepat dalam rangkaian bukti dan data mengenai aplikasi (buffer, antrean). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok aplikasi (buffer tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam bukti dan data mengenai aplikasi (buffer, antrean)</li>
    <li>Pokok kegagalan model aplikasi (buffer pada subbab ini</li>
    <li>Pokok antrean) pada subbab ini</li>
    <li>Kerangka: stack LIFO: push dan pop O(1) di ujung sama; dimensi hitung terkait: union-find dengan kompresi jalur hampir konstan</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi (buffer, antrean), dibaca persis dalam pakem kelompok Struktur Data: stack LIFO: push dan pop O(1) di ujung sama. Pembaca dikenalkan pada kosakata pokoknya — aplikasi (buffer; antrean) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di bukti dan data mengenai aplikasi (buffer, antrean), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: trie mengakses kata dalam O(L) panjang kata. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi (buffer, antrean).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi (buffer, antrean), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang bukti dan data mengenai aplikasi (buffer, antrean) yang memuat aplikasi (buffer: diketahui dan ditanyakan ditulis lebih dulu, pakem BST seimbang menjamin operasi O(log n) diterapkan pada aplikasi (buffer, antrean) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi (buffer diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi (buffer, antrean), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini bukti dan data mengenai aplikasi (buffer, antrean) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar aplikasi (buffer, antrean)") dan subbab berikutnya ("Pertanyaan terbuka terkait aplikasi (buffer, antrean)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar aplikasi (buffer, antrean)" sebagai bekal masuk; tanpa bekal itu, aplikasi (buffer, antrean) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait aplikasi (buffer, antrean)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Algoritma dan Struktur Data, pokok ini bertumpu pada pakem heap: intip O(1), sisip dan hapus O(log n) dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>D. Pertanyaan terbuka terkait aplikasi (buffer, antrean)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (buffer, antrean) secara tepat dalam rangkaian bukti dan data mengenai aplikasi (buffer, antrean). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok aplikasi (buffer tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait aplikasi (buffer dalam bukti dan data mengenai aplikasi (buffer, antrean)</li>
    <li>Pokok antrean) pada subbab ini</li>
    <li>Kerangka: tabel hash rata-rata O(1), bergantung fungsi hash; dimensi hitung terkait: union-find dengan kompresi jalur hampir konstan</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aplikasi (buffer, antrean) sebagaimana dirumuskan pakem kelompok Struktur Data: union-find dengan kompresi jalur hampir konstan. Istilah penyusunnya — aplikasi (buffer; antrean) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam bukti dan data mengenai aplikasi (buffer, antrean). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aplikasi (buffer, antrean) diringkas oleh pakem kelompok berikut: trie mengakses kata dalam O(L) panjang kata. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aplikasi (buffer, antrean) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aplikasi (buffer dari awal sampai akhir: rumusan soal, penerapan pakem BST seimbang menjamin operasi O(log n) pada aplikasi (buffer, antrean), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aplikasi (buffer yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aplikasi (buffer, antrean) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam bukti dan data mengenai aplikasi (buffer, antrean). Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model aplikasi (buffer, antrean)") dan subbab berikutnya ("Sejarah singkat pemahaman tentang aplikasi (buffer, antrean)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model aplikasi (buffer, antrean)" sebagai bekal masuk; tanpa bekal itu, aplikasi (buffer, antrean) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang aplikasi (buffer, antrean)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Algoritma dan Struktur Data ditopang oleh pakem heap: intip O(1), sisip dan hapus O(log n); dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aplikasi (buffer, antrean) sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>E. Sejarah singkat pemahaman tentang aplikasi (buffer, antrean)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (buffer, antrean) secara tepat dalam rangkaian bukti dan data mengenai aplikasi (buffer, antrean). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil aplikasi (buffer dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang aplikasi (buffer dalam bukti dan data mengenai aplikasi (buffer, antrean)</li>
    <li>Pokok antrean) pada subbab ini</li>
    <li>Kerangka: tabel hash rata-rata O(1), bergantung fungsi hash; kerangka kerja terkait: stack LIFO: push dan pop O(1) di ujung sama</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi (buffer, antrean) dipahami mengikuti pakem kelompok Struktur Data — BST seimbang menjamin operasi O(log n). Unsur istilah yang menyusunnya (aplikasi (buffer; antrean)) diurai lebih dulu, sebab kekeliruan pada bukti dan data mengenai aplikasi (buffer, antrean) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi (buffer, antrean) bertumpu pada pakem kelompok ini: union-find dengan kompresi jalur hampir konstan. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi (buffer, antrean) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi bukti dan data mengenai aplikasi (buffer, antrean) diambil kasus yang memuat aplikasi (buffer, lalu aplikasi (buffer, antrean) dikerjakan mengikuti pakem heap: intip O(1), sisip dan hapus O(log n) sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi (buffer dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi (buffer, antrean) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini bukti dan data mengenai aplikasi (buffer, antrean) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait aplikasi (buffer, antrean)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait aplikasi (buffer, antrean)" sebagai bekal masuk; tanpa bekal itu, aplikasi (buffer, antrean) kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal bukti dan data mengenai aplikasi (buffer, antrean) untuk dipakai pada bab berikutnya, "Bukti dan data mengenai singly/doubly/circular linked list". Dalam susunan cabang Algoritma dan Struktur Data, subbab ini menempati simpul yang menghubungkan bukti dan data mengenai aplikasi (buffer, antrean) dengan pakem trie mengakses kata dalam O(L) panjang kata; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 11: Bukti dan data mengenai singly/doubly/circular linked list</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Array, Linked List, dan Deque" (Bidang Ilmu Komputer, cabang Algoritma dan Struktur Data, kelompok Struktur Data). Isi bab bergerak melalui pengertian singly/doubly/circular linked list dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar singly/doubly/circular linked list; Mekanisme singly/doubly/circular linked list langkah demi langkah; Batas keabsahan dan kegagalan model singly/doubly/circular linked list. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan bukti dan data mengenai singly/doubly/circular linked list sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian singly/doubly/circular linked list dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan singly/doubly/circular linked list secara tepat dalam rangkaian bukti dan data mengenai singly/doubly/circular linked list. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil singly/doubly/circular linked list dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian singly/doubly/circular linked list dalam bukti dan data mengenai singly/doubly/circular linked list</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: stack LIFO: push dan pop O(1) di ujung sama; dimensi hitung terkait: union-find dengan kompresi jalur hampir konstan</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti singly/doubly/circular linked list sebagaimana dirumuskan pakem kelompok Struktur Data: heap: intip O(1), sisip dan hapus O(log n). Unsur istilah yang menyusunnya (singly/doubly/circular linked list) diurai lebih dulu, sebab kekeliruan pada bukti dan data mengenai singly/doubly/circular linked list umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur singly/doubly/circular linked list diringkas oleh pakem kelompok berikut: trie mengakses kata dalam O(L) panjang kata. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi singly/doubly/circular linked list pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus singly/doubly/circular linked list dari awal sampai akhir: rumusan soal, penerapan pakem BST seimbang menjamin operasi O(log n) pada singly/doubly/circular linked list, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data singly/doubly/circular linked list yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang singly/doubly/circular linked list dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam bukti dan data mengenai singly/doubly/circular linked list. Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar singly/doubly/circular linked list") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, singly/doubly/circular linked list meletakkan bekal bagi seluruh rangkaian bukti dan data mengenai singly/doubly/circular linked list. Ke depan, hasilnya diteruskan ke "Besaran penentu dan hubungan dasar singly/doubly/circular linked list", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Algoritma dan Struktur Data ditopang oleh pakem union-find dengan kompresi jalur hampir konstan; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil singly/doubly/circular linked list sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar singly/doubly/circular linked list</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan singly/doubly/circular linked list secara tepat dalam rangkaian bukti dan data mengenai singly/doubly/circular linked list. Pada akhir subbab, pembaca sanggup membedakan singly/doubly/circular linked list dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam bukti dan data mengenai singly/doubly/circular linked list.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam bukti dan data mengenai singly/doubly/circular linked list</li>
    <li>Pokok hubungan dasar singly/doubly/circular linked list pada subbab ini</li>
    <li>Kerangka: tabel hash rata-rata O(1), bergantung fungsi hash; dimensi hitung terkait: BST seimbang menjamin operasi O(log n)</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah singly/doubly/circular linked list, dibaca persis dalam pakem kelompok Struktur Data: BST seimbang menjamin operasi O(log n). Pembaca dikenalkan pada kosakata pokoknya — singly/doubly/circular linked list — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di bukti dan data mengenai singly/doubly/circular linked list, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: stack LIFO: push dan pop O(1) di ujung sama. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks singly/doubly/circular linked list.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada singly/doubly/circular linked list, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang bukti dan data mengenai singly/doubly/circular linked list yang memuat singly/doubly/circular linked list: diketahui dan ditanyakan ditulis lebih dulu, pakem heap: intip O(1), sisip dan hapus O(log n) diterapkan pada singly/doubly/circular linked list baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada singly/doubly/circular linked list diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada singly/doubly/circular linked list, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam bukti dan data mengenai singly/doubly/circular linked list. Ruang subbab sebelumnya ("Pengertian singly/doubly/circular linked list dan kedudukannya dalam bab ini") dan subbab berikutnya ("Mekanisme singly/doubly/circular linked list langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian singly/doubly/circular linked list dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, singly/doubly/circular linked list kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Mekanisme singly/doubly/circular linked list langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Algoritma dan Struktur Data, pokok ini bertumpu pada pakem tabel hash rata-rata O(1), bergantung fungsi hash dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada singly/doubly/circular linked list ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (stack LIFO: push dan pop O(1) di ujung sama); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>C. Mekanisme singly/doubly/circular linked list langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan singly/doubly/circular linked list secara tepat dalam rangkaian bukti dan data mengenai singly/doubly/circular linked list. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok singly/doubly/circular linked list tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme singly/doubly/circular linked list langkah demi langkah dalam bukti dan data mengenai singly/doubly/circular linked list</li>
    <li>Kerangka: BST seimbang menjamin operasi O(log n); kerangka kerja terkait: tabel hash rata-rata O(1), bergantung fungsi hash</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti singly/doubly/circular linked list sebagaimana dirumuskan pakem kelompok Struktur Data: heap: intip O(1), sisip dan hapus O(log n). Pembaca dikenalkan pada kosakata pokoknya — singly/doubly/circular linked list — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di bukti dan data mengenai singly/doubly/circular linked list, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur singly/doubly/circular linked list diringkas oleh pakem kelompok berikut: stack LIFO: push dan pop O(1) di ujung sama. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi singly/doubly/circular linked list pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus singly/doubly/circular linked list dari awal sampai akhir: rumusan soal, penerapan pakem BST seimbang menjamin operasi O(log n) pada singly/doubly/circular linked list, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data singly/doubly/circular linked list yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang singly/doubly/circular linked list dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini bukti dan data mengenai singly/doubly/circular linked list dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar singly/doubly/circular linked list") dan subbab berikutnya ("Batas keabsahan dan kegagalan model singly/doubly/circular linked list") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar singly/doubly/circular linked list" sebagai bekal masuk; tanpa bekal itu, singly/doubly/circular linked list kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model singly/doubly/circular linked list", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Algoritma dan Struktur Data ditopang oleh pakem tabel hash rata-rata O(1), bergantung fungsi hash; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil singly/doubly/circular linked list sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada singly/doubly/circular linked list rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam bukti dan data mengenai singly/doubly/circular linked list. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem stack LIFO: push dan pop O(1) di ujung sama, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>D. Batas keabsahan dan kegagalan model singly/doubly/circular linked list</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan singly/doubly/circular linked list secara tepat dalam rangkaian bukti dan data mengenai singly/doubly/circular linked list. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil singly/doubly/circular linked list dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam bukti dan data mengenai singly/doubly/circular linked list</li>
    <li>Pokok kegagalan model singly/doubly/circular linked list pada subbab ini</li>
    <li>Kerangka: trie mengakses kata dalam O(L) panjang kata; kerangka kerja terkait: BST seimbang menjamin operasi O(log n)</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: singly/doubly/circular linked list dipahami mengikuti pakem kelompok Struktur Data — tabel hash rata-rata O(1), bergantung fungsi hash. Unsur istilah yang menyusunnya (singly/doubly/circular linked list) diurai lebih dulu, sebab kekeliruan pada bukti dan data mengenai singly/doubly/circular linked list umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada singly/doubly/circular linked list bertumpu pada pakem kelompok ini: stack LIFO: push dan pop O(1) di ujung sama. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal singly/doubly/circular linked list dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi bukti dan data mengenai singly/doubly/circular linked list diambil kasus yang memuat singly/doubly/circular linked list, lalu singly/doubly/circular linked list dikerjakan mengikuti pakem heap: intip O(1), sisip dan hapus O(log n) sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data singly/doubly/circular linked list dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga singly/doubly/circular linked list harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini bukti dan data mengenai singly/doubly/circular linked list dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Mekanisme singly/doubly/circular linked list langkah demi langkah") dan subbab berikutnya ("Salah tafsir yang lazim mengenai singly/doubly/circular linked list") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme singly/doubly/circular linked list langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, singly/doubly/circular linked list kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai singly/doubly/circular linked list", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Algoritma dan Struktur Data, subbab ini menempati simpul yang menghubungkan bukti dan data mengenai singly/doubly/circular linked list dengan pakem BST seimbang menjamin operasi O(log n); menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>E. Salah tafsir yang lazim mengenai singly/doubly/circular linked list</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan singly/doubly/circular linked list secara tepat dalam rangkaian bukti dan data mengenai singly/doubly/circular linked list. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil singly/doubly/circular linked list dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai singly/doubly/circular linked list dalam bukti dan data mengenai singly/doubly/circular linked list</li>
    <li>Kerangka: BST seimbang menjamin operasi O(log n); kerangka kerja terkait: stack LIFO: push dan pop O(1) di ujung sama</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti singly/doubly/circular linked list sebagaimana dirumuskan pakem kelompok Struktur Data: stack LIFO: push dan pop O(1) di ujung sama. Unsur istilah yang menyusunnya (singly/doubly/circular linked list) diurai lebih dulu, sebab kekeliruan pada bukti dan data mengenai singly/doubly/circular linked list umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur singly/doubly/circular linked list diringkas oleh pakem kelompok berikut: BST seimbang menjamin operasi O(log n). Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi singly/doubly/circular linked list pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus singly/doubly/circular linked list dari awal sampai akhir: rumusan soal, penerapan pakem union-find dengan kompresi jalur hampir konstan pada singly/doubly/circular linked list, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data singly/doubly/circular linked list yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang singly/doubly/circular linked list dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam bukti dan data mengenai singly/doubly/circular linked list. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model singly/doubly/circular linked list") dan subbab berikutnya ("Pertanyaan terbuka terkait singly/doubly/circular linked list") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model singly/doubly/circular linked list" sebagai bekal masuk; tanpa bekal itu, singly/doubly/circular linked list kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait singly/doubly/circular linked list", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Algoritma dan Struktur Data ditopang oleh pakem tabel hash rata-rata O(1), bergantung fungsi hash; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil singly/doubly/circular linked list sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada singly/doubly/circular linked list rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam bukti dan data mengenai singly/doubly/circular linked list. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem BST seimbang menjamin operasi O(log n), dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>F. Pertanyaan terbuka terkait singly/doubly/circular linked list</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan singly/doubly/circular linked list secara tepat dalam rangkaian bukti dan data mengenai singly/doubly/circular linked list. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai singly/doubly/circular linked list — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait singly/doubly/circular linked list dalam bukti dan data mengenai singly/doubly/circular linked list</li>
    <li>Kerangka: union-find dengan kompresi jalur hampir konstan; dimensi hitung terkait: stack LIFO: push dan pop O(1) di ujung sama</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah singly/doubly/circular linked list, dibaca persis dalam pakem kelompok Struktur Data: tabel hash rata-rata O(1), bergantung fungsi hash. Istilah penyusunnya — singly/doubly/circular linked list — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam bukti dan data mengenai singly/doubly/circular linked list. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: BST seimbang menjamin operasi O(log n). Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks singly/doubly/circular linked list.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada singly/doubly/circular linked list, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang bukti dan data mengenai singly/doubly/circular linked list yang memuat singly/doubly/circular linked list: diketahui dan ditanyakan ditulis lebih dulu, pakem stack LIFO: push dan pop O(1) di ujung sama diterapkan pada singly/doubly/circular linked list baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada singly/doubly/circular linked list diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada singly/doubly/circular linked list, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam bukti dan data mengenai singly/doubly/circular linked list. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai singly/doubly/circular linked list") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai singly/doubly/circular linked list" sebagai bekal masuk; tanpa bekal itu, singly/doubly/circular linked list kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal bukti dan data mengenai singly/doubly/circular linked list untuk dipakai pada bab berikutnya, "Sejarah perkembangan pemahaman tentang aplikasi (buffer, antrean)". Pada peta cabang Algoritma dan Struktur Data, pokok ini bertumpu pada pakem heap: intip O(1), sisip dan hapus O(log n) dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 12: Sejarah perkembangan pemahaman tentang aplikasi (buffer, antrean)</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Array, Linked List, dan Deque" (Bidang Ilmu Komputer, cabang Algoritma dan Struktur Data, kelompok Struktur Data). Isi bab bergerak melalui mekanisme aplikasi (buffer, antrean) langkah demi langkah; Bukti, data, dan contoh pendukung aplikasi (buffer, antrean); Penerapan aplikasi (buffer, antrean) pada kasus nyata; Teknik pengukuran yang terkait dengan aplikasi (buffer, antrean). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan sejarah perkembangan pemahaman tentang aplikasi (buffer, antrean) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Mekanisme aplikasi (buffer, antrean) langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (buffer, antrean) secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang aplikasi (buffer, antrean). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok aplikasi (buffer tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme aplikasi (buffer dalam sejarah perkembangan pemahaman tentang aplikasi (buffer, antrean)</li>
    <li>Pokok antrean) langkah demi langkah pada subbab ini</li>
    <li>Kerangka: heap: intip O(1), sisip dan hapus O(log n); dimensi hitung terkait: stack LIFO: push dan pop O(1) di ujung sama</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aplikasi (buffer, antrean) sebagaimana dirumuskan pakem kelompok Struktur Data: heap: intip O(1), sisip dan hapus O(log n). Istilah penyusunnya — aplikasi (buffer; antrean) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam sejarah perkembangan pemahaman tentang aplikasi (buffer, antrean). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aplikasi (buffer, antrean) diringkas oleh pakem kelompok berikut: trie mengakses kata dalam O(L) panjang kata. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aplikasi (buffer, antrean) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aplikasi (buffer dari awal sampai akhir: rumusan soal, penerapan pakem union-find dengan kompresi jalur hampir konstan pada aplikasi (buffer, antrean), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aplikasi (buffer yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aplikasi (buffer, antrean) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini sejarah perkembangan pemahaman tentang aplikasi (buffer, antrean) dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung aplikasi (buffer, antrean)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, aplikasi (buffer, antrean) meletakkan bekal bagi seluruh rangkaian sejarah perkembangan pemahaman tentang aplikasi (buffer, antrean). Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung aplikasi (buffer, antrean)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Algoritma dan Struktur Data ditopang oleh pakem BST seimbang menjamin operasi O(log n); dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aplikasi (buffer, antrean) sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada aplikasi (buffer, antrean) rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam sejarah perkembangan pemahaman tentang aplikasi (buffer, antrean). Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem trie mengakses kata dalam O(L) panjang kata, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung aplikasi (buffer, antrean)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (buffer, antrean) secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang aplikasi (buffer, antrean). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai aplikasi (buffer — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam sejarah perkembangan pemahaman tentang aplikasi (buffer, antrean)</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung aplikasi (buffer pada subbab ini</li>
    <li>Kerangka: tabel hash rata-rata O(1), bergantung fungsi hash; dimensi hitung terkait: union-find dengan kompresi jalur hampir konstan</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi (buffer, antrean) dipahami mengikuti pakem kelompok Struktur Data — stack LIFO: push dan pop O(1) di ujung sama. Unsur istilah yang menyusunnya (aplikasi (buffer; antrean)) diurai lebih dulu, sebab kekeliruan pada sejarah perkembangan pemahaman tentang aplikasi (buffer, antrean) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi (buffer, antrean) bertumpu pada pakem kelompok ini: trie mengakses kata dalam O(L) panjang kata. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi (buffer, antrean) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi sejarah perkembangan pemahaman tentang aplikasi (buffer, antrean) diambil kasus yang memuat aplikasi (buffer, lalu aplikasi (buffer, antrean) dikerjakan mengikuti pakem tabel hash rata-rata O(1), bergantung fungsi hash sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi (buffer dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi (buffer, antrean) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini sejarah perkembangan pemahaman tentang aplikasi (buffer, antrean) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Mekanisme aplikasi (buffer, antrean) langkah demi langkah") dan subbab berikutnya ("Penerapan aplikasi (buffer, antrean) pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme aplikasi (buffer, antrean) langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, aplikasi (buffer, antrean) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan aplikasi (buffer, antrean) pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Algoritma dan Struktur Data, subbab ini menempati simpul yang menghubungkan sejarah perkembangan pemahaman tentang aplikasi (buffer, antrean) dengan pakem heap: intip O(1), sisip dan hapus O(log n); menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>C. Penerapan aplikasi (buffer, antrean) pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (buffer, antrean) secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang aplikasi (buffer, antrean). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok aplikasi (buffer tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan aplikasi (buffer dalam sejarah perkembangan pemahaman tentang aplikasi (buffer, antrean)</li>
    <li>Pokok antrean) pada kasus nyata pada subbab ini</li>
    <li>Kerangka: BST seimbang menjamin operasi O(log n); kerangka kerja terkait: heap: intip O(1), sisip dan hapus O(log n)</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aplikasi (buffer, antrean) sebagaimana dirumuskan pakem kelompok Struktur Data: BST seimbang menjamin operasi O(log n). Pembaca dikenalkan pada kosakata pokoknya — aplikasi (buffer; antrean) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di sejarah perkembangan pemahaman tentang aplikasi (buffer, antrean), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aplikasi (buffer, antrean) diringkas oleh pakem kelompok berikut: heap: intip O(1), sisip dan hapus O(log n). Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aplikasi (buffer, antrean) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aplikasi (buffer dari awal sampai akhir: rumusan soal, penerapan pakem stack LIFO: push dan pop O(1) di ujung sama pada aplikasi (buffer, antrean), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aplikasi (buffer yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aplikasi (buffer, antrean) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini sejarah perkembangan pemahaman tentang aplikasi (buffer, antrean) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung aplikasi (buffer, antrean)") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan aplikasi (buffer, antrean)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung aplikasi (buffer, antrean)" sebagai bekal masuk; tanpa bekal itu, aplikasi (buffer, antrean) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan aplikasi (buffer, antrean)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Algoritma dan Struktur Data ditopang oleh pakem union-find dengan kompresi jalur hampir konstan; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aplikasi (buffer, antrean) sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada aplikasi (buffer, antrean) rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam sejarah perkembangan pemahaman tentang aplikasi (buffer, antrean). Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem heap: intip O(1), sisip dan hapus O(log n), dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>D. Teknik pengukuran yang terkait dengan aplikasi (buffer, antrean)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (buffer, antrean) secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang aplikasi (buffer, antrean). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok aplikasi (buffer tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan aplikasi (buffer dalam sejarah perkembangan pemahaman tentang aplikasi (buffer, antrean)</li>
    <li>Pokok antrean) pada subbab ini</li>
    <li>Kerangka: trie mengakses kata dalam O(L) panjang kata; kerangka kerja terkait: stack LIFO: push dan pop O(1) di ujung sama</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aplikasi (buffer, antrean) sebagaimana dirumuskan pakem kelompok Struktur Data: BST seimbang menjamin operasi O(log n). Istilah penyusunnya — aplikasi (buffer; antrean) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam sejarah perkembangan pemahaman tentang aplikasi (buffer, antrean). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aplikasi (buffer, antrean) diringkas oleh pakem kelompok berikut: trie mengakses kata dalam O(L) panjang kata. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aplikasi (buffer, antrean) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aplikasi (buffer dari awal sampai akhir: rumusan soal, penerapan pakem heap: intip O(1), sisip dan hapus O(log n) pada aplikasi (buffer, antrean), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aplikasi (buffer yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aplikasi (buffer, antrean) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini sejarah perkembangan pemahaman tentang aplikasi (buffer, antrean) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Penerapan aplikasi (buffer, antrean) pada kasus nyata") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam aplikasi (buffer, antrean)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan aplikasi (buffer, antrean) pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, aplikasi (buffer, antrean) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam aplikasi (buffer, antrean)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Algoritma dan Struktur Data ditopang oleh pakem tabel hash rata-rata O(1), bergantung fungsi hash; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aplikasi (buffer, antrean) sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada aplikasi (buffer, antrean) rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam sejarah perkembangan pemahaman tentang aplikasi (buffer, antrean). Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem trie mengakses kata dalam O(L) panjang kata, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>E. Perbandingan dengan pendekatan lain dalam aplikasi (buffer, antrean)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (buffer, antrean) secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang aplikasi (buffer, antrean). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil aplikasi (buffer dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam aplikasi (buffer dalam sejarah perkembangan pemahaman tentang aplikasi (buffer, antrean)</li>
    <li>Pokok antrean) pada subbab ini</li>
    <li>Kerangka: heap: intip O(1), sisip dan hapus O(log n); dimensi hitung terkait: union-find dengan kompresi jalur hampir konstan</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi (buffer, antrean) dipahami mengikuti pakem kelompok Struktur Data — heap: intip O(1), sisip dan hapus O(log n). Istilah penyusunnya — aplikasi (buffer; antrean) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam sejarah perkembangan pemahaman tentang aplikasi (buffer, antrean). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi (buffer, antrean) bertumpu pada pakem kelompok ini: BST seimbang menjamin operasi O(log n). Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi (buffer, antrean) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi sejarah perkembangan pemahaman tentang aplikasi (buffer, antrean) diambil kasus yang memuat aplikasi (buffer, lalu aplikasi (buffer, antrean) dikerjakan mengikuti pakem tabel hash rata-rata O(1), bergantung fungsi hash sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi (buffer dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi (buffer, antrean) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini sejarah perkembangan pemahaman tentang aplikasi (buffer, antrean) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan aplikasi (buffer, antrean)") dan subbab berikutnya ("Sintesis sementara mengenai aplikasi (buffer, antrean)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan aplikasi (buffer, antrean)" sebagai bekal masuk; tanpa bekal itu, aplikasi (buffer, antrean) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai aplikasi (buffer, antrean)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Algoritma dan Struktur Data, subbab ini menempati simpul yang menghubungkan sejarah perkembangan pemahaman tentang aplikasi (buffer, antrean) dengan pakem trie mengakses kata dalam O(L) panjang kata; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>F. Sintesis sementara mengenai aplikasi (buffer, antrean)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (buffer, antrean) secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang aplikasi (buffer, antrean). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil aplikasi (buffer dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai aplikasi (buffer dalam sejarah perkembangan pemahaman tentang aplikasi (buffer, antrean)</li>
    <li>Pokok antrean) pada subbab ini</li>
    <li>Kerangka: tabel hash rata-rata O(1), bergantung fungsi hash; dimensi hitung terkait: heap: intip O(1), sisip dan hapus O(log n)</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi (buffer, antrean) dipahami mengikuti pakem kelompok Struktur Data — union-find dengan kompresi jalur hampir konstan. Pembaca dikenalkan pada kosakata pokoknya — aplikasi (buffer; antrean) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di sejarah perkembangan pemahaman tentang aplikasi (buffer, antrean), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi (buffer, antrean) bertumpu pada pakem kelompok ini: stack LIFO: push dan pop O(1) di ujung sama. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi (buffer, antrean) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi sejarah perkembangan pemahaman tentang aplikasi (buffer, antrean) diambil kasus yang memuat aplikasi (buffer, lalu aplikasi (buffer, antrean) dikerjakan mengikuti pakem tabel hash rata-rata O(1), bergantung fungsi hash sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi (buffer dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi (buffer, antrean) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam sejarah perkembangan pemahaman tentang aplikasi (buffer, antrean). Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam aplikasi (buffer, antrean)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Perbandingan dengan pendekatan lain dalam aplikasi (buffer, antrean)" sebagai bekal masuk; tanpa bekal itu, aplikasi (buffer, antrean) kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal sejarah perkembangan pemahaman tentang aplikasi (buffer, antrean) untuk dipakai pada bab berikutnya, "Perbandingan pendekatan dalam memahami array (statik, dinamis)". Dalam susunan cabang Algoritma dan Struktur Data, subbab ini menempati simpul yang menghubungkan sejarah perkembangan pemahaman tentang aplikasi (buffer, antrean) dengan pakem trie mengakses kata dalam O(L) panjang kata; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 13: Perbandingan pendekatan dalam memahami array (statik, dinamis)</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Array, Linked List, dan Deque" (Bidang Ilmu Komputer, cabang Algoritma dan Struktur Data, kelompok Struktur Data). Isi bab bergerak melalui pengertian array (statik, dinamis) dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar array (statik, dinamis); Bukti, data, dan contoh pendukung array (statik, dinamis); Penerapan array (statik, dinamis) pada kasus nyata. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan perbandingan pendekatan dalam memahami array (statik, dinamis) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian array (statik, dinamis) dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan array (statik, dinamis) secara tepat dalam rangkaian perbandingan pendekatan dalam memahami array (statik, dinamis). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai array (statik — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian array (statik dalam perbandingan pendekatan dalam memahami array (statik, dinamis)</li>
    <li>Pokok dinamis) pada subbab ini</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: tabel hash rata-rata O(1), bergantung fungsi hash; kerangka kerja terkait: heap: intip O(1), sisip dan hapus O(log n)</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: array (statik, dinamis) dipahami mengikuti pakem kelompok Struktur Data — trie mengakses kata dalam O(L) panjang kata. Unsur istilah yang menyusunnya (array (statik; dinamis)) diurai lebih dulu, sebab kekeliruan pada perbandingan pendekatan dalam memahami array (statik, dinamis) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada array (statik, dinamis) bertumpu pada pakem kelompok ini: union-find dengan kompresi jalur hampir konstan. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal array (statik, dinamis) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi perbandingan pendekatan dalam memahami array (statik, dinamis) diambil kasus yang memuat array (statik, lalu array (statik, dinamis) dikerjakan mengikuti pakem stack LIFO: push dan pop O(1) di ujung sama sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data array (statik dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga array (statik, dinamis) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam perbandingan pendekatan dalam memahami array (statik, dinamis). Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar array (statik, dinamis)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, array (statik, dinamis) meletakkan bekal bagi seluruh rangkaian perbandingan pendekatan dalam memahami array (statik, dinamis). Ke depan, hasilnya diteruskan ke "Besaran penentu dan hubungan dasar array (statik, dinamis)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Algoritma dan Struktur Data, subbab ini menempati simpul yang menghubungkan perbandingan pendekatan dalam memahami array (statik, dinamis) dengan pakem heap: intip O(1), sisip dan hapus O(log n); menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar array (statik, dinamis)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan array (statik, dinamis) secara tepat dalam rangkaian perbandingan pendekatan dalam memahami array (statik, dinamis). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil array (statik dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam perbandingan pendekatan dalam memahami array (statik, dinamis)</li>
    <li>Pokok hubungan dasar array (statik pada subbab ini</li>
    <li>Pokok dinamis) pada subbab ini</li>
    <li>Kerangka: tabel hash rata-rata O(1), bergantung fungsi hash; dimensi hitung terkait: BST seimbang menjamin operasi O(log n)</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: array (statik, dinamis) dipahami mengikuti pakem kelompok Struktur Data — stack LIFO: push dan pop O(1) di ujung sama. Pembaca dikenalkan pada kosakata pokoknya — array (statik; dinamis) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di perbandingan pendekatan dalam memahami array (statik, dinamis), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada array (statik, dinamis) bertumpu pada pakem kelompok ini: trie mengakses kata dalam O(L) panjang kata. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal array (statik, dinamis) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi perbandingan pendekatan dalam memahami array (statik, dinamis) diambil kasus yang memuat array (statik, lalu array (statik, dinamis) dikerjakan mengikuti pakem union-find dengan kompresi jalur hampir konstan sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data array (statik dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga array (statik, dinamis) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam perbandingan pendekatan dalam memahami array (statik, dinamis). Ruang subbab sebelumnya ("Pengertian array (statik, dinamis) dan kedudukannya dalam bab ini") dan subbab berikutnya ("Bukti, data, dan contoh pendukung array (statik, dinamis)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian array (statik, dinamis) dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, array (statik, dinamis) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung array (statik, dinamis)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Algoritma dan Struktur Data, subbab ini menempati simpul yang menghubungkan perbandingan pendekatan dalam memahami array (statik, dinamis) dengan pakem BST seimbang menjamin operasi O(log n); menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada array (statik, dinamis), kekeliruan khas pembaca adalah tertukar antara array (statik dan dinamis), serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>C. Bukti, data, dan contoh pendukung array (statik, dinamis)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan array (statik, dinamis) secara tepat dalam rangkaian perbandingan pendekatan dalam memahami array (statik, dinamis). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok array (statik tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam perbandingan pendekatan dalam memahami array (statik, dinamis)</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung array (statik pada subbab ini</li>
    <li>Kerangka: union-find dengan kompresi jalur hampir konstan; kerangka kerja terkait: BST seimbang menjamin operasi O(log n)</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: array (statik, dinamis) dipahami mengikuti pakem kelompok Struktur Data — trie mengakses kata dalam O(L) panjang kata. Unsur istilah yang menyusunnya (array (statik; dinamis)) diurai lebih dulu, sebab kekeliruan pada perbandingan pendekatan dalam memahami array (statik, dinamis) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada array (statik, dinamis) bertumpu pada pakem kelompok ini: union-find dengan kompresi jalur hampir konstan. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal array (statik, dinamis) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi perbandingan pendekatan dalam memahami array (statik, dinamis) diambil kasus yang memuat array (statik, lalu array (statik, dinamis) dikerjakan mengikuti pakem stack LIFO: push dan pop O(1) di ujung sama sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data array (statik dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga array (statik, dinamis) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini perbandingan pendekatan dalam memahami array (statik, dinamis) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar array (statik, dinamis)") dan subbab berikutnya ("Penerapan array (statik, dinamis) pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar array (statik, dinamis)" sebagai bekal masuk; tanpa bekal itu, array (statik, dinamis) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan array (statik, dinamis) pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Algoritma dan Struktur Data, subbab ini menempati simpul yang menghubungkan perbandingan pendekatan dalam memahami array (statik, dinamis) dengan pakem BST seimbang menjamin operasi O(log n); menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>D. Penerapan array (statik, dinamis) pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan array (statik, dinamis) secara tepat dalam rangkaian perbandingan pendekatan dalam memahami array (statik, dinamis). Pada akhir subbab, pembaca sanggup membedakan array (statik dari dinamis) dan memilih pendekatan yang tepat untuk masing-masing di dalam perbandingan pendekatan dalam memahami array (statik, dinamis).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan array (statik dalam perbandingan pendekatan dalam memahami array (statik, dinamis)</li>
    <li>Pokok dinamis) pada kasus nyata pada subbab ini</li>
    <li>Kerangka: tabel hash rata-rata O(1), bergantung fungsi hash; dimensi hitung terkait: stack LIFO: push dan pop O(1) di ujung sama</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah array (statik, dinamis), dibaca persis dalam pakem kelompok Struktur Data: BST seimbang menjamin operasi O(log n). Pembaca dikenalkan pada kosakata pokoknya — array (statik; dinamis) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di perbandingan pendekatan dalam memahami array (statik, dinamis), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: tabel hash rata-rata O(1), bergantung fungsi hash. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks array (statik, dinamis).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada array (statik, dinamis), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang perbandingan pendekatan dalam memahami array (statik, dinamis) yang memuat array (statik: diketahui dan ditanyakan ditulis lebih dulu, pakem heap: intip O(1), sisip dan hapus O(log n) diterapkan pada array (statik, dinamis) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada array (statik diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada array (statik, dinamis), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam perbandingan pendekatan dalam memahami array (statik, dinamis). Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung array (statik, dinamis)") dan subbab berikutnya ("Salah tafsir yang lazim mengenai array (statik, dinamis)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung array (statik, dinamis)" sebagai bekal masuk; tanpa bekal itu, array (statik, dinamis) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai array (statik, dinamis)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Algoritma dan Struktur Data, pokok ini bertumpu pada pakem stack LIFO: push dan pop O(1) di ujung sama dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada array (statik, dinamis) ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (tabel hash rata-rata O(1), bergantung fungsi hash); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>E. Salah tafsir yang lazim mengenai array (statik, dinamis)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan array (statik, dinamis) secara tepat dalam rangkaian perbandingan pendekatan dalam memahami array (statik, dinamis). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai array (statik — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai array (statik dalam perbandingan pendekatan dalam memahami array (statik, dinamis)</li>
    <li>Pokok dinamis) pada subbab ini</li>
    <li>Kerangka: heap: intip O(1), sisip dan hapus O(log n); dimensi hitung terkait: tabel hash rata-rata O(1), bergantung fungsi hash</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah array (statik, dinamis), dibaca persis dalam pakem kelompok Struktur Data: BST seimbang menjamin operasi O(log n). Unsur istilah yang menyusunnya (array (statik; dinamis)) diurai lebih dulu, sebab kekeliruan pada perbandingan pendekatan dalam memahami array (statik, dinamis) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: tabel hash rata-rata O(1), bergantung fungsi hash. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks array (statik, dinamis).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada array (statik, dinamis), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang perbandingan pendekatan dalam memahami array (statik, dinamis) yang memuat array (statik: diketahui dan ditanyakan ditulis lebih dulu, pakem union-find dengan kompresi jalur hampir konstan diterapkan pada array (statik, dinamis) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada array (statik diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada array (statik, dinamis), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini perbandingan pendekatan dalam memahami array (statik, dinamis) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Penerapan array (statik, dinamis) pada kasus nyata") dan subbab berikutnya ("Pertanyaan terbuka terkait array (statik, dinamis)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan array (statik, dinamis) pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, array (statik, dinamis) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait array (statik, dinamis)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Algoritma dan Struktur Data, pokok ini bertumpu pada pakem heap: intip O(1), sisip dan hapus O(log n) dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada array (statik, dinamis) ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (tabel hash rata-rata O(1), bergantung fungsi hash); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>F. Pertanyaan terbuka terkait array (statik, dinamis)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan array (statik, dinamis) secara tepat dalam rangkaian perbandingan pendekatan dalam memahami array (statik, dinamis). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil array (statik dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait array (statik dalam perbandingan pendekatan dalam memahami array (statik, dinamis)</li>
    <li>Pokok dinamis) pada subbab ini</li>
    <li>Kerangka: tabel hash rata-rata O(1), bergantung fungsi hash; dimensi hitung terkait: stack LIFO: push dan pop O(1) di ujung sama</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: array (statik, dinamis) dipahami mengikuti pakem kelompok Struktur Data — trie mengakses kata dalam O(L) panjang kata. Istilah penyusunnya — array (statik; dinamis) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam perbandingan pendekatan dalam memahami array (statik, dinamis). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada array (statik, dinamis) bertumpu pada pakem kelompok ini: tabel hash rata-rata O(1), bergantung fungsi hash. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal array (statik, dinamis) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi perbandingan pendekatan dalam memahami array (statik, dinamis) diambil kasus yang memuat array (statik, lalu array (statik, dinamis) dikerjakan mengikuti pakem BST seimbang menjamin operasi O(log n) sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data array (statik dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga array (statik, dinamis) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam perbandingan pendekatan dalam memahami array (statik, dinamis). Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai array (statik, dinamis)") dan subbab berikutnya ("Sejarah singkat pemahaman tentang array (statik, dinamis)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai array (statik, dinamis)" sebagai bekal masuk; tanpa bekal itu, array (statik, dinamis) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang array (statik, dinamis)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Algoritma dan Struktur Data, subbab ini menempati simpul yang menghubungkan perbandingan pendekatan dalam memahami array (statik, dinamis) dengan pakem stack LIFO: push dan pop O(1) di ujung sama; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>G. Sejarah singkat pemahaman tentang array (statik, dinamis)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan array (statik, dinamis) secara tepat dalam rangkaian perbandingan pendekatan dalam memahami array (statik, dinamis). Pada akhir subbab, pembaca sanggup membedakan array (statik dari dinamis) dan memilih pendekatan yang tepat untuk masing-masing di dalam perbandingan pendekatan dalam memahami array (statik, dinamis).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang array (statik dalam perbandingan pendekatan dalam memahami array (statik, dinamis)</li>
    <li>Pokok dinamis) pada subbab ini</li>
    <li>Kerangka: trie mengakses kata dalam O(L) panjang kata; dimensi hitung terkait: union-find dengan kompresi jalur hampir konstan</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah array (statik, dinamis), dibaca persis dalam pakem kelompok Struktur Data: BST seimbang menjamin operasi O(log n). Pembaca dikenalkan pada kosakata pokoknya — array (statik; dinamis) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di perbandingan pendekatan dalam memahami array (statik, dinamis), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: tabel hash rata-rata O(1), bergantung fungsi hash. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks array (statik, dinamis).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada array (statik, dinamis), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang perbandingan pendekatan dalam memahami array (statik, dinamis) yang memuat array (statik: diketahui dan ditanyakan ditulis lebih dulu, pakem union-find dengan kompresi jalur hampir konstan diterapkan pada array (statik, dinamis) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada array (statik diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada array (statik, dinamis), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam perbandingan pendekatan dalam memahami array (statik, dinamis). Ruang subbab sebelumnya ("Pertanyaan terbuka terkait array (statik, dinamis)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait array (statik, dinamis)" sebagai bekal masuk; tanpa bekal itu, array (statik, dinamis) kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal perbandingan pendekatan dalam memahami array (statik, dinamis) untuk dipakai pada bab berikutnya, "Deque". Pada peta cabang Algoritma dan Struktur Data, pokok ini bertumpu pada pakem trie mengakses kata dalam O(L) panjang kata dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 14: Deque</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Array, Linked List, dan Deque" (Bidang Ilmu Komputer, cabang Algoritma dan Struktur Data, kelompok Struktur Data). Isi bab bergerak melalui besaran penentu dan hubungan dasar deque; Batas keabsahan dan kegagalan model deque; Salah tafsir yang lazim mengenai deque; Pertanyaan terbuka terkait deque. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan deque sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar deque</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan deque secara tepat dalam rangkaian deque. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil deque dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam deque</li>
    <li>Pokok hubungan dasar deque pada subbab ini</li>
    <li>Kerangka: stack LIFO: push dan pop O(1) di ujung sama; dimensi hitung terkait: heap: intip O(1), sisip dan hapus O(log n)</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah deque, dibaca persis dalam pakem kelompok Struktur Data: stack LIFO: push dan pop O(1) di ujung sama. Unsur istilah yang menyusunnya (deque) diurai lebih dulu, sebab kekeliruan pada deque umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: trie mengakses kata dalam O(L) panjang kata. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks deque.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada deque, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang deque yang memuat deque: diketahui dan ditanyakan ditulis lebih dulu, pakem union-find dengan kompresi jalur hampir konstan diterapkan pada deque baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada deque diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada deque, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini deque dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Batas keabsahan dan kegagalan model deque") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, deque meletakkan bekal bagi seluruh rangkaian deque. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model deque", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Algoritma dan Struktur Data, pokok ini bertumpu pada pakem BST seimbang menjamin operasi O(log n) dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada deque ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (trie mengakses kata dalam O(L) panjang kata); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>B. Batas keabsahan dan kegagalan model deque</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan deque secara tepat dalam rangkaian deque. Pada akhir subbab, pembaca sanggup membedakan deque dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam deque.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam deque</li>
    <li>Pokok kegagalan model deque pada subbab ini</li>
    <li>Kerangka: stack LIFO: push dan pop O(1) di ujung sama; kerangka kerja terkait: heap: intip O(1), sisip dan hapus O(log n)</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti deque sebagaimana dirumuskan pakem kelompok Struktur Data: heap: intip O(1), sisip dan hapus O(log n). Istilah penyusunnya — deque — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam deque. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur deque diringkas oleh pakem kelompok berikut: BST seimbang menjamin operasi O(log n). Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi deque pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus deque dari awal sampai akhir: rumusan soal, penerapan pakem stack LIFO: push dan pop O(1) di ujung sama pada deque, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data deque yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang deque dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam deque. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar deque") dan subbab berikutnya ("Salah tafsir yang lazim mengenai deque") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar deque" sebagai bekal masuk; tanpa bekal itu, deque kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai deque", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Algoritma dan Struktur Data ditopang oleh pakem trie mengakses kata dalam O(L) panjang kata; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil deque sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>C. Salah tafsir yang lazim mengenai deque</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan deque secara tepat dalam rangkaian deque. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai deque — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai deque dalam deque</li>
    <li>Kerangka: union-find dengan kompresi jalur hampir konstan; kerangka kerja terkait: heap: intip O(1), sisip dan hapus O(log n)</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: deque dipahami mengikuti pakem kelompok Struktur Data — tabel hash rata-rata O(1), bergantung fungsi hash. Unsur istilah yang menyusunnya (deque) diurai lebih dulu, sebab kekeliruan pada deque umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada deque bertumpu pada pakem kelompok ini: union-find dengan kompresi jalur hampir konstan. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal deque dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi deque diambil kasus yang memuat deque, lalu deque dikerjakan mengikuti pakem heap: intip O(1), sisip dan hapus O(log n) sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data deque dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga deque harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam deque. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model deque") dan subbab berikutnya ("Pertanyaan terbuka terkait deque") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model deque" sebagai bekal masuk; tanpa bekal itu, deque kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait deque", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Algoritma dan Struktur Data, subbab ini menempati simpul yang menghubungkan deque dengan pakem BST seimbang menjamin operasi O(log n); menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada deque, kekeliruan khas pembaca adalah tertukar antara deque dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>D. Pertanyaan terbuka terkait deque</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan deque secara tepat dalam rangkaian deque. Pada akhir subbab, pembaca sanggup membedakan deque dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam deque.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait deque dalam deque</li>
    <li>Kerangka: trie mengakses kata dalam O(L) panjang kata; kerangka kerja terkait: union-find dengan kompresi jalur hampir konstan</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti deque sebagaimana dirumuskan pakem kelompok Struktur Data: tabel hash rata-rata O(1), bergantung fungsi hash. Unsur istilah yang menyusunnya (deque) diurai lebih dulu, sebab kekeliruan pada deque umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur deque diringkas oleh pakem kelompok berikut: union-find dengan kompresi jalur hampir konstan. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi deque pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus deque dari awal sampai akhir: rumusan soal, penerapan pakem trie mengakses kata dalam O(L) panjang kata pada deque, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data deque yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang deque dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini deque dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai deque") dan subbab berikutnya ("Sintesis sementara mengenai deque") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai deque" sebagai bekal masuk; tanpa bekal itu, deque kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai deque", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Algoritma dan Struktur Data ditopang oleh pakem heap: intip O(1), sisip dan hapus O(log n); dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil deque sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>E. Sintesis sementara mengenai deque</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan deque secara tepat dalam rangkaian deque. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai deque — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai deque dalam deque</li>
    <li>Kerangka: stack LIFO: push dan pop O(1) di ujung sama; dimensi hitung terkait: union-find dengan kompresi jalur hampir konstan</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti deque sebagaimana dirumuskan pakem kelompok Struktur Data: tabel hash rata-rata O(1), bergantung fungsi hash. Istilah penyusunnya — deque — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam deque. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur deque diringkas oleh pakem kelompok berikut: trie mengakses kata dalam O(L) panjang kata. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi deque pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus deque dari awal sampai akhir: rumusan soal, penerapan pakem stack LIFO: push dan pop O(1) di ujung sama pada deque, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data deque yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang deque dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam deque. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait deque") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait deque" sebagai bekal masuk; tanpa bekal itu, deque kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal deque untuk dipakai pada bab berikutnya, "Parameter penentu dan sensitivitasnya pada array (statik, dinamis)". Kedudukan subbab ini pada cabang Algoritma dan Struktur Data ditopang oleh pakem union-find dengan kompresi jalur hampir konstan; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil deque sebagai bahan mentahnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 15: Parameter penentu dan sensitivitasnya pada array (statik, dinamis)</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Array, Linked List, dan Deque" (Bidang Ilmu Komputer, cabang Algoritma dan Struktur Data, kelompok Struktur Data). Isi bab bergerak melalui pengertian array (statik, dinamis) dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar array (statik, dinamis); Mekanisme array (statik, dinamis) langkah demi langkah; Batas keabsahan dan kegagalan model array (statik, dinamis). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan parameter penentu dan sensitivitasnya pada array (statik, dinamis) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian array (statik, dinamis) dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan array (statik, dinamis) secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada array (statik, dinamis). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai array (statik — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian array (statik dalam parameter penentu dan sensitivitasnya pada array (statik, dinamis)</li>
    <li>Pokok dinamis) pada subbab ini</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: heap: intip O(1), sisip dan hapus O(log n); dimensi hitung terkait: tabel hash rata-rata O(1), bergantung fungsi hash</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah array (statik, dinamis), dibaca persis dalam pakem kelompok Struktur Data: trie mengakses kata dalam O(L) panjang kata. Istilah penyusunnya — array (statik; dinamis) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam parameter penentu dan sensitivitasnya pada array (statik, dinamis). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: BST seimbang menjamin operasi O(log n). Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks array (statik, dinamis).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada array (statik, dinamis), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang parameter penentu dan sensitivitasnya pada array (statik, dinamis) yang memuat array (statik: diketahui dan ditanyakan ditulis lebih dulu, pakem stack LIFO: push dan pop O(1) di ujung sama diterapkan pada array (statik, dinamis) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada array (statik diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada array (statik, dinamis), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam parameter penentu dan sensitivitasnya pada array (statik, dinamis). Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar array (statik, dinamis)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, array (statik, dinamis) meletakkan bekal bagi seluruh rangkaian parameter penentu dan sensitivitasnya pada array (statik, dinamis). Ke depan, hasilnya diteruskan ke "Besaran penentu dan hubungan dasar array (statik, dinamis)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Algoritma dan Struktur Data, pokok ini bertumpu pada pakem union-find dengan kompresi jalur hampir konstan dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar array (statik, dinamis)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan array (statik, dinamis) secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada array (statik, dinamis). Pada akhir subbab, pembaca sanggup membedakan array (statik dari dinamis) dan memilih pendekatan yang tepat untuk masing-masing di dalam parameter penentu dan sensitivitasnya pada array (statik, dinamis).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam parameter penentu dan sensitivitasnya pada array (statik, dinamis)</li>
    <li>Pokok hubungan dasar array (statik pada subbab ini</li>
    <li>Pokok dinamis) pada subbab ini</li>
    <li>Kerangka: stack LIFO: push dan pop O(1) di ujung sama; kerangka kerja terkait: union-find dengan kompresi jalur hampir konstan</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: array (statik, dinamis) dipahami mengikuti pakem kelompok Struktur Data — trie mengakses kata dalam O(L) panjang kata. Pembaca dikenalkan pada kosakata pokoknya — array (statik; dinamis) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di parameter penentu dan sensitivitasnya pada array (statik, dinamis), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada array (statik, dinamis) bertumpu pada pakem kelompok ini: heap: intip O(1), sisip dan hapus O(log n). Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal array (statik, dinamis) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi parameter penentu dan sensitivitasnya pada array (statik, dinamis) diambil kasus yang memuat array (statik, lalu array (statik, dinamis) dikerjakan mengikuti pakem union-find dengan kompresi jalur hampir konstan sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data array (statik dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga array (statik, dinamis) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam parameter penentu dan sensitivitasnya pada array (statik, dinamis). Ruang subbab sebelumnya ("Pengertian array (statik, dinamis) dan kedudukannya dalam bab ini") dan subbab berikutnya ("Mekanisme array (statik, dinamis) langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian array (statik, dinamis) dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, array (statik, dinamis) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Mekanisme array (statik, dinamis) langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Algoritma dan Struktur Data, subbab ini menempati simpul yang menghubungkan parameter penentu dan sensitivitasnya pada array (statik, dinamis) dengan pakem stack LIFO: push dan pop O(1) di ujung sama; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada array (statik, dinamis), kekeliruan khas pembaca adalah tertukar antara array (statik dan dinamis), serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>C. Mekanisme array (statik, dinamis) langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan array (statik, dinamis) secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada array (statik, dinamis). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai array (statik — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme array (statik dalam parameter penentu dan sensitivitasnya pada array (statik, dinamis)</li>
    <li>Pokok dinamis) langkah demi langkah pada subbab ini</li>
    <li>Kerangka: tabel hash rata-rata O(1), bergantung fungsi hash; kerangka kerja terkait: stack LIFO: push dan pop O(1) di ujung sama</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah array (statik, dinamis), dibaca persis dalam pakem kelompok Struktur Data: heap: intip O(1), sisip dan hapus O(log n). Pembaca dikenalkan pada kosakata pokoknya — array (statik; dinamis) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di parameter penentu dan sensitivitasnya pada array (statik, dinamis), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: trie mengakses kata dalam O(L) panjang kata. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks array (statik, dinamis).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada array (statik, dinamis), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang parameter penentu dan sensitivitasnya pada array (statik, dinamis) yang memuat array (statik: diketahui dan ditanyakan ditulis lebih dulu, pakem union-find dengan kompresi jalur hampir konstan diterapkan pada array (statik, dinamis) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada array (statik diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada array (statik, dinamis), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam parameter penentu dan sensitivitasnya pada array (statik, dinamis). Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar array (statik, dinamis)") dan subbab berikutnya ("Batas keabsahan dan kegagalan model array (statik, dinamis)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar array (statik, dinamis)" sebagai bekal masuk; tanpa bekal itu, array (statik, dinamis) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model array (statik, dinamis)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Algoritma dan Struktur Data, pokok ini bertumpu pada pakem stack LIFO: push dan pop O(1) di ujung sama dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada array (statik, dinamis) ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (trie mengakses kata dalam O(L) panjang kata); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>D. Batas keabsahan dan kegagalan model array (statik, dinamis)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan array (statik, dinamis) secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada array (statik, dinamis). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok array (statik tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam parameter penentu dan sensitivitasnya pada array (statik, dinamis)</li>
    <li>Pokok kegagalan model array (statik pada subbab ini</li>
    <li>Pokok dinamis) pada subbab ini</li>
    <li>Kerangka: BST seimbang menjamin operasi O(log n); dimensi hitung terkait: stack LIFO: push dan pop O(1) di ujung sama</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti array (statik, dinamis) sebagaimana dirumuskan pakem kelompok Struktur Data: heap: intip O(1), sisip dan hapus O(log n). Istilah penyusunnya — array (statik; dinamis) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam parameter penentu dan sensitivitasnya pada array (statik, dinamis). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur array (statik, dinamis) diringkas oleh pakem kelompok berikut: BST seimbang menjamin operasi O(log n). Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi array (statik, dinamis) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus array (statik dari awal sampai akhir: rumusan soal, penerapan pakem trie mengakses kata dalam O(L) panjang kata pada array (statik, dinamis), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data array (statik yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang array (statik, dinamis) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam parameter penentu dan sensitivitasnya pada array (statik, dinamis). Ruang subbab sebelumnya ("Mekanisme array (statik, dinamis) langkah demi langkah") dan subbab berikutnya ("Salah tafsir yang lazim mengenai array (statik, dinamis)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme array (statik, dinamis) langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, array (statik, dinamis) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai array (statik, dinamis)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Algoritma dan Struktur Data ditopang oleh pakem tabel hash rata-rata O(1), bergantung fungsi hash; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil array (statik, dinamis) sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>E. Salah tafsir yang lazim mengenai array (statik, dinamis)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan array (statik, dinamis) secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada array (statik, dinamis). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok array (statik tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai array (statik dalam parameter penentu dan sensitivitasnya pada array (statik, dinamis)</li>
    <li>Pokok dinamis) pada subbab ini</li>
    <li>Kerangka: stack LIFO: push dan pop O(1) di ujung sama; dimensi hitung terkait: heap: intip O(1), sisip dan hapus O(log n)</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: array (statik, dinamis) dipahami mengikuti pakem kelompok Struktur Data — tabel hash rata-rata O(1), bergantung fungsi hash. Pembaca dikenalkan pada kosakata pokoknya — array (statik; dinamis) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di parameter penentu dan sensitivitasnya pada array (statik, dinamis), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada array (statik, dinamis) bertumpu pada pakem kelompok ini: stack LIFO: push dan pop O(1) di ujung sama. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal array (statik, dinamis) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi parameter penentu dan sensitivitasnya pada array (statik, dinamis) diambil kasus yang memuat array (statik, lalu array (statik, dinamis) dikerjakan mengikuti pakem BST seimbang menjamin operasi O(log n) sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data array (statik dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga array (statik, dinamis) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini parameter penentu dan sensitivitasnya pada array (statik, dinamis) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model array (statik, dinamis)") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam array (statik, dinamis)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model array (statik, dinamis)" sebagai bekal masuk; tanpa bekal itu, array (statik, dinamis) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam array (statik, dinamis)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Algoritma dan Struktur Data, subbab ini menempati simpul yang menghubungkan parameter penentu dan sensitivitasnya pada array (statik, dinamis) dengan pakem heap: intip O(1), sisip dan hapus O(log n); menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada array (statik, dinamis), kekeliruan khas pembaca adalah tertukar antara array (statik dan dinamis), serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>F. Perbandingan dengan pendekatan lain dalam array (statik, dinamis)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan array (statik, dinamis) secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada array (statik, dinamis). Pada akhir subbab, pembaca sanggup membedakan array (statik dari dinamis) dan memilih pendekatan yang tepat untuk masing-masing di dalam parameter penentu dan sensitivitasnya pada array (statik, dinamis).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam array (statik dalam parameter penentu dan sensitivitasnya pada array (statik, dinamis)</li>
    <li>Pokok dinamis) pada subbab ini</li>
    <li>Kerangka: BST seimbang menjamin operasi O(log n); dimensi hitung terkait: tabel hash rata-rata O(1), bergantung fungsi hash</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah array (statik, dinamis), dibaca persis dalam pakem kelompok Struktur Data: trie mengakses kata dalam O(L) panjang kata. Istilah penyusunnya — array (statik; dinamis) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam parameter penentu dan sensitivitasnya pada array (statik, dinamis). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: tabel hash rata-rata O(1), bergantung fungsi hash. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks array (statik, dinamis).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada array (statik, dinamis), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang parameter penentu dan sensitivitasnya pada array (statik, dinamis) yang memuat array (statik: diketahui dan ditanyakan ditulis lebih dulu, pakem heap: intip O(1), sisip dan hapus O(log n) diterapkan pada array (statik, dinamis) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada array (statik diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada array (statik, dinamis), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam parameter penentu dan sensitivitasnya pada array (statik, dinamis). Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai array (statik, dinamis)") dan subbab berikutnya ("Sintesis sementara mengenai array (statik, dinamis)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai array (statik, dinamis)" sebagai bekal masuk; tanpa bekal itu, array (statik, dinamis) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai array (statik, dinamis)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Algoritma dan Struktur Data, pokok ini bertumpu pada pakem union-find dengan kompresi jalur hampir konstan dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>G. Sintesis sementara mengenai array (statik, dinamis)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan array (statik, dinamis) secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada array (statik, dinamis). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil array (statik dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai array (statik dalam parameter penentu dan sensitivitasnya pada array (statik, dinamis)</li>
    <li>Pokok dinamis) pada subbab ini</li>
    <li>Kerangka: union-find dengan kompresi jalur hampir konstan; kerangka kerja terkait: trie mengakses kata dalam O(L) panjang kata</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah array (statik, dinamis), dibaca persis dalam pakem kelompok Struktur Data: heap: intip O(1), sisip dan hapus O(log n). Pembaca dikenalkan pada kosakata pokoknya — array (statik; dinamis) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di parameter penentu dan sensitivitasnya pada array (statik, dinamis), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: union-find dengan kompresi jalur hampir konstan. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks array (statik, dinamis).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada array (statik, dinamis), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang parameter penentu dan sensitivitasnya pada array (statik, dinamis) yang memuat array (statik: diketahui dan ditanyakan ditulis lebih dulu, pakem trie mengakses kata dalam O(L) panjang kata diterapkan pada array (statik, dinamis) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada array (statik diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada array (statik, dinamis), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam parameter penentu dan sensitivitasnya pada array (statik, dinamis). Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam array (statik, dinamis)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Perbandingan dengan pendekatan lain dalam array (statik, dinamis)" sebagai bekal masuk; tanpa bekal itu, array (statik, dinamis) kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal parameter penentu dan sensitivitasnya pada array (statik, dinamis) untuk dipakai pada bab berikutnya, "Salah tafsir yang lazim tentang deque". Pada peta cabang Algoritma dan Struktur Data, pokok ini bertumpu pada pakem tabel hash rata-rata O(1), bergantung fungsi hash dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 16: Salah tafsir yang lazim tentang deque</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Array, Linked List, dan Deque" (Bidang Ilmu Komputer, cabang Algoritma dan Struktur Data, kelompok Struktur Data). Isi bab bergerak melalui pengertian deque dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar deque; Batas keabsahan dan kegagalan model deque; Pertanyaan terbuka terkait deque. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan salah tafsir yang lazim tentang deque sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian deque dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan deque secara tepat dalam rangkaian salah tafsir yang lazim tentang deque. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai deque — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian deque dalam salah tafsir yang lazim tentang deque</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: stack LIFO: push dan pop O(1) di ujung sama; dimensi hitung terkait: tabel hash rata-rata O(1), bergantung fungsi hash</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti deque sebagaimana dirumuskan pakem kelompok Struktur Data: tabel hash rata-rata O(1), bergantung fungsi hash. Pembaca dikenalkan pada kosakata pokoknya — deque — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di salah tafsir yang lazim tentang deque, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur deque diringkas oleh pakem kelompok berikut: stack LIFO: push dan pop O(1) di ujung sama. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi deque pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus deque dari awal sampai akhir: rumusan soal, penerapan pakem heap: intip O(1), sisip dan hapus O(log n) pada deque, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data deque yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang deque dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam salah tafsir yang lazim tentang deque. Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar deque") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, deque meletakkan bekal bagi seluruh rangkaian salah tafsir yang lazim tentang deque. Ke depan, hasilnya diteruskan ke "Besaran penentu dan hubungan dasar deque", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Algoritma dan Struktur Data ditopang oleh pakem union-find dengan kompresi jalur hampir konstan; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil deque sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar deque</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan deque secara tepat dalam rangkaian salah tafsir yang lazim tentang deque. Pada akhir subbab, pembaca sanggup membedakan deque dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam salah tafsir yang lazim tentang deque.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam salah tafsir yang lazim tentang deque</li>
    <li>Pokok hubungan dasar deque pada subbab ini</li>
    <li>Kerangka: stack LIFO: push dan pop O(1) di ujung sama; kerangka kerja terkait: tabel hash rata-rata O(1), bergantung fungsi hash</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah deque, dibaca persis dalam pakem kelompok Struktur Data: BST seimbang menjamin operasi O(log n). Unsur istilah yang menyusunnya (deque) diurai lebih dulu, sebab kekeliruan pada salah tafsir yang lazim tentang deque umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: trie mengakses kata dalam O(L) panjang kata. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks deque.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada deque, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang salah tafsir yang lazim tentang deque yang memuat deque: diketahui dan ditanyakan ditulis lebih dulu, pakem heap: intip O(1), sisip dan hapus O(log n) diterapkan pada deque baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada deque diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada deque, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam salah tafsir yang lazim tentang deque. Ruang subbab sebelumnya ("Pengertian deque dan kedudukannya dalam bab ini") dan subbab berikutnya ("Batas keabsahan dan kegagalan model deque") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian deque dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, deque kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model deque", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Algoritma dan Struktur Data, pokok ini bertumpu pada pakem stack LIFO: push dan pop O(1) di ujung sama dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada deque ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (trie mengakses kata dalam O(L) panjang kata); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>C. Batas keabsahan dan kegagalan model deque</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan deque secara tepat dalam rangkaian salah tafsir yang lazim tentang deque. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai deque — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam salah tafsir yang lazim tentang deque</li>
    <li>Pokok kegagalan model deque pada subbab ini</li>
    <li>Kerangka: BST seimbang menjamin operasi O(log n); kerangka kerja terkait: trie mengakses kata dalam O(L) panjang kata</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti deque sebagaimana dirumuskan pakem kelompok Struktur Data: union-find dengan kompresi jalur hampir konstan. Istilah penyusunnya — deque — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam salah tafsir yang lazim tentang deque. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur deque diringkas oleh pakem kelompok berikut: heap: intip O(1), sisip dan hapus O(log n). Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi deque pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus deque dari awal sampai akhir: rumusan soal, penerapan pakem BST seimbang menjamin operasi O(log n) pada deque, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data deque yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang deque dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini salah tafsir yang lazim tentang deque dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar deque") dan subbab berikutnya ("Pertanyaan terbuka terkait deque") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar deque" sebagai bekal masuk; tanpa bekal itu, deque kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait deque", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Algoritma dan Struktur Data ditopang oleh pakem stack LIFO: push dan pop O(1) di ujung sama; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil deque sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>D. Pertanyaan terbuka terkait deque</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan deque secara tepat dalam rangkaian salah tafsir yang lazim tentang deque. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok deque tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait deque dalam salah tafsir yang lazim tentang deque</li>
    <li>Kerangka: trie mengakses kata dalam O(L) panjang kata; kerangka kerja terkait: BST seimbang menjamin operasi O(log n)</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah deque, dibaca persis dalam pakem kelompok Struktur Data: trie mengakses kata dalam O(L) panjang kata. Unsur istilah yang menyusunnya (deque) diurai lebih dulu, sebab kekeliruan pada salah tafsir yang lazim tentang deque umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: tabel hash rata-rata O(1), bergantung fungsi hash. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks deque.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada deque, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang salah tafsir yang lazim tentang deque yang memuat deque: diketahui dan ditanyakan ditulis lebih dulu, pakem heap: intip O(1), sisip dan hapus O(log n) diterapkan pada deque baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada deque diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada deque, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam salah tafsir yang lazim tentang deque. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model deque") dan subbab berikutnya ("Sejarah singkat pemahaman tentang deque") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model deque" sebagai bekal masuk; tanpa bekal itu, deque kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang deque", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Algoritma dan Struktur Data, pokok ini bertumpu pada pakem union-find dengan kompresi jalur hampir konstan dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>E. Sejarah singkat pemahaman tentang deque</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan deque secara tepat dalam rangkaian salah tafsir yang lazim tentang deque. Pada akhir subbab, pembaca sanggup membedakan deque dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam salah tafsir yang lazim tentang deque.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang deque dalam salah tafsir yang lazim tentang deque</li>
    <li>Kerangka: tabel hash rata-rata O(1), bergantung fungsi hash; kerangka kerja terkait: stack LIFO: push dan pop O(1) di ujung sama</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: deque dipahami mengikuti pakem kelompok Struktur Data — stack LIFO: push dan pop O(1) di ujung sama. Istilah penyusunnya — deque — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam salah tafsir yang lazim tentang deque. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada deque bertumpu pada pakem kelompok ini: tabel hash rata-rata O(1), bergantung fungsi hash. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal deque dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi salah tafsir yang lazim tentang deque diambil kasus yang memuat deque, lalu deque dikerjakan mengikuti pakem BST seimbang menjamin operasi O(log n) sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data deque dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga deque harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam salah tafsir yang lazim tentang deque. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait deque") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan deque") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait deque" sebagai bekal masuk; tanpa bekal itu, deque kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan deque", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Algoritma dan Struktur Data, subbab ini menempati simpul yang menghubungkan salah tafsir yang lazim tentang deque dengan pakem trie mengakses kata dalam O(L) panjang kata; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>F. Teknik pengukuran yang terkait dengan deque</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan deque secara tepat dalam rangkaian salah tafsir yang lazim tentang deque. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai deque — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan deque dalam salah tafsir yang lazim tentang deque</li>
    <li>Kerangka: stack LIFO: push dan pop O(1) di ujung sama; kerangka kerja terkait: heap: intip O(1), sisip dan hapus O(log n)</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti deque sebagaimana dirumuskan pakem kelompok Struktur Data: union-find dengan kompresi jalur hampir konstan. Istilah penyusunnya — deque — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam salah tafsir yang lazim tentang deque. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur deque diringkas oleh pakem kelompok berikut: heap: intip O(1), sisip dan hapus O(log n). Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi deque pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus deque dari awal sampai akhir: rumusan soal, penerapan pakem trie mengakses kata dalam O(L) panjang kata pada deque, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data deque yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang deque dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam salah tafsir yang lazim tentang deque. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang deque") dan subbab berikutnya ("Sintesis sementara mengenai deque") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang deque" sebagai bekal masuk; tanpa bekal itu, deque kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai deque", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Algoritma dan Struktur Data ditopang oleh pakem tabel hash rata-rata O(1), bergantung fungsi hash; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil deque sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada deque rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam salah tafsir yang lazim tentang deque. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem heap: intip O(1), sisip dan hapus O(log n), dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>G. Sintesis sementara mengenai deque</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan deque secara tepat dalam rangkaian salah tafsir yang lazim tentang deque. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil deque dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai deque dalam salah tafsir yang lazim tentang deque</li>
    <li>Kerangka: tabel hash rata-rata O(1), bergantung fungsi hash; kerangka kerja terkait: heap: intip O(1), sisip dan hapus O(log n)</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti deque sebagaimana dirumuskan pakem kelompok Struktur Data: heap: intip O(1), sisip dan hapus O(log n). Pembaca dikenalkan pada kosakata pokoknya — deque — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di salah tafsir yang lazim tentang deque, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur deque diringkas oleh pakem kelompok berikut: tabel hash rata-rata O(1), bergantung fungsi hash. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi deque pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus deque dari awal sampai akhir: rumusan soal, penerapan pakem union-find dengan kompresi jalur hampir konstan pada deque, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data deque yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang deque dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam salah tafsir yang lazim tentang deque. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan deque") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan deque" sebagai bekal masuk; tanpa bekal itu, deque kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal salah tafsir yang lazim tentang deque untuk dipakai pada bab berikutnya, "Mekanisme di balik deque". Kedudukan subbab ini pada cabang Algoritma dan Struktur Data ditopang oleh pakem stack LIFO: push dan pop O(1) di ujung sama; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil deque sebagai bahan mentahnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 17: Mekanisme di balik deque</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Array, Linked List, dan Deque" (Bidang Ilmu Komputer, cabang Algoritma dan Struktur Data, kelompok Struktur Data). Isi bab bergerak melalui besaran penentu dan hubungan dasar deque; Bukti, data, dan contoh pendukung deque; Penerapan deque pada kasus nyata; Salah tafsir yang lazim mengenai deque. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan mekanisme di balik deque sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar deque</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan deque secara tepat dalam rangkaian mekanisme di balik deque. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil deque dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam mekanisme di balik deque</li>
    <li>Pokok hubungan dasar deque pada subbab ini</li>
    <li>Kerangka: trie mengakses kata dalam O(L) panjang kata; dimensi hitung terkait: tabel hash rata-rata O(1), bergantung fungsi hash</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: deque dipahami mengikuti pakem kelompok Struktur Data — union-find dengan kompresi jalur hampir konstan. Istilah penyusunnya — deque — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam mekanisme di balik deque. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada deque bertumpu pada pakem kelompok ini: trie mengakses kata dalam O(L) panjang kata. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal deque dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi mekanisme di balik deque diambil kasus yang memuat deque, lalu deque dikerjakan mengikuti pakem heap: intip O(1), sisip dan hapus O(log n) sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data deque dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga deque harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam mekanisme di balik deque. Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung deque") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, deque meletakkan bekal bagi seluruh rangkaian mekanisme di balik deque. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung deque", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Algoritma dan Struktur Data, subbab ini menempati simpul yang menghubungkan mekanisme di balik deque dengan pakem stack LIFO: push dan pop O(1) di ujung sama; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada deque, kekeliruan khas pembaca adalah tertukar antara deque dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung deque</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan deque secara tepat dalam rangkaian mekanisme di balik deque. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil deque dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam mekanisme di balik deque</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung deque pada subbab ini</li>
    <li>Kerangka: heap: intip O(1), sisip dan hapus O(log n); kerangka kerja terkait: trie mengakses kata dalam O(L) panjang kata</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: deque dipahami mengikuti pakem kelompok Struktur Data — BST seimbang menjamin operasi O(log n). Istilah penyusunnya — deque — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam mekanisme di balik deque. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada deque bertumpu pada pakem kelompok ini: heap: intip O(1), sisip dan hapus O(log n). Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal deque dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi mekanisme di balik deque diambil kasus yang memuat deque, lalu deque dikerjakan mengikuti pakem tabel hash rata-rata O(1), bergantung fungsi hash sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data deque dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga deque harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam mekanisme di balik deque. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar deque") dan subbab berikutnya ("Penerapan deque pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar deque" sebagai bekal masuk; tanpa bekal itu, deque kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan deque pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Algoritma dan Struktur Data, subbab ini menempati simpul yang menghubungkan mekanisme di balik deque dengan pakem stack LIFO: push dan pop O(1) di ujung sama; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>C. Penerapan deque pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan deque secara tepat dalam rangkaian mekanisme di balik deque. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil deque dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan deque pada kasus nyata dalam mekanisme di balik deque</li>
    <li>Kerangka: tabel hash rata-rata O(1), bergantung fungsi hash; kerangka kerja terkait: union-find dengan kompresi jalur hampir konstan</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti deque sebagaimana dirumuskan pakem kelompok Struktur Data: stack LIFO: push dan pop O(1) di ujung sama. Unsur istilah yang menyusunnya (deque) diurai lebih dulu, sebab kekeliruan pada mekanisme di balik deque umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur deque diringkas oleh pakem kelompok berikut: union-find dengan kompresi jalur hampir konstan. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi deque pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus deque dari awal sampai akhir: rumusan soal, penerapan pakem tabel hash rata-rata O(1), bergantung fungsi hash pada deque, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data deque yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang deque dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam mekanisme di balik deque. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung deque") dan subbab berikutnya ("Salah tafsir yang lazim mengenai deque") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung deque" sebagai bekal masuk; tanpa bekal itu, deque kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai deque", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Algoritma dan Struktur Data ditopang oleh pakem trie mengakses kata dalam O(L) panjang kata; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil deque sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada deque rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam mekanisme di balik deque. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem union-find dengan kompresi jalur hampir konstan, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>D. Salah tafsir yang lazim mengenai deque</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan deque secara tepat dalam rangkaian mekanisme di balik deque. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai deque — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai deque dalam mekanisme di balik deque</li>
    <li>Kerangka: trie mengakses kata dalam O(L) panjang kata; kerangka kerja terkait: BST seimbang menjamin operasi O(log n)</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti deque sebagaimana dirumuskan pakem kelompok Struktur Data: heap: intip O(1), sisip dan hapus O(log n). Istilah penyusunnya — deque — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam mekanisme di balik deque. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur deque diringkas oleh pakem kelompok berikut: trie mengakses kata dalam O(L) panjang kata. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi deque pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus deque dari awal sampai akhir: rumusan soal, penerapan pakem tabel hash rata-rata O(1), bergantung fungsi hash pada deque, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data deque yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang deque dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam mekanisme di balik deque. Ruang subbab sebelumnya ("Penerapan deque pada kasus nyata") dan subbab berikutnya ("Sintesis sementara mengenai deque") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan deque pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, deque kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai deque", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Algoritma dan Struktur Data ditopang oleh pakem stack LIFO: push dan pop O(1) di ujung sama; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil deque sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada deque rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam mekanisme di balik deque. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem trie mengakses kata dalam O(L) panjang kata, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>E. Sintesis sementara mengenai deque</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan deque secara tepat dalam rangkaian mekanisme di balik deque. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai deque — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai deque dalam mekanisme di balik deque</li>
    <li>Kerangka: union-find dengan kompresi jalur hampir konstan; kerangka kerja terkait: trie mengakses kata dalam O(L) panjang kata</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah deque, dibaca persis dalam pakem kelompok Struktur Data: trie mengakses kata dalam O(L) panjang kata. Unsur istilah yang menyusunnya (deque) diurai lebih dulu, sebab kekeliruan pada mekanisme di balik deque umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: union-find dengan kompresi jalur hampir konstan. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks deque.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada deque, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang mekanisme di balik deque yang memuat deque: diketahui dan ditanyakan ditulis lebih dulu, pakem stack LIFO: push dan pop O(1) di ujung sama diterapkan pada deque baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada deque diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada deque, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam mekanisme di balik deque. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai deque") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai deque" sebagai bekal masuk; tanpa bekal itu, deque kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal mekanisme di balik deque untuk dipakai pada bab berikutnya, "Studi kasus: deque pada sistem nyata". Pada peta cabang Algoritma dan Struktur Data, pokok ini bertumpu pada pakem tabel hash rata-rata O(1), bergantung fungsi hash dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 18: Studi kasus: deque pada sistem nyata</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Array, Linked List, dan Deque" (Bidang Ilmu Komputer, cabang Algoritma dan Struktur Data, kelompok Struktur Data). Isi bab bergerak melalui pengertian deque dan kedudukannya dalam bab ini; Mekanisme deque langkah demi langkah; Salah tafsir yang lazim mengenai deque; Sejarah singkat pemahaman tentang deque. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan studi kasus: deque pada sistem nyata sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian deque dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan deque secara tepat dalam rangkaian studi kasus: deque pada sistem nyata. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok deque tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian deque dalam studi kasus: deque pada sistem nyata</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: heap: intip O(1), sisip dan hapus O(log n); dimensi hitung terkait: BST seimbang menjamin operasi O(log n)</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti deque sebagaimana dirumuskan pakem kelompok Struktur Data: stack LIFO: push dan pop O(1) di ujung sama. Istilah penyusunnya — deque — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam studi kasus: deque pada sistem nyata. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur deque diringkas oleh pakem kelompok berikut: BST seimbang menjamin operasi O(log n). Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi deque pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus deque dari awal sampai akhir: rumusan soal, penerapan pakem trie mengakses kata dalam O(L) panjang kata pada deque, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data deque yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang deque dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam studi kasus: deque pada sistem nyata. Ruang subbab berikutnya ("Mekanisme deque langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, deque meletakkan bekal bagi seluruh rangkaian studi kasus: deque pada sistem nyata. Ke depan, hasilnya diteruskan ke "Mekanisme deque langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Algoritma dan Struktur Data ditopang oleh pakem heap: intip O(1), sisip dan hapus O(log n); dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil deque sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>B. Mekanisme deque langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan deque secara tepat dalam rangkaian studi kasus: deque pada sistem nyata. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai deque — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme deque langkah demi langkah dalam studi kasus: deque pada sistem nyata</li>
    <li>Kerangka: stack LIFO: push dan pop O(1) di ujung sama; kerangka kerja terkait: heap: intip O(1), sisip dan hapus O(log n)</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti deque sebagaimana dirumuskan pakem kelompok Struktur Data: union-find dengan kompresi jalur hampir konstan. Unsur istilah yang menyusunnya (deque) diurai lebih dulu, sebab kekeliruan pada studi kasus: deque pada sistem nyata umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur deque diringkas oleh pakem kelompok berikut: stack LIFO: push dan pop O(1) di ujung sama. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi deque pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus deque dari awal sampai akhir: rumusan soal, penerapan pakem heap: intip O(1), sisip dan hapus O(log n) pada deque, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data deque yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang deque dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam studi kasus: deque pada sistem nyata. Ruang subbab sebelumnya ("Pengertian deque dan kedudukannya dalam bab ini") dan subbab berikutnya ("Salah tafsir yang lazim mengenai deque") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian deque dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, deque kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai deque", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Algoritma dan Struktur Data ditopang oleh pakem tabel hash rata-rata O(1), bergantung fungsi hash; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil deque sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada deque rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam studi kasus: deque pada sistem nyata. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem stack LIFO: push dan pop O(1) di ujung sama, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>C. Salah tafsir yang lazim mengenai deque</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan deque secara tepat dalam rangkaian studi kasus: deque pada sistem nyata. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok deque tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai deque dalam studi kasus: deque pada sistem nyata</li>
    <li>Kerangka: union-find dengan kompresi jalur hampir konstan; kerangka kerja terkait: heap: intip O(1), sisip dan hapus O(log n)</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah deque, dibaca persis dalam pakem kelompok Struktur Data: union-find dengan kompresi jalur hampir konstan. Pembaca dikenalkan pada kosakata pokoknya — deque — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di studi kasus: deque pada sistem nyata, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: tabel hash rata-rata O(1), bergantung fungsi hash. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks deque.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada deque, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang studi kasus: deque pada sistem nyata yang memuat deque: diketahui dan ditanyakan ditulis lebih dulu, pakem BST seimbang menjamin operasi O(log n) diterapkan pada deque baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada deque diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada deque, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam studi kasus: deque pada sistem nyata. Ruang subbab sebelumnya ("Mekanisme deque langkah demi langkah") dan subbab berikutnya ("Sejarah singkat pemahaman tentang deque") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme deque langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, deque kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang deque", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Algoritma dan Struktur Data, pokok ini bertumpu pada pakem stack LIFO: push dan pop O(1) di ujung sama dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada deque ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (tabel hash rata-rata O(1), bergantung fungsi hash); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>D. Sejarah singkat pemahaman tentang deque</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan deque secara tepat dalam rangkaian studi kasus: deque pada sistem nyata. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil deque dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang deque dalam studi kasus: deque pada sistem nyata</li>
    <li>Kerangka: BST seimbang menjamin operasi O(log n); dimensi hitung terkait: tabel hash rata-rata O(1), bergantung fungsi hash</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah deque, dibaca persis dalam pakem kelompok Struktur Data: tabel hash rata-rata O(1), bergantung fungsi hash. Unsur istilah yang menyusunnya (deque) diurai lebih dulu, sebab kekeliruan pada studi kasus: deque pada sistem nyata umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: union-find dengan kompresi jalur hampir konstan. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks deque.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada deque, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang studi kasus: deque pada sistem nyata yang memuat deque: diketahui dan ditanyakan ditulis lebih dulu, pakem trie mengakses kata dalam O(L) panjang kata diterapkan pada deque baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada deque diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada deque, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini studi kasus: deque pada sistem nyata dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai deque") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam deque") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai deque" sebagai bekal masuk; tanpa bekal itu, deque kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam deque", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Algoritma dan Struktur Data, pokok ini bertumpu pada pakem heap: intip O(1), sisip dan hapus O(log n) dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>E. Perbandingan dengan pendekatan lain dalam deque</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan deque secara tepat dalam rangkaian studi kasus: deque pada sistem nyata. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil deque dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam deque dalam studi kasus: deque pada sistem nyata</li>
    <li>Kerangka: union-find dengan kompresi jalur hampir konstan; kerangka kerja terkait: tabel hash rata-rata O(1), bergantung fungsi hash</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: deque dipahami mengikuti pakem kelompok Struktur Data — BST seimbang menjamin operasi O(log n). Istilah penyusunnya — deque — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam studi kasus: deque pada sistem nyata. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada deque bertumpu pada pakem kelompok ini: tabel hash rata-rata O(1), bergantung fungsi hash. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal deque dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi studi kasus: deque pada sistem nyata diambil kasus yang memuat deque, lalu deque dikerjakan mengikuti pakem trie mengakses kata dalam O(L) panjang kata sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data deque dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga deque harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam studi kasus: deque pada sistem nyata. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang deque") dan subbab berikutnya ("Sintesis sementara mengenai deque") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang deque" sebagai bekal masuk; tanpa bekal itu, deque kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai deque", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Algoritma dan Struktur Data, subbab ini menempati simpul yang menghubungkan studi kasus: deque pada sistem nyata dengan pakem stack LIFO: push dan pop O(1) di ujung sama; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>F. Sintesis sementara mengenai deque</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan deque secara tepat dalam rangkaian studi kasus: deque pada sistem nyata. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai deque — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai deque dalam studi kasus: deque pada sistem nyata</li>
    <li>Kerangka: stack LIFO: push dan pop O(1) di ujung sama; kerangka kerja terkait: heap: intip O(1), sisip dan hapus O(log n)</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti deque sebagaimana dirumuskan pakem kelompok Struktur Data: BST seimbang menjamin operasi O(log n). Istilah penyusunnya — deque — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam studi kasus: deque pada sistem nyata. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur deque diringkas oleh pakem kelompok berikut: tabel hash rata-rata O(1), bergantung fungsi hash. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi deque pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus deque dari awal sampai akhir: rumusan soal, penerapan pakem heap: intip O(1), sisip dan hapus O(log n) pada deque, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data deque yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang deque dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam studi kasus: deque pada sistem nyata. Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam deque") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Perbandingan dengan pendekatan lain dalam deque" sebagai bekal masuk; tanpa bekal itu, deque kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal studi kasus: deque pada sistem nyata untuk dipakai pada bab berikutnya, "Sintesis dan pertanyaan terbuka: array, Linked List, dan Deque". Kedudukan subbab ini pada cabang Algoritma dan Struktur Data ditopang oleh pakem trie mengakses kata dalam O(L) panjang kata; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil deque sebagai bahan mentahnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 19: Sintesis dan pertanyaan terbuka: array, Linked List, dan Deque</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Array, Linked List, dan Deque" (Bidang Ilmu Komputer, cabang Algoritma dan Struktur Data, kelompok Struktur Data). Isi bab bergerak melalui pengertian sintesis dan pertanyaan terbuka buku ini dan kedudukannya dalam bab ini; Mekanisme sintesis dan pertanyaan terbuka buku ini langkah demi langkah; Bukti, data, dan contoh pendukung sintesis dan pertanyaan terbuka buku ini; Batas keabsahan dan kegagalan model sintesis dan pertanyaan terbuka buku ini. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan sintesis dan pertanyaan terbuka: array, Linked List, dan Deque sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian sintesis dan pertanyaan terbuka buku ini dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: array, Linked List, dan Deque. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok sintesis tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian sintesis dalam sintesis dan pertanyaan terbuka: array, Linked List, dan Deque</li>
    <li>Pokok pertanyaan terbuka buku ini pada subbab ini</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: union-find dengan kompresi jalur hampir konstan; kerangka kerja terkait: tabel hash rata-rata O(1), bergantung fungsi hash</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti sintesis dan pertanyaan terbuka buku ini sebagaimana dirumuskan pakem kelompok Struktur Data: heap: intip O(1), sisip dan hapus O(log n). Istilah penyusunnya — sintesis; pertanyaan terbuka buku ini — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam sintesis dan pertanyaan terbuka: array, Linked List, dan Deque. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur sintesis dan pertanyaan terbuka buku ini diringkas oleh pakem kelompok berikut: union-find dengan kompresi jalur hampir konstan. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi sintesis dan pertanyaan terbuka buku ini pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus sintesis dari awal sampai akhir: rumusan soal, penerapan pakem tabel hash rata-rata O(1), bergantung fungsi hash pada sintesis dan pertanyaan terbuka buku ini, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data sintesis yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang sintesis dan pertanyaan terbuka buku ini dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam sintesis dan pertanyaan terbuka: array, Linked List, dan Deque. Ruang subbab berikutnya ("Mekanisme sintesis dan pertanyaan terbuka buku ini langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, sintesis dan pertanyaan terbuka buku ini meletakkan bekal bagi seluruh rangkaian sintesis dan pertanyaan terbuka: array, Linked List, dan Deque. Ke depan, hasilnya diteruskan ke "Mekanisme sintesis dan pertanyaan terbuka buku ini langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Algoritma dan Struktur Data ditopang oleh pakem stack LIFO: push dan pop O(1) di ujung sama; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil sintesis dan pertanyaan terbuka buku ini sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>B. Mekanisme sintesis dan pertanyaan terbuka buku ini langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: array, Linked List, dan Deque. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai sintesis — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme sintesis dalam sintesis dan pertanyaan terbuka: array, Linked List, dan Deque</li>
    <li>Pokok pertanyaan terbuka buku ini langkah demi langkah pada subbab ini</li>
    <li>Kerangka: union-find dengan kompresi jalur hampir konstan; dimensi hitung terkait: BST seimbang menjamin operasi O(log n)</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti sintesis dan pertanyaan terbuka buku ini sebagaimana dirumuskan pakem kelompok Struktur Data: trie mengakses kata dalam O(L) panjang kata. Pembaca dikenalkan pada kosakata pokoknya — sintesis; pertanyaan terbuka buku ini — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di sintesis dan pertanyaan terbuka: array, Linked List, dan Deque, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur sintesis dan pertanyaan terbuka buku ini diringkas oleh pakem kelompok berikut: tabel hash rata-rata O(1), bergantung fungsi hash. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi sintesis dan pertanyaan terbuka buku ini pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus sintesis dari awal sampai akhir: rumusan soal, penerapan pakem BST seimbang menjamin operasi O(log n) pada sintesis dan pertanyaan terbuka buku ini, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data sintesis yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang sintesis dan pertanyaan terbuka buku ini dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam sintesis dan pertanyaan terbuka: array, Linked List, dan Deque. Ruang subbab sebelumnya ("Pengertian sintesis dan pertanyaan terbuka buku ini dan kedudukannya dalam bab ini") dan subbab berikutnya ("Bukti, data, dan contoh pendukung sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian sintesis dan pertanyaan terbuka buku ini dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, sintesis dan pertanyaan terbuka buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung sintesis dan pertanyaan terbuka buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Algoritma dan Struktur Data ditopang oleh pakem stack LIFO: push dan pop O(1) di ujung sama; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil sintesis dan pertanyaan terbuka buku ini sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada sintesis dan pertanyaan terbuka buku ini rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam sintesis dan pertanyaan terbuka: array, Linked List, dan Deque. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem tabel hash rata-rata O(1), bergantung fungsi hash, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>C. Bukti, data, dan contoh pendukung sintesis dan pertanyaan terbuka buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: array, Linked List, dan Deque. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai sintesis — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam sintesis dan pertanyaan terbuka: array, Linked List, dan Deque</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung sintesis pada subbab ini</li>
    <li>Kerangka: trie mengakses kata dalam O(L) panjang kata; dimensi hitung terkait: union-find dengan kompresi jalur hampir konstan</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: sintesis dan pertanyaan terbuka buku ini dipahami mengikuti pakem kelompok Struktur Data — BST seimbang menjamin operasi O(log n). Pembaca dikenalkan pada kosakata pokoknya — sintesis; pertanyaan terbuka buku ini — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di sintesis dan pertanyaan terbuka: array, Linked List, dan Deque, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada sintesis dan pertanyaan terbuka buku ini bertumpu pada pakem kelompok ini: union-find dengan kompresi jalur hampir konstan. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal sintesis dan pertanyaan terbuka buku ini dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi sintesis dan pertanyaan terbuka: array, Linked List, dan Deque diambil kasus yang memuat sintesis, lalu sintesis dan pertanyaan terbuka buku ini dikerjakan mengikuti pakem tabel hash rata-rata O(1), bergantung fungsi hash sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data sintesis dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga sintesis dan pertanyaan terbuka buku ini harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini sintesis dan pertanyaan terbuka: array, Linked List, dan Deque dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Mekanisme sintesis dan pertanyaan terbuka buku ini langkah demi langkah") dan subbab berikutnya ("Batas keabsahan dan kegagalan model sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme sintesis dan pertanyaan terbuka buku ini langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, sintesis dan pertanyaan terbuka buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model sintesis dan pertanyaan terbuka buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Algoritma dan Struktur Data, subbab ini menempati simpul yang menghubungkan sintesis dan pertanyaan terbuka: array, Linked List, dan Deque dengan pakem trie mengakses kata dalam O(L) panjang kata; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>D. Batas keabsahan dan kegagalan model sintesis dan pertanyaan terbuka buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: array, Linked List, dan Deque. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok sintesis tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam sintesis dan pertanyaan terbuka: array, Linked List, dan Deque</li>
    <li>Pokok kegagalan model sintesis pada subbab ini</li>
    <li>Pokok pertanyaan terbuka buku ini pada subbab ini</li>
    <li>Kerangka: trie mengakses kata dalam O(L) panjang kata; kerangka kerja terkait: union-find dengan kompresi jalur hampir konstan</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: sintesis dan pertanyaan terbuka buku ini dipahami mengikuti pakem kelompok Struktur Data — BST seimbang menjamin operasi O(log n). Istilah penyusunnya — sintesis; pertanyaan terbuka buku ini — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam sintesis dan pertanyaan terbuka: array, Linked List, dan Deque. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada sintesis dan pertanyaan terbuka buku ini bertumpu pada pakem kelompok ini: heap: intip O(1), sisip dan hapus O(log n). Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal sintesis dan pertanyaan terbuka buku ini dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi sintesis dan pertanyaan terbuka: array, Linked List, dan Deque diambil kasus yang memuat sintesis, lalu sintesis dan pertanyaan terbuka buku ini dikerjakan mengikuti pakem trie mengakses kata dalam O(L) panjang kata sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data sintesis dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga sintesis dan pertanyaan terbuka buku ini harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam sintesis dan pertanyaan terbuka: array, Linked List, dan Deque. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung sintesis dan pertanyaan terbuka buku ini") dan subbab berikutnya ("Salah tafsir yang lazim mengenai sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung sintesis dan pertanyaan terbuka buku ini" sebagai bekal masuk; tanpa bekal itu, sintesis dan pertanyaan terbuka buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai sintesis dan pertanyaan terbuka buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Algoritma dan Struktur Data, subbab ini menempati simpul yang menghubungkan sintesis dan pertanyaan terbuka: array, Linked List, dan Deque dengan pakem union-find dengan kompresi jalur hampir konstan; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>E. Salah tafsir yang lazim mengenai sintesis dan pertanyaan terbuka buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: array, Linked List, dan Deque. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai sintesis — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai sintesis dalam sintesis dan pertanyaan terbuka: array, Linked List, dan Deque</li>
    <li>Pokok pertanyaan terbuka buku ini pada subbab ini</li>
    <li>Kerangka: BST seimbang menjamin operasi O(log n); kerangka kerja terkait: heap: intip O(1), sisip dan hapus O(log n)</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah sintesis dan pertanyaan terbuka buku ini, dibaca persis dalam pakem kelompok Struktur Data: union-find dengan kompresi jalur hampir konstan. Pembaca dikenalkan pada kosakata pokoknya — sintesis; pertanyaan terbuka buku ini — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di sintesis dan pertanyaan terbuka: array, Linked List, dan Deque, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: trie mengakses kata dalam O(L) panjang kata. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks sintesis dan pertanyaan terbuka buku ini.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada sintesis dan pertanyaan terbuka buku ini, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang sintesis dan pertanyaan terbuka: array, Linked List, dan Deque yang memuat sintesis: diketahui dan ditanyakan ditulis lebih dulu, pakem BST seimbang menjamin operasi O(log n) diterapkan pada sintesis dan pertanyaan terbuka buku ini baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada sintesis diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada sintesis dan pertanyaan terbuka buku ini, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam sintesis dan pertanyaan terbuka: array, Linked List, dan Deque. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model sintesis dan pertanyaan terbuka buku ini") dan subbab berikutnya ("Pertanyaan terbuka terkait sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model sintesis dan pertanyaan terbuka buku ini" sebagai bekal masuk; tanpa bekal itu, sintesis dan pertanyaan terbuka buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait sintesis dan pertanyaan terbuka buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Algoritma dan Struktur Data, pokok ini bertumpu pada pakem heap: intip O(1), sisip dan hapus O(log n) dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada sintesis dan pertanyaan terbuka buku ini ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (trie mengakses kata dalam O(L) panjang kata); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>F. Pertanyaan terbuka terkait sintesis dan pertanyaan terbuka buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: array, Linked List, dan Deque. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil sintesis dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait sintesis dalam sintesis dan pertanyaan terbuka: array, Linked List, dan Deque</li>
    <li>Pokok pertanyaan terbuka buku ini pada subbab ini</li>
    <li>Kerangka: tabel hash rata-rata O(1), bergantung fungsi hash; dimensi hitung terkait: BST seimbang menjamin operasi O(log n)</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: sintesis dan pertanyaan terbuka buku ini dipahami mengikuti pakem kelompok Struktur Data — union-find dengan kompresi jalur hampir konstan. Unsur istilah yang menyusunnya (sintesis; pertanyaan terbuka buku ini) diurai lebih dulu, sebab kekeliruan pada sintesis dan pertanyaan terbuka: array, Linked List, dan Deque umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada sintesis dan pertanyaan terbuka buku ini bertumpu pada pakem kelompok ini: trie mengakses kata dalam O(L) panjang kata. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal sintesis dan pertanyaan terbuka buku ini dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi sintesis dan pertanyaan terbuka: array, Linked List, dan Deque diambil kasus yang memuat sintesis, lalu sintesis dan pertanyaan terbuka buku ini dikerjakan mengikuti pakem stack LIFO: push dan pop O(1) di ujung sama sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data sintesis dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga sintesis dan pertanyaan terbuka buku ini harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini sintesis dan pertanyaan terbuka: array, Linked List, dan Deque dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai sintesis dan pertanyaan terbuka buku ini" sebagai bekal masuk; tanpa bekal itu, sintesis dan pertanyaan terbuka buku ini kehilangan titik berangkatnya. Sebagai subbab penutup, pokok ini menjadi bekal akhir buku dan jembatan ke buku lain dalam kelompok Struktur Data. Dalam susunan cabang Algoritma dan Struktur Data, subbab ini menempati simpul yang menghubungkan sintesis dan pertanyaan terbuka: array, Linked List, dan Deque dengan pakem tabel hash rata-rata O(1), bergantung fungsi hash; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>
