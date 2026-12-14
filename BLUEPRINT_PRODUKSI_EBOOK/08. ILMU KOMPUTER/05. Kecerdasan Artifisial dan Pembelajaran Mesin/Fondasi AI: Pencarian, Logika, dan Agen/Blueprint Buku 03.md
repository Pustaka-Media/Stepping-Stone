<h1>Agen AI: Rasional, Persepsi, dan Aksi</h1>

<h2>Daftar Bab Buku 03</h2>

<p><strong>Batas Cakupan:</strong> Agen AI (agent function, rational agent; PEAS; reflex, goal-based, utility-based agent; aplikasi: robot, chatbot, game); aplikasi industri. TIDAK membahas reinforcement learning (dibahas di Buku 06-11, rumpun Pembelajaran Mesin Klasik)</p>

<details>
<summary><h2>Bab 1: Peta dan kedudukan bahasan: agen AI: Rasional, Persepsi, dan Aksi</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Agen AI: Rasional, Persepsi, dan Aksi" (Bidang Ilmu Komputer, cabang Kecerdasan Artifisial dan Pembelajaran Mesin, kelompok Fondasi AI: Pencarian, Logika, dan Agen). Isi bab bergerak melalui mekanisme peta dan kedudukan bahasan buku ini langkah demi langkah; Bukti, data, dan contoh pendukung peta dan kedudukan bahasan buku ini; Penerapan peta dan kedudukan bahasan buku ini pada kasus nyata; Batas keabsahan dan kegagalan model peta dan kedudukan bahasan buku ini. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan peta dan kedudukan bahasan: agen AI: Rasional, Persepsi, dan Aksi sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Mekanisme peta dan kedudukan bahasan buku ini langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: agen AI: Rasional, Persepsi, dan Aksi. Pada akhir subbab, pembaca sanggup membedakan peta dari kedudukan bahasan buku ini dan memilih pendekatan yang tepat untuk masing-masing di dalam peta dan kedudukan bahasan: agen AI: Rasional, Persepsi, dan Aksi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme peta dalam peta dan kedudukan bahasan: agen AI: Rasional, Persepsi, dan Aksi</li>
    <li>Pokok kedudukan bahasan buku ini langkah demi langkah pada subbab ini</li>
    <li>Kerangka: DFS menyelam satu cabang dan tak menjamin terpendek; kerangka kerja terkait: A* memakai heuristik jarak garis lurus</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah peta dan kedudukan bahasan buku ini, dibaca persis dalam pakem kelompok Fondasi AI: Pencarian, Logika, dan Agen: agen cerdas merasakan lingkungan lalu bertindak. Unsur istilah yang menyusunnya (peta; kedudukan bahasan buku ini) diurai lebih dulu, sebab kekeliruan pada peta dan kedudukan bahasan: agen AI: Rasional, Persepsi, dan Aksi umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: BFS menjamin jalur terpendek menurut jumlah langkah. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks peta dan kedudukan bahasan buku ini.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada peta dan kedudukan bahasan buku ini, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang peta dan kedudukan bahasan: agen AI: Rasional, Persepsi, dan Aksi yang memuat peta: diketahui dan ditanyakan ditulis lebih dulu, pakem pencarian terinformasi memakai heuristik menuju goal diterapkan pada peta dan kedudukan bahasan buku ini baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada peta diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada peta dan kedudukan bahasan buku ini, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam peta dan kedudukan bahasan: agen AI: Rasional, Persepsi, dan Aksi. Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, peta dan kedudukan bahasan buku ini meletakkan bekal bagi seluruh rangkaian peta dan kedudukan bahasan: agen AI: Rasional, Persepsi, dan Aksi. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung peta dan kedudukan bahasan buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kecerdasan Artifisial dan Pembelajaran Mesin, pokok ini bertumpu pada pakem DFS menyelam satu cabang dan tak menjamin terpendek dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada peta dan kedudukan bahasan buku ini ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (BFS menjamin jalur terpendek menurut jumlah langkah); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung peta dan kedudukan bahasan buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: agen AI: Rasional, Persepsi, dan Aksi. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok peta tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam peta dan kedudukan bahasan: agen AI: Rasional, Persepsi, dan Aksi</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung peta pada subbab ini</li>
    <li>Kerangka: pencarian terinformasi memakai heuristik menuju goal; kerangka kerja terkait: agen cerdas merasakan lingkungan lalu bertindak</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah peta dan kedudukan bahasan buku ini, dibaca persis dalam pakem kelompok Fondasi AI: Pencarian, Logika, dan Agen: agen cerdas merasakan lingkungan lalu bertindak. Unsur istilah yang menyusunnya (peta; kedudukan bahasan buku ini) diurai lebih dulu, sebab kekeliruan pada peta dan kedudukan bahasan: agen AI: Rasional, Persepsi, dan Aksi umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: DFS menyelam satu cabang dan tak menjamin terpendek. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks peta dan kedudukan bahasan buku ini.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada peta dan kedudukan bahasan buku ini, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang peta dan kedudukan bahasan: agen AI: Rasional, Persepsi, dan Aksi yang memuat peta: diketahui dan ditanyakan ditulis lebih dulu, pakem pencarian terinformasi memakai heuristik menuju goal diterapkan pada peta dan kedudukan bahasan buku ini baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada peta diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada peta dan kedudukan bahasan buku ini, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini peta dan kedudukan bahasan: agen AI: Rasional, Persepsi, dan Aksi dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Mekanisme peta dan kedudukan bahasan buku ini langkah demi langkah") dan subbab berikutnya ("Penerapan peta dan kedudukan bahasan buku ini pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme peta dan kedudukan bahasan buku ini langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, peta dan kedudukan bahasan buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan peta dan kedudukan bahasan buku ini pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kecerdasan Artifisial dan Pembelajaran Mesin, pokok ini bertumpu pada pakem minimax memilih hasil minimum terbaik bagi penentu langkah dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>C. Penerapan peta dan kedudukan bahasan buku ini pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: agen AI: Rasional, Persepsi, dan Aksi. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok peta tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan peta dalam peta dan kedudukan bahasan: agen AI: Rasional, Persepsi, dan Aksi</li>
    <li>Pokok kedudukan bahasan buku ini pada kasus nyata pada subbab ini</li>
    <li>Kerangka: minimax memilih hasil minimum terbaik bagi penentu langkah; kerangka kerja terkait: BFS menjamin jalur terpendek menurut jumlah langkah</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: peta dan kedudukan bahasan buku ini dipahami mengikuti pakem kelompok Fondasi AI: Pencarian, Logika, dan Agen — agen cerdas merasakan lingkungan lalu bertindak. Unsur istilah yang menyusunnya (peta; kedudukan bahasan buku ini) diurai lebih dulu, sebab kekeliruan pada peta dan kedudukan bahasan: agen AI: Rasional, Persepsi, dan Aksi umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada peta dan kedudukan bahasan buku ini bertumpu pada pakem kelompok ini: DFS menyelam satu cabang dan tak menjamin terpendek. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal peta dan kedudukan bahasan buku ini dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi peta dan kedudukan bahasan: agen AI: Rasional, Persepsi, dan Aksi diambil kasus yang memuat peta, lalu peta dan kedudukan bahasan buku ini dikerjakan mengikuti pakem A* memakai heuristik jarak garis lurus sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data peta dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga peta dan kedudukan bahasan buku ini harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam peta dan kedudukan bahasan: agen AI: Rasional, Persepsi, dan Aksi. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung peta dan kedudukan bahasan buku ini") dan subbab berikutnya ("Batas keabsahan dan kegagalan model peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung peta dan kedudukan bahasan buku ini" sebagai bekal masuk; tanpa bekal itu, peta dan kedudukan bahasan buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model peta dan kedudukan bahasan buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kecerdasan Artifisial dan Pembelajaran Mesin, subbab ini menempati simpul yang menghubungkan peta dan kedudukan bahasan: agen AI: Rasional, Persepsi, dan Aksi dengan pakem minimax memilih hasil minimum terbaik bagi penentu langkah; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada peta dan kedudukan bahasan buku ini, kekeliruan khas pembaca adalah tertukar antara peta dan kedudukan bahasan buku ini, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>D. Batas keabsahan dan kegagalan model peta dan kedudukan bahasan buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: agen AI: Rasional, Persepsi, dan Aksi. Pada akhir subbab, pembaca sanggup membedakan peta dari kedudukan bahasan buku ini dan memilih pendekatan yang tepat untuk masing-masing di dalam peta dan kedudukan bahasan: agen AI: Rasional, Persepsi, dan Aksi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam peta dan kedudukan bahasan: agen AI: Rasional, Persepsi, dan Aksi</li>
    <li>Pokok kegagalan model peta pada subbab ini</li>
    <li>Pokok kedudukan bahasan buku ini pada subbab ini</li>
    <li>Kerangka: A* memakai heuristik jarak garis lurus; kerangka kerja terkait: agen cerdas merasakan lingkungan lalu bertindak</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: peta dan kedudukan bahasan buku ini dipahami mengikuti pakem kelompok Fondasi AI: Pencarian, Logika, dan Agen — agen cerdas merasakan lingkungan lalu bertindak. Istilah penyusunnya — peta; kedudukan bahasan buku ini — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam peta dan kedudukan bahasan: agen AI: Rasional, Persepsi, dan Aksi. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada peta dan kedudukan bahasan buku ini bertumpu pada pakem kelompok ini: minimax memilih hasil minimum terbaik bagi penentu langkah. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal peta dan kedudukan bahasan buku ini dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi peta dan kedudukan bahasan: agen AI: Rasional, Persepsi, dan Aksi diambil kasus yang memuat peta, lalu peta dan kedudukan bahasan buku ini dikerjakan mengikuti pakem pencarian terinformasi memakai heuristik menuju goal sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data peta dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga peta dan kedudukan bahasan buku ini harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam peta dan kedudukan bahasan: agen AI: Rasional, Persepsi, dan Aksi. Ruang subbab sebelumnya ("Penerapan peta dan kedudukan bahasan buku ini pada kasus nyata") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan peta dan kedudukan bahasan buku ini pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, peta dan kedudukan bahasan buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam peta dan kedudukan bahasan buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kecerdasan Artifisial dan Pembelajaran Mesin, subbab ini menempati simpul yang menghubungkan peta dan kedudukan bahasan: agen AI: Rasional, Persepsi, dan Aksi dengan pakem BFS menjamin jalur terpendek menurut jumlah langkah; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>E. Perbandingan dengan pendekatan lain dalam peta dan kedudukan bahasan buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: agen AI: Rasional, Persepsi, dan Aksi. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil peta dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam peta dalam peta dan kedudukan bahasan: agen AI: Rasional, Persepsi, dan Aksi</li>
    <li>Pokok kedudukan bahasan buku ini pada subbab ini</li>
    <li>Kerangka: DFS menyelam satu cabang dan tak menjamin terpendek; kerangka kerja terkait: BFS menjamin jalur terpendek menurut jumlah langkah</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: peta dan kedudukan bahasan buku ini dipahami mengikuti pakem kelompok Fondasi AI: Pencarian, Logika, dan Agen — agen cerdas merasakan lingkungan lalu bertindak. Istilah penyusunnya — peta; kedudukan bahasan buku ini — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam peta dan kedudukan bahasan: agen AI: Rasional, Persepsi, dan Aksi. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada peta dan kedudukan bahasan buku ini bertumpu pada pakem kelompok ini: DFS menyelam satu cabang dan tak menjamin terpendek. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal peta dan kedudukan bahasan buku ini dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi peta dan kedudukan bahasan: agen AI: Rasional, Persepsi, dan Aksi diambil kasus yang memuat peta, lalu peta dan kedudukan bahasan buku ini dikerjakan mengikuti pakem pencarian terinformasi memakai heuristik menuju goal sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data peta dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga peta dan kedudukan bahasan buku ini harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam peta dan kedudukan bahasan: agen AI: Rasional, Persepsi, dan Aksi. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model peta dan kedudukan bahasan buku ini" sebagai bekal masuk; tanpa bekal itu, peta dan kedudukan bahasan buku ini kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal peta dan kedudukan bahasan: agen AI: Rasional, Persepsi, dan Aksi untuk dipakai pada bab berikutnya, "Sejarah perkembangan pemahaman tentang agen AI (agent function, rational agent". Dalam susunan cabang Kecerdasan Artifisial dan Pembelajaran Mesin, subbab ini menempati simpul yang menghubungkan peta dan kedudukan bahasan: agen AI: Rasional, Persepsi, dan Aksi dengan pakem minimax memilih hasil minimum terbaik bagi penentu langkah; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 2: Sejarah perkembangan pemahaman tentang agen AI (agent function, rational agent</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Agen AI: Rasional, Persepsi, dan Aksi" (Bidang Ilmu Komputer, cabang Kecerdasan Artifisial dan Pembelajaran Mesin, kelompok Fondasi AI: Pencarian, Logika, dan Agen). Isi bab bergerak melalui pengertian agen AI (agent function, rational agent dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar agen AI (agent function, rational agent; Salah tafsir yang lazim mengenai agen AI (agent function, rational agent; Pertanyaan terbuka terkait agen AI (agent function, rational agent. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan sejarah perkembangan pemahaman tentang agen AI (agent function, rational agent sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian agen AI (agent function, rational agent dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan agen AI (agent function, rational agent secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang agen AI (agent function, rational agent. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil agen AI (agent function dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian agen AI (agent function dalam sejarah perkembangan pemahaman tentang agen AI (agent function, rational agent</li>
    <li>Pokok rational agent pada subbab ini</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: minimax memilih hasil minimum terbaik bagi penentu langkah; kerangka kerja terkait: A* memakai heuristik jarak garis lurus</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah agen AI (agent function, rational agent, dibaca persis dalam pakem kelompok Fondasi AI: Pencarian, Logika, dan Agen: agen cerdas merasakan lingkungan lalu bertindak. Pembaca dikenalkan pada kosakata pokoknya — agen AI (agent function; rational agent — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di sejarah perkembangan pemahaman tentang agen AI (agent function, rational agent, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: pencarian terinformasi memakai heuristik menuju goal. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks agen AI (agent function, rational agent.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada agen AI (agent function, rational agent, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang sejarah perkembangan pemahaman tentang agen AI (agent function, rational agent yang memuat agen AI (agent function: diketahui dan ditanyakan ditulis lebih dulu, pakem minimax memilih hasil minimum terbaik bagi penentu langkah diterapkan pada agen AI (agent function, rational agent baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada agen AI (agent function diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada agen AI (agent function, rational agent, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam sejarah perkembangan pemahaman tentang agen AI (agent function, rational agent. Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar agen AI (agent function, rational agent") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, agen AI (agent function, rational agent meletakkan bekal bagi seluruh rangkaian sejarah perkembangan pemahaman tentang agen AI (agent function, rational agent. Ke depan, hasilnya diteruskan ke "Besaran penentu dan hubungan dasar agen AI (agent function, rational agent", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kecerdasan Artifisial dan Pembelajaran Mesin, pokok ini bertumpu pada pakem BFS menjamin jalur terpendek menurut jumlah langkah dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar agen AI (agent function, rational agent</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan agen AI (agent function, rational agent secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang agen AI (agent function, rational agent. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok agen AI (agent function tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam sejarah perkembangan pemahaman tentang agen AI (agent function, rational agent</li>
    <li>Pokok hubungan dasar agen AI (agent function pada subbab ini</li>
    <li>Pokok rational agent pada subbab ini</li>
    <li>Kerangka: DFS menyelam satu cabang dan tak menjamin terpendek; dimensi hitung terkait: pencarian terinformasi memakai heuristik menuju goal</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah agen AI (agent function, rational agent, dibaca persis dalam pakem kelompok Fondasi AI: Pencarian, Logika, dan Agen: agen cerdas merasakan lingkungan lalu bertindak. Istilah penyusunnya — agen AI (agent function; rational agent — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam sejarah perkembangan pemahaman tentang agen AI (agent function, rational agent. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: DFS menyelam satu cabang dan tak menjamin terpendek. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks agen AI (agent function, rational agent.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada agen AI (agent function, rational agent, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang sejarah perkembangan pemahaman tentang agen AI (agent function, rational agent yang memuat agen AI (agent function: diketahui dan ditanyakan ditulis lebih dulu, pakem minimax memilih hasil minimum terbaik bagi penentu langkah diterapkan pada agen AI (agent function, rational agent baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada agen AI (agent function diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada agen AI (agent function, rational agent, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam sejarah perkembangan pemahaman tentang agen AI (agent function, rational agent. Ruang subbab sebelumnya ("Pengertian agen AI (agent function, rational agent dan kedudukannya dalam bab ini") dan subbab berikutnya ("Salah tafsir yang lazim mengenai agen AI (agent function, rational agent") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian agen AI (agent function, rational agent dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, agen AI (agent function, rational agent kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai agen AI (agent function, rational agent", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kecerdasan Artifisial dan Pembelajaran Mesin, pokok ini bertumpu pada pakem pencarian terinformasi memakai heuristik menuju goal dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada agen AI (agent function, rational agent ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (DFS menyelam satu cabang dan tak menjamin terpendek); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>C. Salah tafsir yang lazim mengenai agen AI (agent function, rational agent</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan agen AI (agent function, rational agent secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang agen AI (agent function, rational agent. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil agen AI (agent function dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai agen AI (agent function dalam sejarah perkembangan pemahaman tentang agen AI (agent function, rational agent</li>
    <li>Pokok rational agent pada subbab ini</li>
    <li>Kerangka: pencarian terinformasi memakai heuristik menuju goal; dimensi hitung terkait: BFS menjamin jalur terpendek menurut jumlah langkah</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: agen AI (agent function, rational agent dipahami mengikuti pakem kelompok Fondasi AI: Pencarian, Logika, dan Agen — agen cerdas merasakan lingkungan lalu bertindak. Istilah penyusunnya — agen AI (agent function; rational agent — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam sejarah perkembangan pemahaman tentang agen AI (agent function, rational agent. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada agen AI (agent function, rational agent bertumpu pada pakem kelompok ini: DFS menyelam satu cabang dan tak menjamin terpendek. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal agen AI (agent function, rational agent dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi sejarah perkembangan pemahaman tentang agen AI (agent function, rational agent diambil kasus yang memuat agen AI (agent function, lalu agen AI (agent function, rational agent dikerjakan mengikuti pakem BFS menjamin jalur terpendek menurut jumlah langkah sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data agen AI (agent function dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga agen AI (agent function, rational agent harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam sejarah perkembangan pemahaman tentang agen AI (agent function, rational agent. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar agen AI (agent function, rational agent") dan subbab berikutnya ("Pertanyaan terbuka terkait agen AI (agent function, rational agent") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar agen AI (agent function, rational agent" sebagai bekal masuk; tanpa bekal itu, agen AI (agent function, rational agent kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait agen AI (agent function, rational agent", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kecerdasan Artifisial dan Pembelajaran Mesin, subbab ini menempati simpul yang menghubungkan sejarah perkembangan pemahaman tentang agen AI (agent function, rational agent dengan pakem A* memakai heuristik jarak garis lurus; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada agen AI (agent function, rational agent, kekeliruan khas pembaca adalah tertukar antara agen AI (agent function dan rational agent, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>D. Pertanyaan terbuka terkait agen AI (agent function, rational agent</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan agen AI (agent function, rational agent secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang agen AI (agent function, rational agent. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil agen AI (agent function dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait agen AI (agent function dalam sejarah perkembangan pemahaman tentang agen AI (agent function, rational agent</li>
    <li>Pokok rational agent pada subbab ini</li>
    <li>Kerangka: A* memakai heuristik jarak garis lurus; kerangka kerja terkait: DFS menyelam satu cabang dan tak menjamin terpendek</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: agen AI (agent function, rational agent dipahami mengikuti pakem kelompok Fondasi AI: Pencarian, Logika, dan Agen — agen cerdas merasakan lingkungan lalu bertindak. Istilah penyusunnya — agen AI (agent function; rational agent — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam sejarah perkembangan pemahaman tentang agen AI (agent function, rational agent. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada agen AI (agent function, rational agent bertumpu pada pakem kelompok ini: minimax memilih hasil minimum terbaik bagi penentu langkah. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal agen AI (agent function, rational agent dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi sejarah perkembangan pemahaman tentang agen AI (agent function, rational agent diambil kasus yang memuat agen AI (agent function, lalu agen AI (agent function, rational agent dikerjakan mengikuti pakem BFS menjamin jalur terpendek menurut jumlah langkah sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data agen AI (agent function dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga agen AI (agent function, rational agent harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam sejarah perkembangan pemahaman tentang agen AI (agent function, rational agent. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai agen AI (agent function, rational agent") dan subbab berikutnya ("Sintesis sementara mengenai agen AI (agent function, rational agent") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai agen AI (agent function, rational agent" sebagai bekal masuk; tanpa bekal itu, agen AI (agent function, rational agent kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai agen AI (agent function, rational agent", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kecerdasan Artifisial dan Pembelajaran Mesin, subbab ini menempati simpul yang menghubungkan sejarah perkembangan pemahaman tentang agen AI (agent function, rational agent dengan pakem A* memakai heuristik jarak garis lurus; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>E. Sintesis sementara mengenai agen AI (agent function, rational agent</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan agen AI (agent function, rational agent secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang agen AI (agent function, rational agent. Pada akhir subbab, pembaca sanggup membedakan agen AI (agent function dari rational agent dan memilih pendekatan yang tepat untuk masing-masing di dalam sejarah perkembangan pemahaman tentang agen AI (agent function, rational agent.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai agen AI (agent function dalam sejarah perkembangan pemahaman tentang agen AI (agent function, rational agent</li>
    <li>Pokok rational agent pada subbab ini</li>
    <li>Kerangka: pencarian terinformasi memakai heuristik menuju goal; dimensi hitung terkait: agen cerdas merasakan lingkungan lalu bertindak</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: agen AI (agent function, rational agent dipahami mengikuti pakem kelompok Fondasi AI: Pencarian, Logika, dan Agen — agen cerdas merasakan lingkungan lalu bertindak. Pembaca dikenalkan pada kosakata pokoknya — agen AI (agent function; rational agent — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di sejarah perkembangan pemahaman tentang agen AI (agent function, rational agent, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada agen AI (agent function, rational agent bertumpu pada pakem kelompok ini: BFS menjamin jalur terpendek menurut jumlah langkah. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal agen AI (agent function, rational agent dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi sejarah perkembangan pemahaman tentang agen AI (agent function, rational agent diambil kasus yang memuat agen AI (agent function, lalu agen AI (agent function, rational agent dikerjakan mengikuti pakem minimax memilih hasil minimum terbaik bagi penentu langkah sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data agen AI (agent function dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga agen AI (agent function, rational agent harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam sejarah perkembangan pemahaman tentang agen AI (agent function, rational agent. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait agen AI (agent function, rational agent") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait agen AI (agent function, rational agent" sebagai bekal masuk; tanpa bekal itu, agen AI (agent function, rational agent kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal sejarah perkembangan pemahaman tentang agen AI (agent function, rational agent untuk dipakai pada bab berikutnya, "Parameter penentu dan sensitivitasnya pada aplikasi industri". Dalam susunan cabang Kecerdasan Artifisial dan Pembelajaran Mesin, subbab ini menempati simpul yang menghubungkan sejarah perkembangan pemahaman tentang agen AI (agent function, rational agent dengan pakem A* memakai heuristik jarak garis lurus; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 3: Parameter penentu dan sensitivitasnya pada aplikasi industri</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Agen AI: Rasional, Persepsi, dan Aksi" (Bidang Ilmu Komputer, cabang Kecerdasan Artifisial dan Pembelajaran Mesin, kelompok Fondasi AI: Pencarian, Logika, dan Agen). Isi bab bergerak melalui pengertian aplikasi industri dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar aplikasi industri; Salah tafsir yang lazim mengenai aplikasi industri; Sejarah singkat pemahaman tentang aplikasi industri. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan parameter penentu dan sensitivitasnya pada aplikasi industri sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian aplikasi industri dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi industri secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada aplikasi industri. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil aplikasi industri dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian aplikasi industri dalam parameter penentu dan sensitivitasnya pada aplikasi industri</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: BFS menjamin jalur terpendek menurut jumlah langkah; dimensi hitung terkait: A* memakai heuristik jarak garis lurus</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi industri, dibaca persis dalam pakem kelompok Fondasi AI: Pencarian, Logika, dan Agen: minimax memilih hasil minimum terbaik bagi penentu langkah. Pembaca dikenalkan pada kosakata pokoknya — aplikasi industri — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di parameter penentu dan sensitivitasnya pada aplikasi industri, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: A* memakai heuristik jarak garis lurus. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi industri.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi industri, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang parameter penentu dan sensitivitasnya pada aplikasi industri yang memuat aplikasi industri: diketahui dan ditanyakan ditulis lebih dulu, pakem pencarian terinformasi memakai heuristik menuju goal diterapkan pada aplikasi industri baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi industri diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi industri, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini parameter penentu dan sensitivitasnya pada aplikasi industri dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar aplikasi industri") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, aplikasi industri meletakkan bekal bagi seluruh rangkaian parameter penentu dan sensitivitasnya pada aplikasi industri. Ke depan, hasilnya diteruskan ke "Besaran penentu dan hubungan dasar aplikasi industri", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kecerdasan Artifisial dan Pembelajaran Mesin, pokok ini bertumpu pada pakem agen cerdas merasakan lingkungan lalu bertindak dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar aplikasi industri</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi industri secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada aplikasi industri. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil aplikasi industri dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam parameter penentu dan sensitivitasnya pada aplikasi industri</li>
    <li>Pokok hubungan dasar aplikasi industri pada subbab ini</li>
    <li>Kerangka: agen cerdas merasakan lingkungan lalu bertindak; dimensi hitung terkait: pencarian terinformasi memakai heuristik menuju goal</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi industri dipahami mengikuti pakem kelompok Fondasi AI: Pencarian, Logika, dan Agen — minimax memilih hasil minimum terbaik bagi penentu langkah. Istilah penyusunnya — aplikasi industri — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam parameter penentu dan sensitivitasnya pada aplikasi industri. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi industri bertumpu pada pakem kelompok ini: A* memakai heuristik jarak garis lurus. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi industri dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi parameter penentu dan sensitivitasnya pada aplikasi industri diambil kasus yang memuat aplikasi industri, lalu aplikasi industri dikerjakan mengikuti pakem BFS menjamin jalur terpendek menurut jumlah langkah sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi industri dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi industri harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini parameter penentu dan sensitivitasnya pada aplikasi industri dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pengertian aplikasi industri dan kedudukannya dalam bab ini") dan subbab berikutnya ("Salah tafsir yang lazim mengenai aplikasi industri") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian aplikasi industri dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, aplikasi industri kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai aplikasi industri", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kecerdasan Artifisial dan Pembelajaran Mesin, subbab ini menempati simpul yang menghubungkan parameter penentu dan sensitivitasnya pada aplikasi industri dengan pakem DFS menyelam satu cabang dan tak menjamin terpendek; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada aplikasi industri, kekeliruan khas pembaca adalah tertukar antara aplikasi industri dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>C. Salah tafsir yang lazim mengenai aplikasi industri</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi industri secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada aplikasi industri. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai aplikasi industri — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai aplikasi industri dalam parameter penentu dan sensitivitasnya pada aplikasi industri</li>
    <li>Kerangka: agen cerdas merasakan lingkungan lalu bertindak; kerangka kerja terkait: minimax memilih hasil minimum terbaik bagi penentu langkah</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aplikasi industri sebagaimana dirumuskan pakem kelompok Fondasi AI: Pencarian, Logika, dan Agen: minimax memilih hasil minimum terbaik bagi penentu langkah. Unsur istilah yang menyusunnya (aplikasi industri) diurai lebih dulu, sebab kekeliruan pada parameter penentu dan sensitivitasnya pada aplikasi industri umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aplikasi industri diringkas oleh pakem kelompok berikut: pencarian terinformasi memakai heuristik menuju goal. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aplikasi industri pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aplikasi industri dari awal sampai akhir: rumusan soal, penerapan pakem A* memakai heuristik jarak garis lurus pada aplikasi industri, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aplikasi industri yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aplikasi industri dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini parameter penentu dan sensitivitasnya pada aplikasi industri dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar aplikasi industri") dan subbab berikutnya ("Sejarah singkat pemahaman tentang aplikasi industri") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar aplikasi industri" sebagai bekal masuk; tanpa bekal itu, aplikasi industri kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang aplikasi industri", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kecerdasan Artifisial dan Pembelajaran Mesin ditopang oleh pakem BFS menjamin jalur terpendek menurut jumlah langkah; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aplikasi industri sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada aplikasi industri rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam parameter penentu dan sensitivitasnya pada aplikasi industri. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem pencarian terinformasi memakai heuristik menuju goal, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>D. Sejarah singkat pemahaman tentang aplikasi industri</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi industri secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada aplikasi industri. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai aplikasi industri — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang aplikasi industri dalam parameter penentu dan sensitivitasnya pada aplikasi industri</li>
    <li>Kerangka: pencarian terinformasi memakai heuristik menuju goal; kerangka kerja terkait: agen cerdas merasakan lingkungan lalu bertindak</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi industri, dibaca persis dalam pakem kelompok Fondasi AI: Pencarian, Logika, dan Agen: minimax memilih hasil minimum terbaik bagi penentu langkah. Istilah penyusunnya — aplikasi industri — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam parameter penentu dan sensitivitasnya pada aplikasi industri. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: A* memakai heuristik jarak garis lurus. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi industri.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi industri, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang parameter penentu dan sensitivitasnya pada aplikasi industri yang memuat aplikasi industri: diketahui dan ditanyakan ditulis lebih dulu, pakem DFS menyelam satu cabang dan tak menjamin terpendek diterapkan pada aplikasi industri baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi industri diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi industri, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam parameter penentu dan sensitivitasnya pada aplikasi industri. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai aplikasi industri") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan aplikasi industri") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai aplikasi industri" sebagai bekal masuk; tanpa bekal itu, aplikasi industri kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan aplikasi industri", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kecerdasan Artifisial dan Pembelajaran Mesin, pokok ini bertumpu pada pakem agen cerdas merasakan lingkungan lalu bertindak dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>E. Teknik pengukuran yang terkait dengan aplikasi industri</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi industri secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada aplikasi industri. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok aplikasi industri tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan aplikasi industri dalam parameter penentu dan sensitivitasnya pada aplikasi industri</li>
    <li>Kerangka: minimax memilih hasil minimum terbaik bagi penentu langkah; kerangka kerja terkait: pencarian terinformasi memakai heuristik menuju goal</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aplikasi industri sebagaimana dirumuskan pakem kelompok Fondasi AI: Pencarian, Logika, dan Agen: minimax memilih hasil minimum terbaik bagi penentu langkah. Unsur istilah yang menyusunnya (aplikasi industri) diurai lebih dulu, sebab kekeliruan pada parameter penentu dan sensitivitasnya pada aplikasi industri umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aplikasi industri diringkas oleh pakem kelompok berikut: pencarian terinformasi memakai heuristik menuju goal. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aplikasi industri pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aplikasi industri dari awal sampai akhir: rumusan soal, penerapan pakem DFS menyelam satu cabang dan tak menjamin terpendek pada aplikasi industri, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aplikasi industri yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aplikasi industri dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini parameter penentu dan sensitivitasnya pada aplikasi industri dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang aplikasi industri") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam aplikasi industri") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang aplikasi industri" sebagai bekal masuk; tanpa bekal itu, aplikasi industri kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam aplikasi industri", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kecerdasan Artifisial dan Pembelajaran Mesin ditopang oleh pakem agen cerdas merasakan lingkungan lalu bertindak; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aplikasi industri sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada aplikasi industri rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam parameter penentu dan sensitivitasnya pada aplikasi industri. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem pencarian terinformasi memakai heuristik menuju goal, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>F. Perbandingan dengan pendekatan lain dalam aplikasi industri</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi industri secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada aplikasi industri. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok aplikasi industri tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam aplikasi industri dalam parameter penentu dan sensitivitasnya pada aplikasi industri</li>
    <li>Kerangka: pencarian terinformasi memakai heuristik menuju goal; kerangka kerja terkait: agen cerdas merasakan lingkungan lalu bertindak</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi industri dipahami mengikuti pakem kelompok Fondasi AI: Pencarian, Logika, dan Agen — minimax memilih hasil minimum terbaik bagi penentu langkah. Istilah penyusunnya — aplikasi industri — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam parameter penentu dan sensitivitasnya pada aplikasi industri. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi industri bertumpu pada pakem kelompok ini: BFS menjamin jalur terpendek menurut jumlah langkah. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi industri dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi parameter penentu dan sensitivitasnya pada aplikasi industri diambil kasus yang memuat aplikasi industri, lalu aplikasi industri dikerjakan mengikuti pakem pencarian terinformasi memakai heuristik menuju goal sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi industri dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi industri harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam parameter penentu dan sensitivitasnya pada aplikasi industri. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan aplikasi industri") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan aplikasi industri" sebagai bekal masuk; tanpa bekal itu, aplikasi industri kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal parameter penentu dan sensitivitasnya pada aplikasi industri untuk dipakai pada bab berikutnya, "Pertanyaan terbuka seputar agen AI (agent function, rational agent". Dalam susunan cabang Kecerdasan Artifisial dan Pembelajaran Mesin, subbab ini menempati simpul yang menghubungkan parameter penentu dan sensitivitasnya pada aplikasi industri dengan pakem agen cerdas merasakan lingkungan lalu bertindak; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 4: Pertanyaan terbuka seputar agen AI (agent function, rational agent</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Agen AI: Rasional, Persepsi, dan Aksi" (Bidang Ilmu Komputer, cabang Kecerdasan Artifisial dan Pembelajaran Mesin, kelompok Fondasi AI: Pencarian, Logika, dan Agen). Isi bab bergerak melalui pengertian agen AI (agent function, rational agent dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar agen AI (agent function, rational agent; Batas keabsahan dan kegagalan model agen AI (agent function, rational agent; Pertanyaan terbuka terkait agen AI (agent function, rational agent. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan pertanyaan terbuka seputar agen AI (agent function, rational agent sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian agen AI (agent function, rational agent dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan agen AI (agent function, rational agent secara tepat dalam rangkaian pertanyaan terbuka seputar agen AI (agent function, rational agent. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil agen AI (agent function dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian agen AI (agent function dalam pertanyaan terbuka seputar agen AI (agent function, rational agent</li>
    <li>Pokok rational agent pada subbab ini</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: BFS menjamin jalur terpendek menurut jumlah langkah; dimensi hitung terkait: A* memakai heuristik jarak garis lurus</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: agen AI (agent function, rational agent dipahami mengikuti pakem kelompok Fondasi AI: Pencarian, Logika, dan Agen — agen cerdas merasakan lingkungan lalu bertindak. Istilah penyusunnya — agen AI (agent function; rational agent — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam pertanyaan terbuka seputar agen AI (agent function, rational agent. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada agen AI (agent function, rational agent bertumpu pada pakem kelompok ini: pencarian terinformasi memakai heuristik menuju goal. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal agen AI (agent function, rational agent dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi pertanyaan terbuka seputar agen AI (agent function, rational agent diambil kasus yang memuat agen AI (agent function, lalu agen AI (agent function, rational agent dikerjakan mengikuti pakem BFS menjamin jalur terpendek menurut jumlah langkah sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data agen AI (agent function dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga agen AI (agent function, rational agent harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pertanyaan terbuka seputar agen AI (agent function, rational agent. Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar agen AI (agent function, rational agent") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, agen AI (agent function, rational agent meletakkan bekal bagi seluruh rangkaian pertanyaan terbuka seputar agen AI (agent function, rational agent. Ke depan, hasilnya diteruskan ke "Besaran penentu dan hubungan dasar agen AI (agent function, rational agent", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kecerdasan Artifisial dan Pembelajaran Mesin, subbab ini menempati simpul yang menghubungkan pertanyaan terbuka seputar agen AI (agent function, rational agent dengan pakem A* memakai heuristik jarak garis lurus; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar agen AI (agent function, rational agent</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan agen AI (agent function, rational agent secara tepat dalam rangkaian pertanyaan terbuka seputar agen AI (agent function, rational agent. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai agen AI (agent function — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam pertanyaan terbuka seputar agen AI (agent function, rational agent</li>
    <li>Pokok hubungan dasar agen AI (agent function pada subbab ini</li>
    <li>Pokok rational agent pada subbab ini</li>
    <li>Kerangka: minimax memilih hasil minimum terbaik bagi penentu langkah; dimensi hitung terkait: DFS menyelam satu cabang dan tak menjamin terpendek</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah agen AI (agent function, rational agent, dibaca persis dalam pakem kelompok Fondasi AI: Pencarian, Logika, dan Agen: agen cerdas merasakan lingkungan lalu bertindak. Pembaca dikenalkan pada kosakata pokoknya — agen AI (agent function; rational agent — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di pertanyaan terbuka seputar agen AI (agent function, rational agent, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: A* memakai heuristik jarak garis lurus. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks agen AI (agent function, rational agent.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada agen AI (agent function, rational agent, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang pertanyaan terbuka seputar agen AI (agent function, rational agent yang memuat agen AI (agent function: diketahui dan ditanyakan ditulis lebih dulu, pakem minimax memilih hasil minimum terbaik bagi penentu langkah diterapkan pada agen AI (agent function, rational agent baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada agen AI (agent function diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada agen AI (agent function, rational agent, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pertanyaan terbuka seputar agen AI (agent function, rational agent. Ruang subbab sebelumnya ("Pengertian agen AI (agent function, rational agent dan kedudukannya dalam bab ini") dan subbab berikutnya ("Batas keabsahan dan kegagalan model agen AI (agent function, rational agent") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian agen AI (agent function, rational agent dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, agen AI (agent function, rational agent kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model agen AI (agent function, rational agent", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kecerdasan Artifisial dan Pembelajaran Mesin, pokok ini bertumpu pada pakem pencarian terinformasi memakai heuristik menuju goal dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada agen AI (agent function, rational agent ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (A* memakai heuristik jarak garis lurus); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>C. Batas keabsahan dan kegagalan model agen AI (agent function, rational agent</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan agen AI (agent function, rational agent secara tepat dalam rangkaian pertanyaan terbuka seputar agen AI (agent function, rational agent. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai agen AI (agent function — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam pertanyaan terbuka seputar agen AI (agent function, rational agent</li>
    <li>Pokok kegagalan model agen AI (agent function pada subbab ini</li>
    <li>Pokok rational agent pada subbab ini</li>
    <li>Kerangka: agen cerdas merasakan lingkungan lalu bertindak; kerangka kerja terkait: A* memakai heuristik jarak garis lurus</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: agen AI (agent function, rational agent dipahami mengikuti pakem kelompok Fondasi AI: Pencarian, Logika, dan Agen — agen cerdas merasakan lingkungan lalu bertindak. Istilah penyusunnya — agen AI (agent function; rational agent — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam pertanyaan terbuka seputar agen AI (agent function, rational agent. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada agen AI (agent function, rational agent bertumpu pada pakem kelompok ini: minimax memilih hasil minimum terbaik bagi penentu langkah. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal agen AI (agent function, rational agent dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi pertanyaan terbuka seputar agen AI (agent function, rational agent diambil kasus yang memuat agen AI (agent function, lalu agen AI (agent function, rational agent dikerjakan mengikuti pakem BFS menjamin jalur terpendek menurut jumlah langkah sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data agen AI (agent function dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga agen AI (agent function, rational agent harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini pertanyaan terbuka seputar agen AI (agent function, rational agent dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar agen AI (agent function, rational agent") dan subbab berikutnya ("Pertanyaan terbuka terkait agen AI (agent function, rational agent") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar agen AI (agent function, rational agent" sebagai bekal masuk; tanpa bekal itu, agen AI (agent function, rational agent kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait agen AI (agent function, rational agent", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kecerdasan Artifisial dan Pembelajaran Mesin, subbab ini menempati simpul yang menghubungkan pertanyaan terbuka seputar agen AI (agent function, rational agent dengan pakem pencarian terinformasi memakai heuristik menuju goal; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>D. Pertanyaan terbuka terkait agen AI (agent function, rational agent</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan agen AI (agent function, rational agent secara tepat dalam rangkaian pertanyaan terbuka seputar agen AI (agent function, rational agent. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil agen AI (agent function dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait agen AI (agent function dalam pertanyaan terbuka seputar agen AI (agent function, rational agent</li>
    <li>Pokok rational agent pada subbab ini</li>
    <li>Kerangka: pencarian terinformasi memakai heuristik menuju goal; kerangka kerja terkait: minimax memilih hasil minimum terbaik bagi penentu langkah</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti agen AI (agent function, rational agent sebagaimana dirumuskan pakem kelompok Fondasi AI: Pencarian, Logika, dan Agen: agen cerdas merasakan lingkungan lalu bertindak. Istilah penyusunnya — agen AI (agent function; rational agent — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam pertanyaan terbuka seputar agen AI (agent function, rational agent. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur agen AI (agent function, rational agent diringkas oleh pakem kelompok berikut: pencarian terinformasi memakai heuristik menuju goal. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi agen AI (agent function, rational agent pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus agen AI (agent function dari awal sampai akhir: rumusan soal, penerapan pakem DFS menyelam satu cabang dan tak menjamin terpendek pada agen AI (agent function, rational agent, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data agen AI (agent function yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang agen AI (agent function, rational agent dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pertanyaan terbuka seputar agen AI (agent function, rational agent. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model agen AI (agent function, rational agent") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan agen AI (agent function, rational agent") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model agen AI (agent function, rational agent" sebagai bekal masuk; tanpa bekal itu, agen AI (agent function, rational agent kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan agen AI (agent function, rational agent", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kecerdasan Artifisial dan Pembelajaran Mesin ditopang oleh pakem A* memakai heuristik jarak garis lurus; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil agen AI (agent function, rational agent sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>E. Teknik pengukuran yang terkait dengan agen AI (agent function, rational agent</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan agen AI (agent function, rational agent secara tepat dalam rangkaian pertanyaan terbuka seputar agen AI (agent function, rational agent. Pada akhir subbab, pembaca sanggup membedakan agen AI (agent function dari rational agent dan memilih pendekatan yang tepat untuk masing-masing di dalam pertanyaan terbuka seputar agen AI (agent function, rational agent.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan agen AI (agent function dalam pertanyaan terbuka seputar agen AI (agent function, rational agent</li>
    <li>Pokok rational agent pada subbab ini</li>
    <li>Kerangka: A* memakai heuristik jarak garis lurus; dimensi hitung terkait: agen cerdas merasakan lingkungan lalu bertindak</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti agen AI (agent function, rational agent sebagaimana dirumuskan pakem kelompok Fondasi AI: Pencarian, Logika, dan Agen: agen cerdas merasakan lingkungan lalu bertindak. Unsur istilah yang menyusunnya (agen AI (agent function; rational agent) diurai lebih dulu, sebab kekeliruan pada pertanyaan terbuka seputar agen AI (agent function, rational agent umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur agen AI (agent function, rational agent diringkas oleh pakem kelompok berikut: DFS menyelam satu cabang dan tak menjamin terpendek. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi agen AI (agent function, rational agent pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus agen AI (agent function dari awal sampai akhir: rumusan soal, penerapan pakem BFS menjamin jalur terpendek menurut jumlah langkah pada agen AI (agent function, rational agent, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data agen AI (agent function yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang agen AI (agent function, rational agent dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pertanyaan terbuka seputar agen AI (agent function, rational agent. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait agen AI (agent function, rational agent") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam agen AI (agent function, rational agent") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait agen AI (agent function, rational agent" sebagai bekal masuk; tanpa bekal itu, agen AI (agent function, rational agent kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam agen AI (agent function, rational agent", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kecerdasan Artifisial dan Pembelajaran Mesin ditopang oleh pakem A* memakai heuristik jarak garis lurus; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil agen AI (agent function, rational agent sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada agen AI (agent function, rational agent rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam pertanyaan terbuka seputar agen AI (agent function, rational agent. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem DFS menyelam satu cabang dan tak menjamin terpendek, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>F. Perbandingan dengan pendekatan lain dalam agen AI (agent function, rational agent</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan agen AI (agent function, rational agent secara tepat dalam rangkaian pertanyaan terbuka seputar agen AI (agent function, rational agent. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok agen AI (agent function tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam agen AI (agent function dalam pertanyaan terbuka seputar agen AI (agent function, rational agent</li>
    <li>Pokok rational agent pada subbab ini</li>
    <li>Kerangka: BFS menjamin jalur terpendek menurut jumlah langkah; kerangka kerja terkait: agen cerdas merasakan lingkungan lalu bertindak</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti agen AI (agent function, rational agent sebagaimana dirumuskan pakem kelompok Fondasi AI: Pencarian, Logika, dan Agen: agen cerdas merasakan lingkungan lalu bertindak. Pembaca dikenalkan pada kosakata pokoknya — agen AI (agent function; rational agent — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di pertanyaan terbuka seputar agen AI (agent function, rational agent, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur agen AI (agent function, rational agent diringkas oleh pakem kelompok berikut: pencarian terinformasi memakai heuristik menuju goal. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi agen AI (agent function, rational agent pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus agen AI (agent function dari awal sampai akhir: rumusan soal, penerapan pakem DFS menyelam satu cabang dan tak menjamin terpendek pada agen AI (agent function, rational agent, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data agen AI (agent function yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang agen AI (agent function, rational agent dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pertanyaan terbuka seputar agen AI (agent function, rational agent. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan agen AI (agent function, rational agent") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan agen AI (agent function, rational agent" sebagai bekal masuk; tanpa bekal itu, agen AI (agent function, rational agent kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal pertanyaan terbuka seputar agen AI (agent function, rational agent untuk dipakai pada bab berikutnya, "Besaran dan hubungan kunci pada agen AI (agent function, rational agent". Kedudukan subbab ini pada cabang Kecerdasan Artifisial dan Pembelajaran Mesin ditopang oleh pakem BFS menjamin jalur terpendek menurut jumlah langkah; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil agen AI (agent function, rational agent sebagai bahan mentahnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 5: Besaran dan hubungan kunci pada agen AI (agent function, rational agent</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Agen AI: Rasional, Persepsi, dan Aksi" (Bidang Ilmu Komputer, cabang Kecerdasan Artifisial dan Pembelajaran Mesin, kelompok Fondasi AI: Pencarian, Logika, dan Agen). Isi bab bergerak melalui pengertian agen AI (agent function, rational agent dan kedudukannya dalam bab ini; Bukti, data, dan contoh pendukung agen AI (agent function, rational agent; Salah tafsir yang lazim mengenai agen AI (agent function, rational agent; Pertanyaan terbuka terkait agen AI (agent function, rational agent. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan besaran dan hubungan kunci pada agen AI (agent function, rational agent sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian agen AI (agent function, rational agent dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan agen AI (agent function, rational agent secara tepat dalam rangkaian besaran dan hubungan kunci pada agen AI (agent function, rational agent. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai agen AI (agent function — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian agen AI (agent function dalam besaran dan hubungan kunci pada agen AI (agent function, rational agent</li>
    <li>Pokok rational agent pada subbab ini</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: DFS menyelam satu cabang dan tak menjamin terpendek; kerangka kerja terkait: A* memakai heuristik jarak garis lurus</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah agen AI (agent function, rational agent, dibaca persis dalam pakem kelompok Fondasi AI: Pencarian, Logika, dan Agen: agen cerdas merasakan lingkungan lalu bertindak. Istilah penyusunnya — agen AI (agent function; rational agent — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam besaran dan hubungan kunci pada agen AI (agent function, rational agent. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: minimax memilih hasil minimum terbaik bagi penentu langkah. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks agen AI (agent function, rational agent.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada agen AI (agent function, rational agent, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang besaran dan hubungan kunci pada agen AI (agent function, rational agent yang memuat agen AI (agent function: diketahui dan ditanyakan ditulis lebih dulu, pakem A* memakai heuristik jarak garis lurus diterapkan pada agen AI (agent function, rational agent baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada agen AI (agent function diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada agen AI (agent function, rational agent, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam besaran dan hubungan kunci pada agen AI (agent function, rational agent. Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung agen AI (agent function, rational agent") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, agen AI (agent function, rational agent meletakkan bekal bagi seluruh rangkaian besaran dan hubungan kunci pada agen AI (agent function, rational agent. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung agen AI (agent function, rational agent", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kecerdasan Artifisial dan Pembelajaran Mesin, pokok ini bertumpu pada pakem DFS menyelam satu cabang dan tak menjamin terpendek dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung agen AI (agent function, rational agent</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan agen AI (agent function, rational agent secara tepat dalam rangkaian besaran dan hubungan kunci pada agen AI (agent function, rational agent. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai agen AI (agent function — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam besaran dan hubungan kunci pada agen AI (agent function, rational agent</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung agen AI (agent function pada subbab ini</li>
    <li>Kerangka: agen cerdas merasakan lingkungan lalu bertindak; dimensi hitung terkait: BFS menjamin jalur terpendek menurut jumlah langkah</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: agen AI (agent function, rational agent dipahami mengikuti pakem kelompok Fondasi AI: Pencarian, Logika, dan Agen — agen cerdas merasakan lingkungan lalu bertindak. Unsur istilah yang menyusunnya (agen AI (agent function; rational agent) diurai lebih dulu, sebab kekeliruan pada besaran dan hubungan kunci pada agen AI (agent function, rational agent umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada agen AI (agent function, rational agent bertumpu pada pakem kelompok ini: BFS menjamin jalur terpendek menurut jumlah langkah. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal agen AI (agent function, rational agent dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi besaran dan hubungan kunci pada agen AI (agent function, rational agent diambil kasus yang memuat agen AI (agent function, lalu agen AI (agent function, rational agent dikerjakan mengikuti pakem A* memakai heuristik jarak garis lurus sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data agen AI (agent function dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga agen AI (agent function, rational agent harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini besaran dan hubungan kunci pada agen AI (agent function, rational agent dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pengertian agen AI (agent function, rational agent dan kedudukannya dalam bab ini") dan subbab berikutnya ("Salah tafsir yang lazim mengenai agen AI (agent function, rational agent") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian agen AI (agent function, rational agent dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, agen AI (agent function, rational agent kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai agen AI (agent function, rational agent", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kecerdasan Artifisial dan Pembelajaran Mesin, subbab ini menempati simpul yang menghubungkan besaran dan hubungan kunci pada agen AI (agent function, rational agent dengan pakem DFS menyelam satu cabang dan tak menjamin terpendek; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>C. Salah tafsir yang lazim mengenai agen AI (agent function, rational agent</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan agen AI (agent function, rational agent secara tepat dalam rangkaian besaran dan hubungan kunci pada agen AI (agent function, rational agent. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok agen AI (agent function tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai agen AI (agent function dalam besaran dan hubungan kunci pada agen AI (agent function, rational agent</li>
    <li>Pokok rational agent pada subbab ini</li>
    <li>Kerangka: agen cerdas merasakan lingkungan lalu bertindak; kerangka kerja terkait: A* memakai heuristik jarak garis lurus</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: agen AI (agent function, rational agent dipahami mengikuti pakem kelompok Fondasi AI: Pencarian, Logika, dan Agen — agen cerdas merasakan lingkungan lalu bertindak. Istilah penyusunnya — agen AI (agent function; rational agent — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam besaran dan hubungan kunci pada agen AI (agent function, rational agent. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada agen AI (agent function, rational agent bertumpu pada pakem kelompok ini: minimax memilih hasil minimum terbaik bagi penentu langkah. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal agen AI (agent function, rational agent dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi besaran dan hubungan kunci pada agen AI (agent function, rational agent diambil kasus yang memuat agen AI (agent function, lalu agen AI (agent function, rational agent dikerjakan mengikuti pakem BFS menjamin jalur terpendek menurut jumlah langkah sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data agen AI (agent function dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga agen AI (agent function, rational agent harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam besaran dan hubungan kunci pada agen AI (agent function, rational agent. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung agen AI (agent function, rational agent") dan subbab berikutnya ("Pertanyaan terbuka terkait agen AI (agent function, rational agent") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung agen AI (agent function, rational agent" sebagai bekal masuk; tanpa bekal itu, agen AI (agent function, rational agent kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait agen AI (agent function, rational agent", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kecerdasan Artifisial dan Pembelajaran Mesin, subbab ini menempati simpul yang menghubungkan besaran dan hubungan kunci pada agen AI (agent function, rational agent dengan pakem A* memakai heuristik jarak garis lurus; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada agen AI (agent function, rational agent, kekeliruan khas pembaca adalah tertukar antara agen AI (agent function dan rational agent, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>D. Pertanyaan terbuka terkait agen AI (agent function, rational agent</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan agen AI (agent function, rational agent secara tepat dalam rangkaian besaran dan hubungan kunci pada agen AI (agent function, rational agent. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok agen AI (agent function tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait agen AI (agent function dalam besaran dan hubungan kunci pada agen AI (agent function, rational agent</li>
    <li>Pokok rational agent pada subbab ini</li>
    <li>Kerangka: DFS menyelam satu cabang dan tak menjamin terpendek; dimensi hitung terkait: BFS menjamin jalur terpendek menurut jumlah langkah</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: agen AI (agent function, rational agent dipahami mengikuti pakem kelompok Fondasi AI: Pencarian, Logika, dan Agen — agen cerdas merasakan lingkungan lalu bertindak. Unsur istilah yang menyusunnya (agen AI (agent function; rational agent) diurai lebih dulu, sebab kekeliruan pada besaran dan hubungan kunci pada agen AI (agent function, rational agent umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada agen AI (agent function, rational agent bertumpu pada pakem kelompok ini: pencarian terinformasi memakai heuristik menuju goal. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal agen AI (agent function, rational agent dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi besaran dan hubungan kunci pada agen AI (agent function, rational agent diambil kasus yang memuat agen AI (agent function, lalu agen AI (agent function, rational agent dikerjakan mengikuti pakem minimax memilih hasil minimum terbaik bagi penentu langkah sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data agen AI (agent function dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga agen AI (agent function, rational agent harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam besaran dan hubungan kunci pada agen AI (agent function, rational agent. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai agen AI (agent function, rational agent") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan agen AI (agent function, rational agent") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai agen AI (agent function, rational agent" sebagai bekal masuk; tanpa bekal itu, agen AI (agent function, rational agent kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan agen AI (agent function, rational agent", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kecerdasan Artifisial dan Pembelajaran Mesin, subbab ini menempati simpul yang menghubungkan besaran dan hubungan kunci pada agen AI (agent function, rational agent dengan pakem DFS menyelam satu cabang dan tak menjamin terpendek; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>E. Teknik pengukuran yang terkait dengan agen AI (agent function, rational agent</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan agen AI (agent function, rational agent secara tepat dalam rangkaian besaran dan hubungan kunci pada agen AI (agent function, rational agent. Pada akhir subbab, pembaca sanggup membedakan agen AI (agent function dari rational agent dan memilih pendekatan yang tepat untuk masing-masing di dalam besaran dan hubungan kunci pada agen AI (agent function, rational agent.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan agen AI (agent function dalam besaran dan hubungan kunci pada agen AI (agent function, rational agent</li>
    <li>Pokok rational agent pada subbab ini</li>
    <li>Kerangka: DFS menyelam satu cabang dan tak menjamin terpendek; kerangka kerja terkait: BFS menjamin jalur terpendek menurut jumlah langkah</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti agen AI (agent function, rational agent sebagaimana dirumuskan pakem kelompok Fondasi AI: Pencarian, Logika, dan Agen: agen cerdas merasakan lingkungan lalu bertindak. Pembaca dikenalkan pada kosakata pokoknya — agen AI (agent function; rational agent — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di besaran dan hubungan kunci pada agen AI (agent function, rational agent, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur agen AI (agent function, rational agent diringkas oleh pakem kelompok berikut: DFS menyelam satu cabang dan tak menjamin terpendek. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi agen AI (agent function, rational agent pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus agen AI (agent function dari awal sampai akhir: rumusan soal, penerapan pakem BFS menjamin jalur terpendek menurut jumlah langkah pada agen AI (agent function, rational agent, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data agen AI (agent function yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang agen AI (agent function, rational agent dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam besaran dan hubungan kunci pada agen AI (agent function, rational agent. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait agen AI (agent function, rational agent") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam agen AI (agent function, rational agent") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait agen AI (agent function, rational agent" sebagai bekal masuk; tanpa bekal itu, agen AI (agent function, rational agent kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam agen AI (agent function, rational agent", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kecerdasan Artifisial dan Pembelajaran Mesin ditopang oleh pakem pencarian terinformasi memakai heuristik menuju goal; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil agen AI (agent function, rational agent sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada agen AI (agent function, rational agent rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam besaran dan hubungan kunci pada agen AI (agent function, rational agent. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem DFS menyelam satu cabang dan tak menjamin terpendek, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>F. Perbandingan dengan pendekatan lain dalam agen AI (agent function, rational agent</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan agen AI (agent function, rational agent secara tepat dalam rangkaian besaran dan hubungan kunci pada agen AI (agent function, rational agent. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil agen AI (agent function dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam agen AI (agent function dalam besaran dan hubungan kunci pada agen AI (agent function, rational agent</li>
    <li>Pokok rational agent pada subbab ini</li>
    <li>Kerangka: DFS menyelam satu cabang dan tak menjamin terpendek; dimensi hitung terkait: pencarian terinformasi memakai heuristik menuju goal</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: agen AI (agent function, rational agent dipahami mengikuti pakem kelompok Fondasi AI: Pencarian, Logika, dan Agen — agen cerdas merasakan lingkungan lalu bertindak. Unsur istilah yang menyusunnya (agen AI (agent function; rational agent) diurai lebih dulu, sebab kekeliruan pada besaran dan hubungan kunci pada agen AI (agent function, rational agent umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada agen AI (agent function, rational agent bertumpu pada pakem kelompok ini: BFS menjamin jalur terpendek menurut jumlah langkah. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal agen AI (agent function, rational agent dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi besaran dan hubungan kunci pada agen AI (agent function, rational agent diambil kasus yang memuat agen AI (agent function, lalu agen AI (agent function, rational agent dikerjakan mengikuti pakem minimax memilih hasil minimum terbaik bagi penentu langkah sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data agen AI (agent function dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga agen AI (agent function, rational agent harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam besaran dan hubungan kunci pada agen AI (agent function, rational agent. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan agen AI (agent function, rational agent") dan subbab berikutnya ("Sintesis sementara mengenai agen AI (agent function, rational agent") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan agen AI (agent function, rational agent" sebagai bekal masuk; tanpa bekal itu, agen AI (agent function, rational agent kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai agen AI (agent function, rational agent", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kecerdasan Artifisial dan Pembelajaran Mesin, subbab ini menempati simpul yang menghubungkan besaran dan hubungan kunci pada agen AI (agent function, rational agent dengan pakem A* memakai heuristik jarak garis lurus; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>G. Sintesis sementara mengenai agen AI (agent function, rational agent</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan agen AI (agent function, rational agent secara tepat dalam rangkaian besaran dan hubungan kunci pada agen AI (agent function, rational agent. Pada akhir subbab, pembaca sanggup membedakan agen AI (agent function dari rational agent dan memilih pendekatan yang tepat untuk masing-masing di dalam besaran dan hubungan kunci pada agen AI (agent function, rational agent.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai agen AI (agent function dalam besaran dan hubungan kunci pada agen AI (agent function, rational agent</li>
    <li>Pokok rational agent pada subbab ini</li>
    <li>Kerangka: pencarian terinformasi memakai heuristik menuju goal; dimensi hitung terkait: BFS menjamin jalur terpendek menurut jumlah langkah</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: agen AI (agent function, rational agent dipahami mengikuti pakem kelompok Fondasi AI: Pencarian, Logika, dan Agen — agen cerdas merasakan lingkungan lalu bertindak. Istilah penyusunnya — agen AI (agent function; rational agent — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam besaran dan hubungan kunci pada agen AI (agent function, rational agent. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada agen AI (agent function, rational agent bertumpu pada pakem kelompok ini: BFS menjamin jalur terpendek menurut jumlah langkah. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal agen AI (agent function, rational agent dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi besaran dan hubungan kunci pada agen AI (agent function, rational agent diambil kasus yang memuat agen AI (agent function, lalu agen AI (agent function, rational agent dikerjakan mengikuti pakem A* memakai heuristik jarak garis lurus sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data agen AI (agent function dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga agen AI (agent function, rational agent harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini besaran dan hubungan kunci pada agen AI (agent function, rational agent dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam agen AI (agent function, rational agent") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Perbandingan dengan pendekatan lain dalam agen AI (agent function, rational agent" sebagai bekal masuk; tanpa bekal itu, agen AI (agent function, rational agent kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal besaran dan hubungan kunci pada agen AI (agent function, rational agent untuk dipakai pada bab berikutnya, "Contoh penerapan gagasan aplikasi: robot, chatbot, game)". Dalam susunan cabang Kecerdasan Artifisial dan Pembelajaran Mesin, subbab ini menempati simpul yang menghubungkan besaran dan hubungan kunci pada agen AI (agent function, rational agent dengan pakem DFS menyelam satu cabang dan tak menjamin terpendek; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 6: Contoh penerapan gagasan aplikasi: robot, chatbot, game)</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Agen AI: Rasional, Persepsi, dan Aksi" (Bidang Ilmu Komputer, cabang Kecerdasan Artifisial dan Pembelajaran Mesin, kelompok Fondasi AI: Pencarian, Logika, dan Agen). Isi bab bergerak melalui bukti, data, dan contoh pendukung aplikasi: robot, chatbot, game); Penerapan aplikasi: robot, chatbot, game) pada kasus nyata; Teknik pengukuran yang terkait dengan aplikasi: robot, chatbot, game); Perbandingan dengan pendekatan lain dalam aplikasi: robot, chatbot, game). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan contoh penerapan gagasan aplikasi: robot, chatbot, game) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Bukti, data, dan contoh pendukung aplikasi: robot, chatbot, game)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi: robot, chatbot, game) secara tepat dalam rangkaian contoh penerapan gagasan aplikasi: robot, chatbot, game). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai aplikasi: robot — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam contoh penerapan gagasan aplikasi: robot, chatbot, game)</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung aplikasi: robot pada subbab ini</li>
    <li>Kerangka: minimax memilih hasil minimum terbaik bagi penentu langkah; kerangka kerja terkait: pencarian terinformasi memakai heuristik menuju goal</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aplikasi: robot, chatbot, game) sebagaimana dirumuskan pakem kelompok Fondasi AI: Pencarian, Logika, dan Agen: BFS menjamin jalur terpendek menurut jumlah langkah. Istilah penyusunnya — aplikasi: robot; chatbot; game) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam contoh penerapan gagasan aplikasi: robot, chatbot, game). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aplikasi: robot, chatbot, game) diringkas oleh pakem kelompok berikut: DFS menyelam satu cabang dan tak menjamin terpendek. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aplikasi: robot, chatbot, game) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aplikasi: robot dari awal sampai akhir: rumusan soal, penerapan pakem minimax memilih hasil minimum terbaik bagi penentu langkah pada aplikasi: robot, chatbot, game), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aplikasi: robot yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aplikasi: robot, chatbot, game) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam contoh penerapan gagasan aplikasi: robot, chatbot, game). Ruang subbab berikutnya ("Penerapan aplikasi: robot, chatbot, game) pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, aplikasi: robot, chatbot, game) meletakkan bekal bagi seluruh rangkaian contoh penerapan gagasan aplikasi: robot, chatbot, game). Ke depan, hasilnya diteruskan ke "Penerapan aplikasi: robot, chatbot, game) pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kecerdasan Artifisial dan Pembelajaran Mesin ditopang oleh pakem A* memakai heuristik jarak garis lurus; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aplikasi: robot, chatbot, game) sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>B. Penerapan aplikasi: robot, chatbot, game) pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi: robot, chatbot, game) secara tepat dalam rangkaian contoh penerapan gagasan aplikasi: robot, chatbot, game). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil aplikasi: robot dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan aplikasi: robot dalam contoh penerapan gagasan aplikasi: robot, chatbot, game)</li>
    <li>Pokok chatbot pada subbab ini</li>
    <li>Pokok game) pada kasus nyata pada subbab ini</li>
    <li>Kerangka: minimax memilih hasil minimum terbaik bagi penentu langkah; dimensi hitung terkait: A* memakai heuristik jarak garis lurus</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi: robot, chatbot, game), dibaca persis dalam pakem kelompok Fondasi AI: Pencarian, Logika, dan Agen: minimax memilih hasil minimum terbaik bagi penentu langkah. Istilah penyusunnya — aplikasi: robot; chatbot; game) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam contoh penerapan gagasan aplikasi: robot, chatbot, game). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: DFS menyelam satu cabang dan tak menjamin terpendek. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi: robot, chatbot, game).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi: robot, chatbot, game), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang contoh penerapan gagasan aplikasi: robot, chatbot, game) yang memuat aplikasi: robot: diketahui dan ditanyakan ditulis lebih dulu, pakem pencarian terinformasi memakai heuristik menuju goal diterapkan pada aplikasi: robot, chatbot, game) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi: robot diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi: robot, chatbot, game), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini contoh penerapan gagasan aplikasi: robot, chatbot, game) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung aplikasi: robot, chatbot, game)") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan aplikasi: robot, chatbot, game)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung aplikasi: robot, chatbot, game)" sebagai bekal masuk; tanpa bekal itu, aplikasi: robot, chatbot, game) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan aplikasi: robot, chatbot, game)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kecerdasan Artifisial dan Pembelajaran Mesin, pokok ini bertumpu pada pakem BFS menjamin jalur terpendek menurut jumlah langkah dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada aplikasi: robot, chatbot, game) ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (DFS menyelam satu cabang dan tak menjamin terpendek); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>C. Teknik pengukuran yang terkait dengan aplikasi: robot, chatbot, game)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi: robot, chatbot, game) secara tepat dalam rangkaian contoh penerapan gagasan aplikasi: robot, chatbot, game). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil aplikasi: robot dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan aplikasi: robot dalam contoh penerapan gagasan aplikasi: robot, chatbot, game)</li>
    <li>Pokok chatbot pada subbab ini</li>
    <li>Pokok game) pada subbab ini</li>
    <li>Kerangka: BFS menjamin jalur terpendek menurut jumlah langkah; dimensi hitung terkait: agen cerdas merasakan lingkungan lalu bertindak</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi: robot, chatbot, game), dibaca persis dalam pakem kelompok Fondasi AI: Pencarian, Logika, dan Agen: agen cerdas merasakan lingkungan lalu bertindak. Unsur istilah yang menyusunnya (aplikasi: robot; chatbot; game)) diurai lebih dulu, sebab kekeliruan pada contoh penerapan gagasan aplikasi: robot, chatbot, game) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: pencarian terinformasi memakai heuristik menuju goal. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi: robot, chatbot, game).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi: robot, chatbot, game), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang contoh penerapan gagasan aplikasi: robot, chatbot, game) yang memuat aplikasi: robot: diketahui dan ditanyakan ditulis lebih dulu, pakem minimax memilih hasil minimum terbaik bagi penentu langkah diterapkan pada aplikasi: robot, chatbot, game) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi: robot diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi: robot, chatbot, game), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam contoh penerapan gagasan aplikasi: robot, chatbot, game). Ruang subbab sebelumnya ("Penerapan aplikasi: robot, chatbot, game) pada kasus nyata") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam aplikasi: robot, chatbot, game)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan aplikasi: robot, chatbot, game) pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, aplikasi: robot, chatbot, game) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam aplikasi: robot, chatbot, game)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kecerdasan Artifisial dan Pembelajaran Mesin, pokok ini bertumpu pada pakem BFS menjamin jalur terpendek menurut jumlah langkah dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada aplikasi: robot, chatbot, game) ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (pencarian terinformasi memakai heuristik menuju goal); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>D. Perbandingan dengan pendekatan lain dalam aplikasi: robot, chatbot, game)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi: robot, chatbot, game) secara tepat dalam rangkaian contoh penerapan gagasan aplikasi: robot, chatbot, game). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai aplikasi: robot — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam aplikasi: robot dalam contoh penerapan gagasan aplikasi: robot, chatbot, game)</li>
    <li>Pokok chatbot pada subbab ini</li>
    <li>Pokok game) pada subbab ini</li>
    <li>Kerangka: BFS menjamin jalur terpendek menurut jumlah langkah; kerangka kerja terkait: DFS menyelam satu cabang dan tak menjamin terpendek</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi: robot, chatbot, game), dibaca persis dalam pakem kelompok Fondasi AI: Pencarian, Logika, dan Agen: DFS menyelam satu cabang dan tak menjamin terpendek. Istilah penyusunnya — aplikasi: robot; chatbot; game) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam contoh penerapan gagasan aplikasi: robot, chatbot, game). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: A* memakai heuristik jarak garis lurus. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi: robot, chatbot, game).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi: robot, chatbot, game), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang contoh penerapan gagasan aplikasi: robot, chatbot, game) yang memuat aplikasi: robot: diketahui dan ditanyakan ditulis lebih dulu, pakem BFS menjamin jalur terpendek menurut jumlah langkah diterapkan pada aplikasi: robot, chatbot, game) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi: robot diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi: robot, chatbot, game), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini contoh penerapan gagasan aplikasi: robot, chatbot, game) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan aplikasi: robot, chatbot, game)") dan subbab berikutnya ("Sintesis sementara mengenai aplikasi: robot, chatbot, game)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan aplikasi: robot, chatbot, game)" sebagai bekal masuk; tanpa bekal itu, aplikasi: robot, chatbot, game) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai aplikasi: robot, chatbot, game)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kecerdasan Artifisial dan Pembelajaran Mesin, pokok ini bertumpu pada pakem minimax memilih hasil minimum terbaik bagi penentu langkah dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>E. Sintesis sementara mengenai aplikasi: robot, chatbot, game)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi: robot, chatbot, game) secara tepat dalam rangkaian contoh penerapan gagasan aplikasi: robot, chatbot, game). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai aplikasi: robot — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai aplikasi: robot dalam contoh penerapan gagasan aplikasi: robot, chatbot, game)</li>
    <li>Pokok chatbot pada subbab ini</li>
    <li>Pokok game) pada subbab ini</li>
    <li>Kerangka: agen cerdas merasakan lingkungan lalu bertindak; kerangka kerja terkait: pencarian terinformasi memakai heuristik menuju goal</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi: robot, chatbot, game) dipahami mengikuti pakem kelompok Fondasi AI: Pencarian, Logika, dan Agen — BFS menjamin jalur terpendek menurut jumlah langkah. Unsur istilah yang menyusunnya (aplikasi: robot; chatbot; game)) diurai lebih dulu, sebab kekeliruan pada contoh penerapan gagasan aplikasi: robot, chatbot, game) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi: robot, chatbot, game) bertumpu pada pakem kelompok ini: pencarian terinformasi memakai heuristik menuju goal. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi: robot, chatbot, game) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi contoh penerapan gagasan aplikasi: robot, chatbot, game) diambil kasus yang memuat aplikasi: robot, lalu aplikasi: robot, chatbot, game) dikerjakan mengikuti pakem minimax memilih hasil minimum terbaik bagi penentu langkah sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi: robot dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi: robot, chatbot, game) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam contoh penerapan gagasan aplikasi: robot, chatbot, game). Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam aplikasi: robot, chatbot, game)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Perbandingan dengan pendekatan lain dalam aplikasi: robot, chatbot, game)" sebagai bekal masuk; tanpa bekal itu, aplikasi: robot, chatbot, game) kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal contoh penerapan gagasan aplikasi: robot, chatbot, game) untuk dipakai pada bab berikutnya, "Besaran dan hubungan kunci pada PEAS". Dalam susunan cabang Kecerdasan Artifisial dan Pembelajaran Mesin, subbab ini menempati simpul yang menghubungkan contoh penerapan gagasan aplikasi: robot, chatbot, game) dengan pakem A* memakai heuristik jarak garis lurus; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 7: Besaran dan hubungan kunci pada PEAS</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Agen AI: Rasional, Persepsi, dan Aksi" (Bidang Ilmu Komputer, cabang Kecerdasan Artifisial dan Pembelajaran Mesin, kelompok Fondasi AI: Pencarian, Logika, dan Agen). Isi bab bergerak melalui bukti, data, dan contoh pendukung PEAS; Batas keabsahan dan kegagalan model PEAS; Salah tafsir yang lazim mengenai PEAS; Pertanyaan terbuka terkait PEAS. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan besaran dan hubungan kunci pada PEAS sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Bukti, data, dan contoh pendukung PEAS</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan PEAS secara tepat dalam rangkaian besaran dan hubungan kunci pada PEAS. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil PEAS dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam besaran dan hubungan kunci pada PEAS</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung PEAS pada subbab ini</li>
    <li>Kerangka: minimax memilih hasil minimum terbaik bagi penentu langkah; kerangka kerja terkait: agen cerdas merasakan lingkungan lalu bertindak</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah PEAS, dibaca persis dalam pakem kelompok Fondasi AI: Pencarian, Logika, dan Agen: BFS menjamin jalur terpendek menurut jumlah langkah. Pembaca dikenalkan pada kosakata pokoknya — PEAS — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di besaran dan hubungan kunci pada PEAS, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: pencarian terinformasi memakai heuristik menuju goal. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks PEAS.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada PEAS, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang besaran dan hubungan kunci pada PEAS yang memuat PEAS: diketahui dan ditanyakan ditulis lebih dulu, pakem agen cerdas merasakan lingkungan lalu bertindak diterapkan pada PEAS baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada PEAS diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada PEAS, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini besaran dan hubungan kunci pada PEAS dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Batas keabsahan dan kegagalan model PEAS") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, PEAS meletakkan bekal bagi seluruh rangkaian besaran dan hubungan kunci pada PEAS. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model PEAS", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kecerdasan Artifisial dan Pembelajaran Mesin, pokok ini bertumpu pada pakem DFS menyelam satu cabang dan tak menjamin terpendek dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>B. Batas keabsahan dan kegagalan model PEAS</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan PEAS secara tepat dalam rangkaian besaran dan hubungan kunci pada PEAS. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil PEAS dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam besaran dan hubungan kunci pada PEAS</li>
    <li>Pokok kegagalan model PEAS pada subbab ini</li>
    <li>Kerangka: DFS menyelam satu cabang dan tak menjamin terpendek; dimensi hitung terkait: pencarian terinformasi memakai heuristik menuju goal</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: PEAS dipahami mengikuti pakem kelompok Fondasi AI: Pencarian, Logika, dan Agen — pencarian terinformasi memakai heuristik menuju goal. Unsur istilah yang menyusunnya (PEAS) diurai lebih dulu, sebab kekeliruan pada besaran dan hubungan kunci pada PEAS umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada PEAS bertumpu pada pakem kelompok ini: A* memakai heuristik jarak garis lurus. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal PEAS dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi besaran dan hubungan kunci pada PEAS diambil kasus yang memuat PEAS, lalu PEAS dikerjakan mengikuti pakem minimax memilih hasil minimum terbaik bagi penentu langkah sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data PEAS dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga PEAS harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini besaran dan hubungan kunci pada PEAS dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung PEAS") dan subbab berikutnya ("Salah tafsir yang lazim mengenai PEAS") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung PEAS" sebagai bekal masuk; tanpa bekal itu, PEAS kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai PEAS", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kecerdasan Artifisial dan Pembelajaran Mesin, subbab ini menempati simpul yang menghubungkan besaran dan hubungan kunci pada PEAS dengan pakem BFS menjamin jalur terpendek menurut jumlah langkah; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>C. Salah tafsir yang lazim mengenai PEAS</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan PEAS secara tepat dalam rangkaian besaran dan hubungan kunci pada PEAS. Pada akhir subbab, pembaca sanggup membedakan PEAS dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam besaran dan hubungan kunci pada PEAS.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai PEAS dalam besaran dan hubungan kunci pada PEAS</li>
    <li>Kerangka: agen cerdas merasakan lingkungan lalu bertindak; kerangka kerja terkait: BFS menjamin jalur terpendek menurut jumlah langkah</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: PEAS dipahami mengikuti pakem kelompok Fondasi AI: Pencarian, Logika, dan Agen — pencarian terinformasi memakai heuristik menuju goal. Unsur istilah yang menyusunnya (PEAS) diurai lebih dulu, sebab kekeliruan pada besaran dan hubungan kunci pada PEAS umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada PEAS bertumpu pada pakem kelompok ini: DFS menyelam satu cabang dan tak menjamin terpendek. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal PEAS dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi besaran dan hubungan kunci pada PEAS diambil kasus yang memuat PEAS, lalu PEAS dikerjakan mengikuti pakem A* memakai heuristik jarak garis lurus sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data PEAS dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga PEAS harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini besaran dan hubungan kunci pada PEAS dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model PEAS") dan subbab berikutnya ("Pertanyaan terbuka terkait PEAS") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model PEAS" sebagai bekal masuk; tanpa bekal itu, PEAS kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait PEAS", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kecerdasan Artifisial dan Pembelajaran Mesin, subbab ini menempati simpul yang menghubungkan besaran dan hubungan kunci pada PEAS dengan pakem agen cerdas merasakan lingkungan lalu bertindak; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada PEAS, kekeliruan khas pembaca adalah tertukar antara PEAS dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>D. Pertanyaan terbuka terkait PEAS</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan PEAS secara tepat dalam rangkaian besaran dan hubungan kunci pada PEAS. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok PEAS tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait PEAS dalam besaran dan hubungan kunci pada PEAS</li>
    <li>Kerangka: minimax memilih hasil minimum terbaik bagi penentu langkah; dimensi hitung terkait: pencarian terinformasi memakai heuristik menuju goal</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti PEAS sebagaimana dirumuskan pakem kelompok Fondasi AI: Pencarian, Logika, dan Agen: DFS menyelam satu cabang dan tak menjamin terpendek. Pembaca dikenalkan pada kosakata pokoknya — PEAS — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di besaran dan hubungan kunci pada PEAS, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur PEAS diringkas oleh pakem kelompok berikut: agen cerdas merasakan lingkungan lalu bertindak. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi PEAS pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus PEAS dari awal sampai akhir: rumusan soal, penerapan pakem A* memakai heuristik jarak garis lurus pada PEAS, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data PEAS yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang PEAS dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam besaran dan hubungan kunci pada PEAS. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai PEAS") dan subbab berikutnya ("Sejarah singkat pemahaman tentang PEAS") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai PEAS" sebagai bekal masuk; tanpa bekal itu, PEAS kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang PEAS", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kecerdasan Artifisial dan Pembelajaran Mesin ditopang oleh pakem BFS menjamin jalur terpendek menurut jumlah langkah; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil PEAS sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>E. Sejarah singkat pemahaman tentang PEAS</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan PEAS secara tepat dalam rangkaian besaran dan hubungan kunci pada PEAS. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok PEAS tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang PEAS dalam besaran dan hubungan kunci pada PEAS</li>
    <li>Kerangka: minimax memilih hasil minimum terbaik bagi penentu langkah; kerangka kerja terkait: pencarian terinformasi memakai heuristik menuju goal</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti PEAS sebagaimana dirumuskan pakem kelompok Fondasi AI: Pencarian, Logika, dan Agen: A* memakai heuristik jarak garis lurus. Unsur istilah yang menyusunnya (PEAS) diurai lebih dulu, sebab kekeliruan pada besaran dan hubungan kunci pada PEAS umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur PEAS diringkas oleh pakem kelompok berikut: pencarian terinformasi memakai heuristik menuju goal. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi PEAS pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus PEAS dari awal sampai akhir: rumusan soal, penerapan pakem agen cerdas merasakan lingkungan lalu bertindak pada PEAS, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data PEAS yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang PEAS dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini besaran dan hubungan kunci pada PEAS dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait PEAS") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam PEAS") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait PEAS" sebagai bekal masuk; tanpa bekal itu, PEAS kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam PEAS", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kecerdasan Artifisial dan Pembelajaran Mesin ditopang oleh pakem DFS menyelam satu cabang dan tak menjamin terpendek; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil PEAS sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>F. Perbandingan dengan pendekatan lain dalam PEAS</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan PEAS secara tepat dalam rangkaian besaran dan hubungan kunci pada PEAS. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai PEAS — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam PEAS dalam besaran dan hubungan kunci pada PEAS</li>
    <li>Kerangka: pencarian terinformasi memakai heuristik menuju goal; kerangka kerja terkait: minimax memilih hasil minimum terbaik bagi penentu langkah</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: PEAS dipahami mengikuti pakem kelompok Fondasi AI: Pencarian, Logika, dan Agen — DFS menyelam satu cabang dan tak menjamin terpendek. Istilah penyusunnya — PEAS — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam besaran dan hubungan kunci pada PEAS. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada PEAS bertumpu pada pakem kelompok ini: BFS menjamin jalur terpendek menurut jumlah langkah. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal PEAS dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi besaran dan hubungan kunci pada PEAS diambil kasus yang memuat PEAS, lalu PEAS dikerjakan mengikuti pakem agen cerdas merasakan lingkungan lalu bertindak sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data PEAS dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga PEAS harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini besaran dan hubungan kunci pada PEAS dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang PEAS") dan subbab berikutnya ("Sintesis sementara mengenai PEAS") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang PEAS" sebagai bekal masuk; tanpa bekal itu, PEAS kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai PEAS", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kecerdasan Artifisial dan Pembelajaran Mesin, subbab ini menempati simpul yang menghubungkan besaran dan hubungan kunci pada PEAS dengan pakem minimax memilih hasil minimum terbaik bagi penentu langkah; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>G. Sintesis sementara mengenai PEAS</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan PEAS secara tepat dalam rangkaian besaran dan hubungan kunci pada PEAS. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil PEAS dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai PEAS dalam besaran dan hubungan kunci pada PEAS</li>
    <li>Kerangka: DFS menyelam satu cabang dan tak menjamin terpendek; kerangka kerja terkait: agen cerdas merasakan lingkungan lalu bertindak</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: PEAS dipahami mengikuti pakem kelompok Fondasi AI: Pencarian, Logika, dan Agen — pencarian terinformasi memakai heuristik menuju goal. Unsur istilah yang menyusunnya (PEAS) diurai lebih dulu, sebab kekeliruan pada besaran dan hubungan kunci pada PEAS umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada PEAS bertumpu pada pakem kelompok ini: agen cerdas merasakan lingkungan lalu bertindak. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal PEAS dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi besaran dan hubungan kunci pada PEAS diambil kasus yang memuat PEAS, lalu PEAS dikerjakan mengikuti pakem minimax memilih hasil minimum terbaik bagi penentu langkah sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data PEAS dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga PEAS harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini besaran dan hubungan kunci pada PEAS dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam PEAS") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Perbandingan dengan pendekatan lain dalam PEAS" sebagai bekal masuk; tanpa bekal itu, PEAS kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal besaran dan hubungan kunci pada PEAS untuk dipakai pada bab berikutnya, "Bukti dan data mengenai reflex, goal-based, utility-based agent". Dalam susunan cabang Kecerdasan Artifisial dan Pembelajaran Mesin, subbab ini menempati simpul yang menghubungkan besaran dan hubungan kunci pada PEAS dengan pakem DFS menyelam satu cabang dan tak menjamin terpendek; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 8: Bukti dan data mengenai reflex, goal-based, utility-based agent</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Agen AI: Rasional, Persepsi, dan Aksi" (Bidang Ilmu Komputer, cabang Kecerdasan Artifisial dan Pembelajaran Mesin, kelompok Fondasi AI: Pencarian, Logika, dan Agen). Isi bab bergerak melalui pengertian reflex, goal-based, utility-based agent dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar reflex, goal-based, utility-based agent; Penerapan reflex, goal-based, utility-based agent pada kasus nyata; Teknik pengukuran yang terkait dengan reflex, goal-based, utility-based agent. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan bukti dan data mengenai reflex, goal-based, utility-based agent sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian reflex, goal-based, utility-based agent dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan reflex, goal-based, utility-based agent secara tepat dalam rangkaian bukti dan data mengenai reflex, goal-based, utility-based agent. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai reflex — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian reflex dalam bukti dan data mengenai reflex, goal-based, utility-based agent</li>
    <li>Pokok goal-based pada subbab ini</li>
    <li>Pokok utility-based agent pada subbab ini</li>
    <li>Kerangka: agen cerdas merasakan lingkungan lalu bertindak; kerangka kerja terkait: BFS menjamin jalur terpendek menurut jumlah langkah</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: reflex, goal-based, utility-based agent dipahami mengikuti pakem kelompok Fondasi AI: Pencarian, Logika, dan Agen — pencarian terinformasi memakai heuristik menuju goal. Pembaca dikenalkan pada kosakata pokoknya — reflex; goal-based; utility-based agent — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di bukti dan data mengenai reflex, goal-based, utility-based agent, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada reflex, goal-based, utility-based agent bertumpu pada pakem kelompok ini: DFS menyelam satu cabang dan tak menjamin terpendek. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal reflex, goal-based, utility-based agent dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi bukti dan data mengenai reflex, goal-based, utility-based agent diambil kasus yang memuat reflex, lalu reflex, goal-based, utility-based agent dikerjakan mengikuti pakem BFS menjamin jalur terpendek menurut jumlah langkah sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data reflex dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga reflex, goal-based, utility-based agent harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam bukti dan data mengenai reflex, goal-based, utility-based agent. Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar reflex, goal-based, utility-based agent") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, reflex, goal-based, utility-based agent meletakkan bekal bagi seluruh rangkaian bukti dan data mengenai reflex, goal-based, utility-based agent. Ke depan, hasilnya diteruskan ke "Besaran penentu dan hubungan dasar reflex, goal-based, utility-based agent", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kecerdasan Artifisial dan Pembelajaran Mesin, subbab ini menempati simpul yang menghubungkan bukti dan data mengenai reflex, goal-based, utility-based agent dengan pakem agen cerdas merasakan lingkungan lalu bertindak; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar reflex, goal-based, utility-based agent</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan reflex, goal-based, utility-based agent secara tepat dalam rangkaian bukti dan data mengenai reflex, goal-based, utility-based agent. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok reflex tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam bukti dan data mengenai reflex, goal-based, utility-based agent</li>
    <li>Pokok hubungan dasar reflex pada subbab ini</li>
    <li>Pokok goal-based pada subbab ini</li>
    <li>Kerangka: pencarian terinformasi memakai heuristik menuju goal; kerangka kerja terkait: BFS menjamin jalur terpendek menurut jumlah langkah</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah reflex, goal-based, utility-based agent, dibaca persis dalam pakem kelompok Fondasi AI: Pencarian, Logika, dan Agen: BFS menjamin jalur terpendek menurut jumlah langkah. Unsur istilah yang menyusunnya (reflex; goal-based; utility-based agent) diurai lebih dulu, sebab kekeliruan pada bukti dan data mengenai reflex, goal-based, utility-based agent umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: minimax memilih hasil minimum terbaik bagi penentu langkah. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks reflex, goal-based, utility-based agent.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada reflex, goal-based, utility-based agent, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang bukti dan data mengenai reflex, goal-based, utility-based agent yang memuat reflex: diketahui dan ditanyakan ditulis lebih dulu, pakem A* memakai heuristik jarak garis lurus diterapkan pada reflex, goal-based, utility-based agent baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada reflex diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada reflex, goal-based, utility-based agent, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini bukti dan data mengenai reflex, goal-based, utility-based agent dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pengertian reflex, goal-based, utility-based agent dan kedudukannya dalam bab ini") dan subbab berikutnya ("Penerapan reflex, goal-based, utility-based agent pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian reflex, goal-based, utility-based agent dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, reflex, goal-based, utility-based agent kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan reflex, goal-based, utility-based agent pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kecerdasan Artifisial dan Pembelajaran Mesin, pokok ini bertumpu pada pakem DFS menyelam satu cabang dan tak menjamin terpendek dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada reflex, goal-based, utility-based agent ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (minimax memilih hasil minimum terbaik bagi penentu langkah); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>C. Penerapan reflex, goal-based, utility-based agent pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan reflex, goal-based, utility-based agent secara tepat dalam rangkaian bukti dan data mengenai reflex, goal-based, utility-based agent. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok reflex tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan reflex dalam bukti dan data mengenai reflex, goal-based, utility-based agent</li>
    <li>Pokok goal-based pada subbab ini</li>
    <li>Pokok utility-based agent pada kasus nyata pada subbab ini</li>
    <li>Kerangka: BFS menjamin jalur terpendek menurut jumlah langkah; dimensi hitung terkait: A* memakai heuristik jarak garis lurus</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah reflex, goal-based, utility-based agent, dibaca persis dalam pakem kelompok Fondasi AI: Pencarian, Logika, dan Agen: minimax memilih hasil minimum terbaik bagi penentu langkah. Pembaca dikenalkan pada kosakata pokoknya — reflex; goal-based; utility-based agent — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di bukti dan data mengenai reflex, goal-based, utility-based agent, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: DFS menyelam satu cabang dan tak menjamin terpendek. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks reflex, goal-based, utility-based agent.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada reflex, goal-based, utility-based agent, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang bukti dan data mengenai reflex, goal-based, utility-based agent yang memuat reflex: diketahui dan ditanyakan ditulis lebih dulu, pakem BFS menjamin jalur terpendek menurut jumlah langkah diterapkan pada reflex, goal-based, utility-based agent baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada reflex diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada reflex, goal-based, utility-based agent, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini bukti dan data mengenai reflex, goal-based, utility-based agent dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar reflex, goal-based, utility-based agent") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan reflex, goal-based, utility-based agent") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar reflex, goal-based, utility-based agent" sebagai bekal masuk; tanpa bekal itu, reflex, goal-based, utility-based agent kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan reflex, goal-based, utility-based agent", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kecerdasan Artifisial dan Pembelajaran Mesin, pokok ini bertumpu pada pakem pencarian terinformasi memakai heuristik menuju goal dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada reflex, goal-based, utility-based agent ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (DFS menyelam satu cabang dan tak menjamin terpendek); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>D. Teknik pengukuran yang terkait dengan reflex, goal-based, utility-based agent</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan reflex, goal-based, utility-based agent secara tepat dalam rangkaian bukti dan data mengenai reflex, goal-based, utility-based agent. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil reflex dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan reflex dalam bukti dan data mengenai reflex, goal-based, utility-based agent</li>
    <li>Pokok goal-based pada subbab ini</li>
    <li>Pokok utility-based agent pada subbab ini</li>
    <li>Kerangka: A* memakai heuristik jarak garis lurus; kerangka kerja terkait: DFS menyelam satu cabang dan tak menjamin terpendek</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti reflex, goal-based, utility-based agent sebagaimana dirumuskan pakem kelompok Fondasi AI: Pencarian, Logika, dan Agen: pencarian terinformasi memakai heuristik menuju goal. Istilah penyusunnya — reflex; goal-based; utility-based agent — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam bukti dan data mengenai reflex, goal-based, utility-based agent. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur reflex, goal-based, utility-based agent diringkas oleh pakem kelompok berikut: BFS menjamin jalur terpendek menurut jumlah langkah. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi reflex, goal-based, utility-based agent pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus reflex dari awal sampai akhir: rumusan soal, penerapan pakem minimax memilih hasil minimum terbaik bagi penentu langkah pada reflex, goal-based, utility-based agent, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data reflex yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang reflex, goal-based, utility-based agent dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam bukti dan data mengenai reflex, goal-based, utility-based agent. Ruang subbab sebelumnya ("Penerapan reflex, goal-based, utility-based agent pada kasus nyata") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam reflex, goal-based, utility-based agent") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan reflex, goal-based, utility-based agent pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, reflex, goal-based, utility-based agent kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam reflex, goal-based, utility-based agent", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kecerdasan Artifisial dan Pembelajaran Mesin ditopang oleh pakem A* memakai heuristik jarak garis lurus; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil reflex, goal-based, utility-based agent sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada reflex, goal-based, utility-based agent rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam bukti dan data mengenai reflex, goal-based, utility-based agent. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem BFS menjamin jalur terpendek menurut jumlah langkah, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>E. Perbandingan dengan pendekatan lain dalam reflex, goal-based, utility-based agent</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan reflex, goal-based, utility-based agent secara tepat dalam rangkaian bukti dan data mengenai reflex, goal-based, utility-based agent. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai reflex — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam reflex dalam bukti dan data mengenai reflex, goal-based, utility-based agent</li>
    <li>Pokok goal-based pada subbab ini</li>
    <li>Pokok utility-based agent pada subbab ini</li>
    <li>Kerangka: pencarian terinformasi memakai heuristik menuju goal; dimensi hitung terkait: DFS menyelam satu cabang dan tak menjamin terpendek</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: reflex, goal-based, utility-based agent dipahami mengikuti pakem kelompok Fondasi AI: Pencarian, Logika, dan Agen — pencarian terinformasi memakai heuristik menuju goal. Istilah penyusunnya — reflex; goal-based; utility-based agent — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam bukti dan data mengenai reflex, goal-based, utility-based agent. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada reflex, goal-based, utility-based agent bertumpu pada pakem kelompok ini: A* memakai heuristik jarak garis lurus. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal reflex, goal-based, utility-based agent dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi bukti dan data mengenai reflex, goal-based, utility-based agent diambil kasus yang memuat reflex, lalu reflex, goal-based, utility-based agent dikerjakan mengikuti pakem DFS menyelam satu cabang dan tak menjamin terpendek sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data reflex dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga reflex, goal-based, utility-based agent harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam bukti dan data mengenai reflex, goal-based, utility-based agent. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan reflex, goal-based, utility-based agent") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan reflex, goal-based, utility-based agent" sebagai bekal masuk; tanpa bekal itu, reflex, goal-based, utility-based agent kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal bukti dan data mengenai reflex, goal-based, utility-based agent untuk dipakai pada bab berikutnya, "Teknik analisis terkait agen AI (agent function, rational agent". Dalam susunan cabang Kecerdasan Artifisial dan Pembelajaran Mesin, subbab ini menempati simpul yang menghubungkan bukti dan data mengenai reflex, goal-based, utility-based agent dengan pakem BFS menjamin jalur terpendek menurut jumlah langkah; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 9: Teknik analisis terkait agen AI (agent function, rational agent</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Agen AI: Rasional, Persepsi, dan Aksi" (Bidang Ilmu Komputer, cabang Kecerdasan Artifisial dan Pembelajaran Mesin, kelompok Fondasi AI: Pencarian, Logika, dan Agen). Isi bab bergerak melalui besaran penentu dan hubungan dasar agen AI (agent function, rational agent; Mekanisme agen AI (agent function, rational agent langkah demi langkah; Batas keabsahan dan kegagalan model agen AI (agent function, rational agent; Sejarah singkat pemahaman tentang agen AI (agent function, rational agent. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan teknik analisis terkait agen AI (agent function, rational agent sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar agen AI (agent function, rational agent</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan agen AI (agent function, rational agent secara tepat dalam rangkaian teknik analisis terkait agen AI (agent function, rational agent. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil agen AI (agent function dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam teknik analisis terkait agen AI (agent function, rational agent</li>
    <li>Pokok hubungan dasar agen AI (agent function pada subbab ini</li>
    <li>Pokok rational agent pada subbab ini</li>
    <li>Kerangka: A* memakai heuristik jarak garis lurus; dimensi hitung terkait: BFS menjamin jalur terpendek menurut jumlah langkah</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti agen AI (agent function, rational agent sebagaimana dirumuskan pakem kelompok Fondasi AI: Pencarian, Logika, dan Agen: agen cerdas merasakan lingkungan lalu bertindak. Unsur istilah yang menyusunnya (agen AI (agent function; rational agent) diurai lebih dulu, sebab kekeliruan pada teknik analisis terkait agen AI (agent function, rational agent umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur agen AI (agent function, rational agent diringkas oleh pakem kelompok berikut: pencarian terinformasi memakai heuristik menuju goal. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi agen AI (agent function, rational agent pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus agen AI (agent function dari awal sampai akhir: rumusan soal, penerapan pakem BFS menjamin jalur terpendek menurut jumlah langkah pada agen AI (agent function, rational agent, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data agen AI (agent function yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang agen AI (agent function, rational agent dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam teknik analisis terkait agen AI (agent function, rational agent. Ruang subbab berikutnya ("Mekanisme agen AI (agent function, rational agent langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, agen AI (agent function, rational agent meletakkan bekal bagi seluruh rangkaian teknik analisis terkait agen AI (agent function, rational agent. Ke depan, hasilnya diteruskan ke "Mekanisme agen AI (agent function, rational agent langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kecerdasan Artifisial dan Pembelajaran Mesin ditopang oleh pakem A* memakai heuristik jarak garis lurus; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil agen AI (agent function, rational agent sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada agen AI (agent function, rational agent rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam teknik analisis terkait agen AI (agent function, rational agent. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem pencarian terinformasi memakai heuristik menuju goal, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>B. Mekanisme agen AI (agent function, rational agent langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan agen AI (agent function, rational agent secara tepat dalam rangkaian teknik analisis terkait agen AI (agent function, rational agent. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil agen AI (agent function dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme agen AI (agent function dalam teknik analisis terkait agen AI (agent function, rational agent</li>
    <li>Pokok rational agent langkah demi langkah pada subbab ini</li>
    <li>Kerangka: BFS menjamin jalur terpendek menurut jumlah langkah; kerangka kerja terkait: DFS menyelam satu cabang dan tak menjamin terpendek</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti agen AI (agent function, rational agent sebagaimana dirumuskan pakem kelompok Fondasi AI: Pencarian, Logika, dan Agen: agen cerdas merasakan lingkungan lalu bertindak. Istilah penyusunnya — agen AI (agent function; rational agent — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam teknik analisis terkait agen AI (agent function, rational agent. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur agen AI (agent function, rational agent diringkas oleh pakem kelompok berikut: A* memakai heuristik jarak garis lurus. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi agen AI (agent function, rational agent pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus agen AI (agent function dari awal sampai akhir: rumusan soal, penerapan pakem DFS menyelam satu cabang dan tak menjamin terpendek pada agen AI (agent function, rational agent, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data agen AI (agent function yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang agen AI (agent function, rational agent dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam teknik analisis terkait agen AI (agent function, rational agent. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar agen AI (agent function, rational agent") dan subbab berikutnya ("Batas keabsahan dan kegagalan model agen AI (agent function, rational agent") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar agen AI (agent function, rational agent" sebagai bekal masuk; tanpa bekal itu, agen AI (agent function, rational agent kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model agen AI (agent function, rational agent", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kecerdasan Artifisial dan Pembelajaran Mesin ditopang oleh pakem pencarian terinformasi memakai heuristik menuju goal; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil agen AI (agent function, rational agent sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada agen AI (agent function, rational agent rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam teknik analisis terkait agen AI (agent function, rational agent. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem A* memakai heuristik jarak garis lurus, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>C. Batas keabsahan dan kegagalan model agen AI (agent function, rational agent</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan agen AI (agent function, rational agent secara tepat dalam rangkaian teknik analisis terkait agen AI (agent function, rational agent. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai agen AI (agent function — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam teknik analisis terkait agen AI (agent function, rational agent</li>
    <li>Pokok kegagalan model agen AI (agent function pada subbab ini</li>
    <li>Pokok rational agent pada subbab ini</li>
    <li>Kerangka: DFS menyelam satu cabang dan tak menjamin terpendek; kerangka kerja terkait: BFS menjamin jalur terpendek menurut jumlah langkah</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah agen AI (agent function, rational agent, dibaca persis dalam pakem kelompok Fondasi AI: Pencarian, Logika, dan Agen: agen cerdas merasakan lingkungan lalu bertindak. Unsur istilah yang menyusunnya (agen AI (agent function; rational agent) diurai lebih dulu, sebab kekeliruan pada teknik analisis terkait agen AI (agent function, rational agent umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: pencarian terinformasi memakai heuristik menuju goal. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks agen AI (agent function, rational agent.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada agen AI (agent function, rational agent, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang teknik analisis terkait agen AI (agent function, rational agent yang memuat agen AI (agent function: diketahui dan ditanyakan ditulis lebih dulu, pakem A* memakai heuristik jarak garis lurus diterapkan pada agen AI (agent function, rational agent baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada agen AI (agent function diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada agen AI (agent function, rational agent, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam teknik analisis terkait agen AI (agent function, rational agent. Ruang subbab sebelumnya ("Mekanisme agen AI (agent function, rational agent langkah demi langkah") dan subbab berikutnya ("Sejarah singkat pemahaman tentang agen AI (agent function, rational agent") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme agen AI (agent function, rational agent langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, agen AI (agent function, rational agent kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang agen AI (agent function, rational agent", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kecerdasan Artifisial dan Pembelajaran Mesin, pokok ini bertumpu pada pakem DFS menyelam satu cabang dan tak menjamin terpendek dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>D. Sejarah singkat pemahaman tentang agen AI (agent function, rational agent</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan agen AI (agent function, rational agent secara tepat dalam rangkaian teknik analisis terkait agen AI (agent function, rational agent. Pada akhir subbab, pembaca sanggup membedakan agen AI (agent function dari rational agent dan memilih pendekatan yang tepat untuk masing-masing di dalam teknik analisis terkait agen AI (agent function, rational agent.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang agen AI (agent function dalam teknik analisis terkait agen AI (agent function, rational agent</li>
    <li>Pokok rational agent pada subbab ini</li>
    <li>Kerangka: DFS menyelam satu cabang dan tak menjamin terpendek; dimensi hitung terkait: minimax memilih hasil minimum terbaik bagi penentu langkah</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah agen AI (agent function, rational agent, dibaca persis dalam pakem kelompok Fondasi AI: Pencarian, Logika, dan Agen: agen cerdas merasakan lingkungan lalu bertindak. Istilah penyusunnya — agen AI (agent function; rational agent — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam teknik analisis terkait agen AI (agent function, rational agent. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: minimax memilih hasil minimum terbaik bagi penentu langkah. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks agen AI (agent function, rational agent.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada agen AI (agent function, rational agent, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang teknik analisis terkait agen AI (agent function, rational agent yang memuat agen AI (agent function: diketahui dan ditanyakan ditulis lebih dulu, pakem A* memakai heuristik jarak garis lurus diterapkan pada agen AI (agent function, rational agent baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada agen AI (agent function diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada agen AI (agent function, rational agent, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam teknik analisis terkait agen AI (agent function, rational agent. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model agen AI (agent function, rational agent") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam agen AI (agent function, rational agent") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model agen AI (agent function, rational agent" sebagai bekal masuk; tanpa bekal itu, agen AI (agent function, rational agent kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam agen AI (agent function, rational agent", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kecerdasan Artifisial dan Pembelajaran Mesin, pokok ini bertumpu pada pakem DFS menyelam satu cabang dan tak menjamin terpendek dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>E. Perbandingan dengan pendekatan lain dalam agen AI (agent function, rational agent</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan agen AI (agent function, rational agent secara tepat dalam rangkaian teknik analisis terkait agen AI (agent function, rational agent. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil agen AI (agent function dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam agen AI (agent function dalam teknik analisis terkait agen AI (agent function, rational agent</li>
    <li>Pokok rational agent pada subbab ini</li>
    <li>Kerangka: agen cerdas merasakan lingkungan lalu bertindak; kerangka kerja terkait: DFS menyelam satu cabang dan tak menjamin terpendek</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah agen AI (agent function, rational agent, dibaca persis dalam pakem kelompok Fondasi AI: Pencarian, Logika, dan Agen: agen cerdas merasakan lingkungan lalu bertindak. Pembaca dikenalkan pada kosakata pokoknya — agen AI (agent function; rational agent — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di teknik analisis terkait agen AI (agent function, rational agent, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: pencarian terinformasi memakai heuristik menuju goal. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks agen AI (agent function, rational agent.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada agen AI (agent function, rational agent, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang teknik analisis terkait agen AI (agent function, rational agent yang memuat agen AI (agent function: diketahui dan ditanyakan ditulis lebih dulu, pakem BFS menjamin jalur terpendek menurut jumlah langkah diterapkan pada agen AI (agent function, rational agent baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada agen AI (agent function diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada agen AI (agent function, rational agent, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini teknik analisis terkait agen AI (agent function, rational agent dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang agen AI (agent function, rational agent") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang agen AI (agent function, rational agent" sebagai bekal masuk; tanpa bekal itu, agen AI (agent function, rational agent kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal teknik analisis terkait agen AI (agent function, rational agent untuk dipakai pada bab berikutnya, "Aplikasi: robot, chatbot, game)". Pada peta cabang Kecerdasan Artifisial dan Pembelajaran Mesin, pokok ini bertumpu pada pakem minimax memilih hasil minimum terbaik bagi penentu langkah dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 10: Aplikasi: robot, chatbot, game)</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Agen AI: Rasional, Persepsi, dan Aksi" (Bidang Ilmu Komputer, cabang Kecerdasan Artifisial dan Pembelajaran Mesin, kelompok Fondasi AI: Pencarian, Logika, dan Agen). Isi bab bergerak melalui mekanisme aplikasi: robot, chatbot, game) langkah demi langkah; Batas keabsahan dan kegagalan model aplikasi: robot, chatbot, game); Salah tafsir yang lazim mengenai aplikasi: robot, chatbot, game); Sejarah singkat pemahaman tentang aplikasi: robot, chatbot, game). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan aplikasi: robot, chatbot, game) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Mekanisme aplikasi: robot, chatbot, game) langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi: robot, chatbot, game) secara tepat dalam rangkaian aplikasi: robot, chatbot, game). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil aplikasi: robot dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme aplikasi: robot dalam aplikasi: robot, chatbot, game)</li>
    <li>Pokok chatbot pada subbab ini</li>
    <li>Pokok game) langkah demi langkah pada subbab ini</li>
    <li>Kerangka: pencarian terinformasi memakai heuristik menuju goal; dimensi hitung terkait: minimax memilih hasil minimum terbaik bagi penentu langkah</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi: robot, chatbot, game) dipahami mengikuti pakem kelompok Fondasi AI: Pencarian, Logika, dan Agen — A* memakai heuristik jarak garis lurus. Unsur istilah yang menyusunnya (aplikasi: robot; chatbot; game)) diurai lebih dulu, sebab kekeliruan pada aplikasi: robot, chatbot, game) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi: robot, chatbot, game) bertumpu pada pakem kelompok ini: pencarian terinformasi memakai heuristik menuju goal. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi: robot, chatbot, game) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi aplikasi: robot, chatbot, game) diambil kasus yang memuat aplikasi: robot, lalu aplikasi: robot, chatbot, game) dikerjakan mengikuti pakem agen cerdas merasakan lingkungan lalu bertindak sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi: robot dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi: robot, chatbot, game) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam aplikasi: robot, chatbot, game). Ruang subbab berikutnya ("Batas keabsahan dan kegagalan model aplikasi: robot, chatbot, game)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, aplikasi: robot, chatbot, game) meletakkan bekal bagi seluruh rangkaian aplikasi: robot, chatbot, game). Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model aplikasi: robot, chatbot, game)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kecerdasan Artifisial dan Pembelajaran Mesin, subbab ini menempati simpul yang menghubungkan aplikasi: robot, chatbot, game) dengan pakem BFS menjamin jalur terpendek menurut jumlah langkah; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada aplikasi: robot, chatbot, game), kekeliruan khas pembaca adalah tertukar antara aplikasi: robot dan chatbot, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>B. Batas keabsahan dan kegagalan model aplikasi: robot, chatbot, game)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi: robot, chatbot, game) secara tepat dalam rangkaian aplikasi: robot, chatbot, game). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai aplikasi: robot — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam aplikasi: robot, chatbot, game)</li>
    <li>Pokok kegagalan model aplikasi: robot pada subbab ini</li>
    <li>Pokok chatbot pada subbab ini</li>
    <li>Kerangka: BFS menjamin jalur terpendek menurut jumlah langkah; kerangka kerja terkait: DFS menyelam satu cabang dan tak menjamin terpendek</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aplikasi: robot, chatbot, game) sebagaimana dirumuskan pakem kelompok Fondasi AI: Pencarian, Logika, dan Agen: minimax memilih hasil minimum terbaik bagi penentu langkah. Istilah penyusunnya — aplikasi: robot; chatbot; game) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam aplikasi: robot, chatbot, game). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aplikasi: robot, chatbot, game) diringkas oleh pakem kelompok berikut: A* memakai heuristik jarak garis lurus. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aplikasi: robot, chatbot, game) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aplikasi: robot dari awal sampai akhir: rumusan soal, penerapan pakem BFS menjamin jalur terpendek menurut jumlah langkah pada aplikasi: robot, chatbot, game), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aplikasi: robot yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aplikasi: robot, chatbot, game) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini aplikasi: robot, chatbot, game) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Mekanisme aplikasi: robot, chatbot, game) langkah demi langkah") dan subbab berikutnya ("Salah tafsir yang lazim mengenai aplikasi: robot, chatbot, game)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme aplikasi: robot, chatbot, game) langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, aplikasi: robot, chatbot, game) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai aplikasi: robot, chatbot, game)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kecerdasan Artifisial dan Pembelajaran Mesin ditopang oleh pakem DFS menyelam satu cabang dan tak menjamin terpendek; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aplikasi: robot, chatbot, game) sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>C. Salah tafsir yang lazim mengenai aplikasi: robot, chatbot, game)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi: robot, chatbot, game) secara tepat dalam rangkaian aplikasi: robot, chatbot, game). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok aplikasi: robot tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai aplikasi: robot dalam aplikasi: robot, chatbot, game)</li>
    <li>Pokok chatbot pada subbab ini</li>
    <li>Pokok game) pada subbab ini</li>
    <li>Kerangka: DFS menyelam satu cabang dan tak menjamin terpendek; kerangka kerja terkait: BFS menjamin jalur terpendek menurut jumlah langkah</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi: robot, chatbot, game), dibaca persis dalam pakem kelompok Fondasi AI: Pencarian, Logika, dan Agen: BFS menjamin jalur terpendek menurut jumlah langkah. Istilah penyusunnya — aplikasi: robot; chatbot; game) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam aplikasi: robot, chatbot, game). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: agen cerdas merasakan lingkungan lalu bertindak. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi: robot, chatbot, game).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi: robot, chatbot, game), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang aplikasi: robot, chatbot, game) yang memuat aplikasi: robot: diketahui dan ditanyakan ditulis lebih dulu, pakem A* memakai heuristik jarak garis lurus diterapkan pada aplikasi: robot, chatbot, game) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi: robot diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi: robot, chatbot, game), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam aplikasi: robot, chatbot, game). Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model aplikasi: robot, chatbot, game)") dan subbab berikutnya ("Sejarah singkat pemahaman tentang aplikasi: robot, chatbot, game)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model aplikasi: robot, chatbot, game)" sebagai bekal masuk; tanpa bekal itu, aplikasi: robot, chatbot, game) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang aplikasi: robot, chatbot, game)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kecerdasan Artifisial dan Pembelajaran Mesin, pokok ini bertumpu pada pakem minimax memilih hasil minimum terbaik bagi penentu langkah dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada aplikasi: robot, chatbot, game) ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (agen cerdas merasakan lingkungan lalu bertindak); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>D. Sejarah singkat pemahaman tentang aplikasi: robot, chatbot, game)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi: robot, chatbot, game) secara tepat dalam rangkaian aplikasi: robot, chatbot, game). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil aplikasi: robot dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang aplikasi: robot dalam aplikasi: robot, chatbot, game)</li>
    <li>Pokok chatbot pada subbab ini</li>
    <li>Pokok game) pada subbab ini</li>
    <li>Kerangka: DFS menyelam satu cabang dan tak menjamin terpendek; dimensi hitung terkait: minimax memilih hasil minimum terbaik bagi penentu langkah</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aplikasi: robot, chatbot, game) sebagaimana dirumuskan pakem kelompok Fondasi AI: Pencarian, Logika, dan Agen: DFS menyelam satu cabang dan tak menjamin terpendek. Istilah penyusunnya — aplikasi: robot; chatbot; game) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam aplikasi: robot, chatbot, game). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aplikasi: robot, chatbot, game) diringkas oleh pakem kelompok berikut: A* memakai heuristik jarak garis lurus. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aplikasi: robot, chatbot, game) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aplikasi: robot dari awal sampai akhir: rumusan soal, penerapan pakem BFS menjamin jalur terpendek menurut jumlah langkah pada aplikasi: robot, chatbot, game), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aplikasi: robot yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aplikasi: robot, chatbot, game) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam aplikasi: robot, chatbot, game). Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai aplikasi: robot, chatbot, game)") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan aplikasi: robot, chatbot, game)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai aplikasi: robot, chatbot, game)" sebagai bekal masuk; tanpa bekal itu, aplikasi: robot, chatbot, game) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan aplikasi: robot, chatbot, game)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kecerdasan Artifisial dan Pembelajaran Mesin ditopang oleh pakem agen cerdas merasakan lingkungan lalu bertindak; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aplikasi: robot, chatbot, game) sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>E. Teknik pengukuran yang terkait dengan aplikasi: robot, chatbot, game)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi: robot, chatbot, game) secara tepat dalam rangkaian aplikasi: robot, chatbot, game). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai aplikasi: robot — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan aplikasi: robot dalam aplikasi: robot, chatbot, game)</li>
    <li>Pokok chatbot pada subbab ini</li>
    <li>Pokok game) pada subbab ini</li>
    <li>Kerangka: agen cerdas merasakan lingkungan lalu bertindak; kerangka kerja terkait: DFS menyelam satu cabang dan tak menjamin terpendek</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi: robot, chatbot, game) dipahami mengikuti pakem kelompok Fondasi AI: Pencarian, Logika, dan Agen — BFS menjamin jalur terpendek menurut jumlah langkah. Pembaca dikenalkan pada kosakata pokoknya — aplikasi: robot; chatbot; game) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di aplikasi: robot, chatbot, game), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi: robot, chatbot, game) bertumpu pada pakem kelompok ini: minimax memilih hasil minimum terbaik bagi penentu langkah. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi: robot, chatbot, game) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi aplikasi: robot, chatbot, game) diambil kasus yang memuat aplikasi: robot, lalu aplikasi: robot, chatbot, game) dikerjakan mengikuti pakem agen cerdas merasakan lingkungan lalu bertindak sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi: robot dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi: robot, chatbot, game) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini aplikasi: robot, chatbot, game) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang aplikasi: robot, chatbot, game)") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam aplikasi: robot, chatbot, game)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang aplikasi: robot, chatbot, game)" sebagai bekal masuk; tanpa bekal itu, aplikasi: robot, chatbot, game) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam aplikasi: robot, chatbot, game)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kecerdasan Artifisial dan Pembelajaran Mesin, subbab ini menempati simpul yang menghubungkan aplikasi: robot, chatbot, game) dengan pakem A* memakai heuristik jarak garis lurus; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada aplikasi: robot, chatbot, game), kekeliruan khas pembaca adalah tertukar antara aplikasi: robot dan chatbot, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>F. Perbandingan dengan pendekatan lain dalam aplikasi: robot, chatbot, game)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi: robot, chatbot, game) secara tepat dalam rangkaian aplikasi: robot, chatbot, game). Pada akhir subbab, pembaca sanggup membedakan aplikasi: robot dari chatbot dan memilih pendekatan yang tepat untuk masing-masing di dalam aplikasi: robot, chatbot, game).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam aplikasi: robot dalam aplikasi: robot, chatbot, game)</li>
    <li>Pokok chatbot pada subbab ini</li>
    <li>Pokok game) pada subbab ini</li>
    <li>Kerangka: DFS menyelam satu cabang dan tak menjamin terpendek; dimensi hitung terkait: pencarian terinformasi memakai heuristik menuju goal</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi: robot, chatbot, game), dibaca persis dalam pakem kelompok Fondasi AI: Pencarian, Logika, dan Agen: pencarian terinformasi memakai heuristik menuju goal. Unsur istilah yang menyusunnya (aplikasi: robot; chatbot; game)) diurai lebih dulu, sebab kekeliruan pada aplikasi: robot, chatbot, game) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: minimax memilih hasil minimum terbaik bagi penentu langkah. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi: robot, chatbot, game).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi: robot, chatbot, game), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang aplikasi: robot, chatbot, game) yang memuat aplikasi: robot: diketahui dan ditanyakan ditulis lebih dulu, pakem A* memakai heuristik jarak garis lurus diterapkan pada aplikasi: robot, chatbot, game) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi: robot diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi: robot, chatbot, game), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam aplikasi: robot, chatbot, game). Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan aplikasi: robot, chatbot, game)") dan subbab berikutnya ("Sintesis sementara mengenai aplikasi: robot, chatbot, game)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan aplikasi: robot, chatbot, game)" sebagai bekal masuk; tanpa bekal itu, aplikasi: robot, chatbot, game) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai aplikasi: robot, chatbot, game)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kecerdasan Artifisial dan Pembelajaran Mesin, pokok ini bertumpu pada pakem DFS menyelam satu cabang dan tak menjamin terpendek dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>G. Sintesis sementara mengenai aplikasi: robot, chatbot, game)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi: robot, chatbot, game) secara tepat dalam rangkaian aplikasi: robot, chatbot, game). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok aplikasi: robot tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai aplikasi: robot dalam aplikasi: robot, chatbot, game)</li>
    <li>Pokok chatbot pada subbab ini</li>
    <li>Pokok game) pada subbab ini</li>
    <li>Kerangka: DFS menyelam satu cabang dan tak menjamin terpendek; kerangka kerja terkait: BFS menjamin jalur terpendek menurut jumlah langkah</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi: robot, chatbot, game), dibaca persis dalam pakem kelompok Fondasi AI: Pencarian, Logika, dan Agen: BFS menjamin jalur terpendek menurut jumlah langkah. Istilah penyusunnya — aplikasi: robot; chatbot; game) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam aplikasi: robot, chatbot, game). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: DFS menyelam satu cabang dan tak menjamin terpendek. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi: robot, chatbot, game).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi: robot, chatbot, game), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang aplikasi: robot, chatbot, game) yang memuat aplikasi: robot: diketahui dan ditanyakan ditulis lebih dulu, pakem A* memakai heuristik jarak garis lurus diterapkan pada aplikasi: robot, chatbot, game) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi: robot diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi: robot, chatbot, game), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini aplikasi: robot, chatbot, game) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam aplikasi: robot, chatbot, game)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Perbandingan dengan pendekatan lain dalam aplikasi: robot, chatbot, game)" sebagai bekal masuk; tanpa bekal itu, aplikasi: robot, chatbot, game) kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal aplikasi: robot, chatbot, game) untuk dipakai pada bab berikutnya, "Bukti dan data mengenai aplikasi industri". Pada peta cabang Kecerdasan Artifisial dan Pembelajaran Mesin, pokok ini bertumpu pada pakem pencarian terinformasi memakai heuristik menuju goal dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 11: Bukti dan data mengenai aplikasi industri</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Agen AI: Rasional, Persepsi, dan Aksi" (Bidang Ilmu Komputer, cabang Kecerdasan Artifisial dan Pembelajaran Mesin, kelompok Fondasi AI: Pencarian, Logika, dan Agen). Isi bab bergerak melalui pengertian aplikasi industri dan kedudukannya dalam bab ini; Batas keabsahan dan kegagalan model aplikasi industri; Salah tafsir yang lazim mengenai aplikasi industri; Teknik pengukuran yang terkait dengan aplikasi industri. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan bukti dan data mengenai aplikasi industri sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian aplikasi industri dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi industri secara tepat dalam rangkaian bukti dan data mengenai aplikasi industri. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil aplikasi industri dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian aplikasi industri dalam bukti dan data mengenai aplikasi industri</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: DFS menyelam satu cabang dan tak menjamin terpendek; kerangka kerja terkait: agen cerdas merasakan lingkungan lalu bertindak</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi industri dipahami mengikuti pakem kelompok Fondasi AI: Pencarian, Logika, dan Agen — minimax memilih hasil minimum terbaik bagi penentu langkah. Unsur istilah yang menyusunnya (aplikasi industri) diurai lebih dulu, sebab kekeliruan pada bukti dan data mengenai aplikasi industri umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi industri bertumpu pada pakem kelompok ini: BFS menjamin jalur terpendek menurut jumlah langkah. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi industri dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi bukti dan data mengenai aplikasi industri diambil kasus yang memuat aplikasi industri, lalu aplikasi industri dikerjakan mengikuti pakem pencarian terinformasi memakai heuristik menuju goal sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi industri dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi industri harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam bukti dan data mengenai aplikasi industri. Ruang subbab berikutnya ("Batas keabsahan dan kegagalan model aplikasi industri") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, aplikasi industri meletakkan bekal bagi seluruh rangkaian bukti dan data mengenai aplikasi industri. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model aplikasi industri", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kecerdasan Artifisial dan Pembelajaran Mesin, subbab ini menempati simpul yang menghubungkan bukti dan data mengenai aplikasi industri dengan pakem A* memakai heuristik jarak garis lurus; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>B. Batas keabsahan dan kegagalan model aplikasi industri</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi industri secara tepat dalam rangkaian bukti dan data mengenai aplikasi industri. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok aplikasi industri tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam bukti dan data mengenai aplikasi industri</li>
    <li>Pokok kegagalan model aplikasi industri pada subbab ini</li>
    <li>Kerangka: minimax memilih hasil minimum terbaik bagi penentu langkah; dimensi hitung terkait: DFS menyelam satu cabang dan tak menjamin terpendek</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aplikasi industri sebagaimana dirumuskan pakem kelompok Fondasi AI: Pencarian, Logika, dan Agen: A* memakai heuristik jarak garis lurus. Pembaca dikenalkan pada kosakata pokoknya — aplikasi industri — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di bukti dan data mengenai aplikasi industri, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aplikasi industri diringkas oleh pakem kelompok berikut: pencarian terinformasi memakai heuristik menuju goal. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aplikasi industri pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aplikasi industri dari awal sampai akhir: rumusan soal, penerapan pakem BFS menjamin jalur terpendek menurut jumlah langkah pada aplikasi industri, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aplikasi industri yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aplikasi industri dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam bukti dan data mengenai aplikasi industri. Ruang subbab sebelumnya ("Pengertian aplikasi industri dan kedudukannya dalam bab ini") dan subbab berikutnya ("Salah tafsir yang lazim mengenai aplikasi industri") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian aplikasi industri dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, aplikasi industri kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai aplikasi industri", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kecerdasan Artifisial dan Pembelajaran Mesin ditopang oleh pakem DFS menyelam satu cabang dan tak menjamin terpendek; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aplikasi industri sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>C. Salah tafsir yang lazim mengenai aplikasi industri</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi industri secara tepat dalam rangkaian bukti dan data mengenai aplikasi industri. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil aplikasi industri dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai aplikasi industri dalam bukti dan data mengenai aplikasi industri</li>
    <li>Kerangka: BFS menjamin jalur terpendek menurut jumlah langkah; dimensi hitung terkait: DFS menyelam satu cabang dan tak menjamin terpendek</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aplikasi industri sebagaimana dirumuskan pakem kelompok Fondasi AI: Pencarian, Logika, dan Agen: pencarian terinformasi memakai heuristik menuju goal. Pembaca dikenalkan pada kosakata pokoknya — aplikasi industri — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di bukti dan data mengenai aplikasi industri, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aplikasi industri diringkas oleh pakem kelompok berikut: agen cerdas merasakan lingkungan lalu bertindak. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aplikasi industri pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aplikasi industri dari awal sampai akhir: rumusan soal, penerapan pakem minimax memilih hasil minimum terbaik bagi penentu langkah pada aplikasi industri, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aplikasi industri yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aplikasi industri dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam bukti dan data mengenai aplikasi industri. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model aplikasi industri") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan aplikasi industri") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model aplikasi industri" sebagai bekal masuk; tanpa bekal itu, aplikasi industri kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan aplikasi industri", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kecerdasan Artifisial dan Pembelajaran Mesin ditopang oleh pakem DFS menyelam satu cabang dan tak menjamin terpendek; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aplikasi industri sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada aplikasi industri rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam bukti dan data mengenai aplikasi industri. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem agen cerdas merasakan lingkungan lalu bertindak, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>D. Teknik pengukuran yang terkait dengan aplikasi industri</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi industri secara tepat dalam rangkaian bukti dan data mengenai aplikasi industri. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok aplikasi industri tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan aplikasi industri dalam bukti dan data mengenai aplikasi industri</li>
    <li>Kerangka: pencarian terinformasi memakai heuristik menuju goal; kerangka kerja terkait: agen cerdas merasakan lingkungan lalu bertindak</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi industri, dibaca persis dalam pakem kelompok Fondasi AI: Pencarian, Logika, dan Agen: minimax memilih hasil minimum terbaik bagi penentu langkah. Unsur istilah yang menyusunnya (aplikasi industri) diurai lebih dulu, sebab kekeliruan pada bukti dan data mengenai aplikasi industri umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: pencarian terinformasi memakai heuristik menuju goal. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi industri.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi industri, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang bukti dan data mengenai aplikasi industri yang memuat aplikasi industri: diketahui dan ditanyakan ditulis lebih dulu, pakem agen cerdas merasakan lingkungan lalu bertindak diterapkan pada aplikasi industri baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi industri diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi industri, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini bukti dan data mengenai aplikasi industri dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai aplikasi industri") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam aplikasi industri") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai aplikasi industri" sebagai bekal masuk; tanpa bekal itu, aplikasi industri kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam aplikasi industri", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kecerdasan Artifisial dan Pembelajaran Mesin, pokok ini bertumpu pada pakem A* memakai heuristik jarak garis lurus dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada aplikasi industri ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (pencarian terinformasi memakai heuristik menuju goal); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>E. Perbandingan dengan pendekatan lain dalam aplikasi industri</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi industri secara tepat dalam rangkaian bukti dan data mengenai aplikasi industri. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok aplikasi industri tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam aplikasi industri dalam bukti dan data mengenai aplikasi industri</li>
    <li>Kerangka: BFS menjamin jalur terpendek menurut jumlah langkah; dimensi hitung terkait: DFS menyelam satu cabang dan tak menjamin terpendek</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi industri dipahami mengikuti pakem kelompok Fondasi AI: Pencarian, Logika, dan Agen — pencarian terinformasi memakai heuristik menuju goal. Pembaca dikenalkan pada kosakata pokoknya — aplikasi industri — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di bukti dan data mengenai aplikasi industri, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi industri bertumpu pada pakem kelompok ini: minimax memilih hasil minimum terbaik bagi penentu langkah. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi industri dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi bukti dan data mengenai aplikasi industri diambil kasus yang memuat aplikasi industri, lalu aplikasi industri dikerjakan mengikuti pakem BFS menjamin jalur terpendek menurut jumlah langkah sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi industri dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi industri harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam bukti dan data mengenai aplikasi industri. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan aplikasi industri") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan aplikasi industri" sebagai bekal masuk; tanpa bekal itu, aplikasi industri kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal bukti dan data mengenai aplikasi industri untuk dipakai pada bab berikutnya, "Studi kasus: reflex, goal-based, utility-based agent pada sistem nyata". Dalam susunan cabang Kecerdasan Artifisial dan Pembelajaran Mesin, subbab ini menempati simpul yang menghubungkan bukti dan data mengenai aplikasi industri dengan pakem agen cerdas merasakan lingkungan lalu bertindak; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 12: Studi kasus: reflex, goal-based, utility-based agent pada sistem nyata</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Agen AI: Rasional, Persepsi, dan Aksi" (Bidang Ilmu Komputer, cabang Kecerdasan Artifisial dan Pembelajaran Mesin, kelompok Fondasi AI: Pencarian, Logika, dan Agen). Isi bab bergerak melalui bukti, data, dan contoh pendukung reflex, goal-based, utility-based agent; Batas keabsahan dan kegagalan model reflex, goal-based, utility-based agent; Salah tafsir yang lazim mengenai reflex, goal-based, utility-based agent; Sejarah singkat pemahaman tentang reflex, goal-based, utility-based agent. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan studi kasus: reflex, goal-based, utility-based agent pada sistem nyata sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Bukti, data, dan contoh pendukung reflex, goal-based, utility-based agent</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan reflex, goal-based, utility-based agent secara tepat dalam rangkaian studi kasus: reflex, goal-based, utility-based agent pada sistem nyata. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil reflex dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam studi kasus: reflex, goal-based, utility-based agent pada sistem nyata</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung reflex pada subbab ini</li>
    <li>Kerangka: agen cerdas merasakan lingkungan lalu bertindak; kerangka kerja terkait: pencarian terinformasi memakai heuristik menuju goal</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah reflex, goal-based, utility-based agent, dibaca persis dalam pakem kelompok Fondasi AI: Pencarian, Logika, dan Agen: agen cerdas merasakan lingkungan lalu bertindak. Istilah penyusunnya — reflex; goal-based; utility-based agent — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam studi kasus: reflex, goal-based, utility-based agent pada sistem nyata. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: minimax memilih hasil minimum terbaik bagi penentu langkah. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks reflex, goal-based, utility-based agent.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada reflex, goal-based, utility-based agent, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang studi kasus: reflex, goal-based, utility-based agent pada sistem nyata yang memuat reflex: diketahui dan ditanyakan ditulis lebih dulu, pakem pencarian terinformasi memakai heuristik menuju goal diterapkan pada reflex, goal-based, utility-based agent baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada reflex diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada reflex, goal-based, utility-based agent, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini studi kasus: reflex, goal-based, utility-based agent pada sistem nyata dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Batas keabsahan dan kegagalan model reflex, goal-based, utility-based agent") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, reflex, goal-based, utility-based agent meletakkan bekal bagi seluruh rangkaian studi kasus: reflex, goal-based, utility-based agent pada sistem nyata. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model reflex, goal-based, utility-based agent", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kecerdasan Artifisial dan Pembelajaran Mesin, pokok ini bertumpu pada pakem BFS menjamin jalur terpendek menurut jumlah langkah dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>B. Batas keabsahan dan kegagalan model reflex, goal-based, utility-based agent</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan reflex, goal-based, utility-based agent secara tepat dalam rangkaian studi kasus: reflex, goal-based, utility-based agent pada sistem nyata. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil reflex dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam studi kasus: reflex, goal-based, utility-based agent pada sistem nyata</li>
    <li>Pokok kegagalan model reflex pada subbab ini</li>
    <li>Pokok goal-based pada subbab ini</li>
    <li>Kerangka: agen cerdas merasakan lingkungan lalu bertindak; dimensi hitung terkait: A* memakai heuristik jarak garis lurus</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti reflex, goal-based, utility-based agent sebagaimana dirumuskan pakem kelompok Fondasi AI: Pencarian, Logika, dan Agen: minimax memilih hasil minimum terbaik bagi penentu langkah. Istilah penyusunnya — reflex; goal-based; utility-based agent — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam studi kasus: reflex, goal-based, utility-based agent pada sistem nyata. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur reflex, goal-based, utility-based agent diringkas oleh pakem kelompok berikut: agen cerdas merasakan lingkungan lalu bertindak. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi reflex, goal-based, utility-based agent pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus reflex dari awal sampai akhir: rumusan soal, penerapan pakem pencarian terinformasi memakai heuristik menuju goal pada reflex, goal-based, utility-based agent, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data reflex yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang reflex, goal-based, utility-based agent dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini studi kasus: reflex, goal-based, utility-based agent pada sistem nyata dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung reflex, goal-based, utility-based agent") dan subbab berikutnya ("Salah tafsir yang lazim mengenai reflex, goal-based, utility-based agent") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung reflex, goal-based, utility-based agent" sebagai bekal masuk; tanpa bekal itu, reflex, goal-based, utility-based agent kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai reflex, goal-based, utility-based agent", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kecerdasan Artifisial dan Pembelajaran Mesin ditopang oleh pakem DFS menyelam satu cabang dan tak menjamin terpendek; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil reflex, goal-based, utility-based agent sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>C. Salah tafsir yang lazim mengenai reflex, goal-based, utility-based agent</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan reflex, goal-based, utility-based agent secara tepat dalam rangkaian studi kasus: reflex, goal-based, utility-based agent pada sistem nyata. Pada akhir subbab, pembaca sanggup membedakan reflex dari goal-based dan memilih pendekatan yang tepat untuk masing-masing di dalam studi kasus: reflex, goal-based, utility-based agent pada sistem nyata.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai reflex dalam studi kasus: reflex, goal-based, utility-based agent pada sistem nyata</li>
    <li>Pokok goal-based pada subbab ini</li>
    <li>Pokok utility-based agent pada subbab ini</li>
    <li>Kerangka: agen cerdas merasakan lingkungan lalu bertindak; kerangka kerja terkait: A* memakai heuristik jarak garis lurus</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti reflex, goal-based, utility-based agent sebagaimana dirumuskan pakem kelompok Fondasi AI: Pencarian, Logika, dan Agen: BFS menjamin jalur terpendek menurut jumlah langkah. Pembaca dikenalkan pada kosakata pokoknya — reflex; goal-based; utility-based agent — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di studi kasus: reflex, goal-based, utility-based agent pada sistem nyata, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur reflex, goal-based, utility-based agent diringkas oleh pakem kelompok berikut: minimax memilih hasil minimum terbaik bagi penentu langkah. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi reflex, goal-based, utility-based agent pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus reflex dari awal sampai akhir: rumusan soal, penerapan pakem agen cerdas merasakan lingkungan lalu bertindak pada reflex, goal-based, utility-based agent, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data reflex yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang reflex, goal-based, utility-based agent dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam studi kasus: reflex, goal-based, utility-based agent pada sistem nyata. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model reflex, goal-based, utility-based agent") dan subbab berikutnya ("Sejarah singkat pemahaman tentang reflex, goal-based, utility-based agent") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model reflex, goal-based, utility-based agent" sebagai bekal masuk; tanpa bekal itu, reflex, goal-based, utility-based agent kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang reflex, goal-based, utility-based agent", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kecerdasan Artifisial dan Pembelajaran Mesin ditopang oleh pakem A* memakai heuristik jarak garis lurus; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil reflex, goal-based, utility-based agent sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada reflex, goal-based, utility-based agent rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam studi kasus: reflex, goal-based, utility-based agent pada sistem nyata. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem minimax memilih hasil minimum terbaik bagi penentu langkah, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>D. Sejarah singkat pemahaman tentang reflex, goal-based, utility-based agent</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan reflex, goal-based, utility-based agent secara tepat dalam rangkaian studi kasus: reflex, goal-based, utility-based agent pada sistem nyata. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok reflex tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang reflex dalam studi kasus: reflex, goal-based, utility-based agent pada sistem nyata</li>
    <li>Pokok goal-based pada subbab ini</li>
    <li>Pokok utility-based agent pada subbab ini</li>
    <li>Kerangka: agen cerdas merasakan lingkungan lalu bertindak; dimensi hitung terkait: A* memakai heuristik jarak garis lurus</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah reflex, goal-based, utility-based agent, dibaca persis dalam pakem kelompok Fondasi AI: Pencarian, Logika, dan Agen: A* memakai heuristik jarak garis lurus. Unsur istilah yang menyusunnya (reflex; goal-based; utility-based agent) diurai lebih dulu, sebab kekeliruan pada studi kasus: reflex, goal-based, utility-based agent pada sistem nyata umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: minimax memilih hasil minimum terbaik bagi penentu langkah. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks reflex, goal-based, utility-based agent.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada reflex, goal-based, utility-based agent, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang studi kasus: reflex, goal-based, utility-based agent pada sistem nyata yang memuat reflex: diketahui dan ditanyakan ditulis lebih dulu, pakem DFS menyelam satu cabang dan tak menjamin terpendek diterapkan pada reflex, goal-based, utility-based agent baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada reflex diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada reflex, goal-based, utility-based agent, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini studi kasus: reflex, goal-based, utility-based agent pada sistem nyata dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai reflex, goal-based, utility-based agent") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan reflex, goal-based, utility-based agent") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai reflex, goal-based, utility-based agent" sebagai bekal masuk; tanpa bekal itu, reflex, goal-based, utility-based agent kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan reflex, goal-based, utility-based agent", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kecerdasan Artifisial dan Pembelajaran Mesin, pokok ini bertumpu pada pakem pencarian terinformasi memakai heuristik menuju goal dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>E. Teknik pengukuran yang terkait dengan reflex, goal-based, utility-based agent</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan reflex, goal-based, utility-based agent secara tepat dalam rangkaian studi kasus: reflex, goal-based, utility-based agent pada sistem nyata. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok reflex tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan reflex dalam studi kasus: reflex, goal-based, utility-based agent pada sistem nyata</li>
    <li>Pokok goal-based pada subbab ini</li>
    <li>Pokok utility-based agent pada subbab ini</li>
    <li>Kerangka: minimax memilih hasil minimum terbaik bagi penentu langkah; kerangka kerja terkait: pencarian terinformasi memakai heuristik menuju goal</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: reflex, goal-based, utility-based agent dipahami mengikuti pakem kelompok Fondasi AI: Pencarian, Logika, dan Agen — agen cerdas merasakan lingkungan lalu bertindak. Pembaca dikenalkan pada kosakata pokoknya — reflex; goal-based; utility-based agent — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di studi kasus: reflex, goal-based, utility-based agent pada sistem nyata, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada reflex, goal-based, utility-based agent bertumpu pada pakem kelompok ini: minimax memilih hasil minimum terbaik bagi penentu langkah. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal reflex, goal-based, utility-based agent dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi studi kasus: reflex, goal-based, utility-based agent pada sistem nyata diambil kasus yang memuat reflex, lalu reflex, goal-based, utility-based agent dikerjakan mengikuti pakem A* memakai heuristik jarak garis lurus sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data reflex dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga reflex, goal-based, utility-based agent harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini studi kasus: reflex, goal-based, utility-based agent pada sistem nyata dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang reflex, goal-based, utility-based agent") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang reflex, goal-based, utility-based agent" sebagai bekal masuk; tanpa bekal itu, reflex, goal-based, utility-based agent kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal studi kasus: reflex, goal-based, utility-based agent pada sistem nyata untuk dipakai pada bab berikutnya, "Contoh penerapan gagasan PEAS". Dalam susunan cabang Kecerdasan Artifisial dan Pembelajaran Mesin, subbab ini menempati simpul yang menghubungkan studi kasus: reflex, goal-based, utility-based agent pada sistem nyata dengan pakem pencarian terinformasi memakai heuristik menuju goal; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada reflex, goal-based, utility-based agent, kekeliruan khas pembaca adalah tertukar antara reflex dan goal-based, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 13: Contoh penerapan gagasan PEAS</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Agen AI: Rasional, Persepsi, dan Aksi" (Bidang Ilmu Komputer, cabang Kecerdasan Artifisial dan Pembelajaran Mesin, kelompok Fondasi AI: Pencarian, Logika, dan Agen). Isi bab bergerak melalui pengertian PEAS dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar PEAS; Salah tafsir yang lazim mengenai PEAS; Pertanyaan terbuka terkait PEAS. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan contoh penerapan gagasan PEAS sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian PEAS dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan PEAS secara tepat dalam rangkaian contoh penerapan gagasan PEAS. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil PEAS dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian PEAS dalam contoh penerapan gagasan PEAS</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: agen cerdas merasakan lingkungan lalu bertindak; kerangka kerja terkait: BFS menjamin jalur terpendek menurut jumlah langkah</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti PEAS sebagaimana dirumuskan pakem kelompok Fondasi AI: Pencarian, Logika, dan Agen: A* memakai heuristik jarak garis lurus. Istilah penyusunnya — PEAS — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam contoh penerapan gagasan PEAS. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur PEAS diringkas oleh pakem kelompok berikut: pencarian terinformasi memakai heuristik menuju goal. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi PEAS pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus PEAS dari awal sampai akhir: rumusan soal, penerapan pakem DFS menyelam satu cabang dan tak menjamin terpendek pada PEAS, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data PEAS yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang PEAS dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini contoh penerapan gagasan PEAS dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar PEAS") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, PEAS meletakkan bekal bagi seluruh rangkaian contoh penerapan gagasan PEAS. Ke depan, hasilnya diteruskan ke "Besaran penentu dan hubungan dasar PEAS", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kecerdasan Artifisial dan Pembelajaran Mesin ditopang oleh pakem minimax memilih hasil minimum terbaik bagi penentu langkah; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil PEAS sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar PEAS</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan PEAS secara tepat dalam rangkaian contoh penerapan gagasan PEAS. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil PEAS dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam contoh penerapan gagasan PEAS</li>
    <li>Pokok hubungan dasar PEAS pada subbab ini</li>
    <li>Kerangka: A* memakai heuristik jarak garis lurus; kerangka kerja terkait: minimax memilih hasil minimum terbaik bagi penentu langkah</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah PEAS, dibaca persis dalam pakem kelompok Fondasi AI: Pencarian, Logika, dan Agen: DFS menyelam satu cabang dan tak menjamin terpendek. Istilah penyusunnya — PEAS — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam contoh penerapan gagasan PEAS. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: A* memakai heuristik jarak garis lurus. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks PEAS.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada PEAS, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang contoh penerapan gagasan PEAS yang memuat PEAS: diketahui dan ditanyakan ditulis lebih dulu, pakem BFS menjamin jalur terpendek menurut jumlah langkah diterapkan pada PEAS baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada PEAS diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada PEAS, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam contoh penerapan gagasan PEAS. Ruang subbab sebelumnya ("Pengertian PEAS dan kedudukannya dalam bab ini") dan subbab berikutnya ("Salah tafsir yang lazim mengenai PEAS") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian PEAS dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, PEAS kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai PEAS", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kecerdasan Artifisial dan Pembelajaran Mesin, pokok ini bertumpu pada pakem pencarian terinformasi memakai heuristik menuju goal dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada PEAS ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (A* memakai heuristik jarak garis lurus); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>C. Salah tafsir yang lazim mengenai PEAS</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan PEAS secara tepat dalam rangkaian contoh penerapan gagasan PEAS. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil PEAS dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai PEAS dalam contoh penerapan gagasan PEAS</li>
    <li>Kerangka: A* memakai heuristik jarak garis lurus; dimensi hitung terkait: DFS menyelam satu cabang dan tak menjamin terpendek</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah PEAS, dibaca persis dalam pakem kelompok Fondasi AI: Pencarian, Logika, dan Agen: BFS menjamin jalur terpendek menurut jumlah langkah. Pembaca dikenalkan pada kosakata pokoknya — PEAS — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di contoh penerapan gagasan PEAS, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: pencarian terinformasi memakai heuristik menuju goal. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks PEAS.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada PEAS, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang contoh penerapan gagasan PEAS yang memuat PEAS: diketahui dan ditanyakan ditulis lebih dulu, pakem minimax memilih hasil minimum terbaik bagi penentu langkah diterapkan pada PEAS baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada PEAS diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada PEAS, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam contoh penerapan gagasan PEAS. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar PEAS") dan subbab berikutnya ("Pertanyaan terbuka terkait PEAS") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar PEAS" sebagai bekal masuk; tanpa bekal itu, PEAS kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait PEAS", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kecerdasan Artifisial dan Pembelajaran Mesin, pokok ini bertumpu pada pakem DFS menyelam satu cabang dan tak menjamin terpendek dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada PEAS ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (pencarian terinformasi memakai heuristik menuju goal); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>D. Pertanyaan terbuka terkait PEAS</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan PEAS secara tepat dalam rangkaian contoh penerapan gagasan PEAS. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai PEAS — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait PEAS dalam contoh penerapan gagasan PEAS</li>
    <li>Kerangka: BFS menjamin jalur terpendek menurut jumlah langkah; kerangka kerja terkait: A* memakai heuristik jarak garis lurus</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: PEAS dipahami mengikuti pakem kelompok Fondasi AI: Pencarian, Logika, dan Agen — pencarian terinformasi memakai heuristik menuju goal. Istilah penyusunnya — PEAS — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam contoh penerapan gagasan PEAS. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada PEAS bertumpu pada pakem kelompok ini: agen cerdas merasakan lingkungan lalu bertindak. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal PEAS dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi contoh penerapan gagasan PEAS diambil kasus yang memuat PEAS, lalu PEAS dikerjakan mengikuti pakem DFS menyelam satu cabang dan tak menjamin terpendek sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data PEAS dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga PEAS harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini contoh penerapan gagasan PEAS dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai PEAS") dan subbab berikutnya ("Sejarah singkat pemahaman tentang PEAS") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai PEAS" sebagai bekal masuk; tanpa bekal itu, PEAS kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang PEAS", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kecerdasan Artifisial dan Pembelajaran Mesin, subbab ini menempati simpul yang menghubungkan contoh penerapan gagasan PEAS dengan pakem BFS menjamin jalur terpendek menurut jumlah langkah; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>E. Sejarah singkat pemahaman tentang PEAS</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan PEAS secara tepat dalam rangkaian contoh penerapan gagasan PEAS. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok PEAS tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang PEAS dalam contoh penerapan gagasan PEAS</li>
    <li>Kerangka: agen cerdas merasakan lingkungan lalu bertindak; kerangka kerja terkait: A* memakai heuristik jarak garis lurus</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti PEAS sebagaimana dirumuskan pakem kelompok Fondasi AI: Pencarian, Logika, dan Agen: pencarian terinformasi memakai heuristik menuju goal. Istilah penyusunnya — PEAS — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam contoh penerapan gagasan PEAS. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur PEAS diringkas oleh pakem kelompok berikut: minimax memilih hasil minimum terbaik bagi penentu langkah. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi PEAS pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus PEAS dari awal sampai akhir: rumusan soal, penerapan pakem agen cerdas merasakan lingkungan lalu bertindak pada PEAS, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data PEAS yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang PEAS dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam contoh penerapan gagasan PEAS. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait PEAS") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan PEAS") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait PEAS" sebagai bekal masuk; tanpa bekal itu, PEAS kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan PEAS", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kecerdasan Artifisial dan Pembelajaran Mesin ditopang oleh pakem A* memakai heuristik jarak garis lurus; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil PEAS sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>F. Teknik pengukuran yang terkait dengan PEAS</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan PEAS secara tepat dalam rangkaian contoh penerapan gagasan PEAS. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok PEAS tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan PEAS dalam contoh penerapan gagasan PEAS</li>
    <li>Kerangka: pencarian terinformasi memakai heuristik menuju goal; kerangka kerja terkait: DFS menyelam satu cabang dan tak menjamin terpendek</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti PEAS sebagaimana dirumuskan pakem kelompok Fondasi AI: Pencarian, Logika, dan Agen: BFS menjamin jalur terpendek menurut jumlah langkah. Istilah penyusunnya — PEAS — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam contoh penerapan gagasan PEAS. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur PEAS diringkas oleh pakem kelompok berikut: DFS menyelam satu cabang dan tak menjamin terpendek. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi PEAS pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus PEAS dari awal sampai akhir: rumusan soal, penerapan pakem pencarian terinformasi memakai heuristik menuju goal pada PEAS, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data PEAS yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang PEAS dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam contoh penerapan gagasan PEAS. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang PEAS") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang PEAS" sebagai bekal masuk; tanpa bekal itu, PEAS kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal contoh penerapan gagasan PEAS untuk dipakai pada bab berikutnya, "Studi kasus: aplikasi: robot, chatbot, game) pada sistem nyata". Kedudukan subbab ini pada cabang Kecerdasan Artifisial dan Pembelajaran Mesin ditopang oleh pakem agen cerdas merasakan lingkungan lalu bertindak; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil PEAS sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada PEAS rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam contoh penerapan gagasan PEAS. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem DFS menyelam satu cabang dan tak menjamin terpendek, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

</details>

<details>
<summary><h2>Bab 14: Studi kasus: aplikasi: robot, chatbot, game) pada sistem nyata</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Agen AI: Rasional, Persepsi, dan Aksi" (Bidang Ilmu Komputer, cabang Kecerdasan Artifisial dan Pembelajaran Mesin, kelompok Fondasi AI: Pencarian, Logika, dan Agen). Isi bab bergerak melalui pengertian aplikasi: robot, chatbot, game) dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar aplikasi: robot, chatbot, game); Penerapan aplikasi: robot, chatbot, game) pada kasus nyata; Salah tafsir yang lazim mengenai aplikasi: robot, chatbot, game). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan studi kasus: aplikasi: robot, chatbot, game) pada sistem nyata sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian aplikasi: robot, chatbot, game) dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi: robot, chatbot, game) secara tepat dalam rangkaian studi kasus: aplikasi: robot, chatbot, game) pada sistem nyata. Pada akhir subbab, pembaca sanggup membedakan aplikasi: robot dari chatbot dan memilih pendekatan yang tepat untuk masing-masing di dalam studi kasus: aplikasi: robot, chatbot, game) pada sistem nyata.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian aplikasi: robot dalam studi kasus: aplikasi: robot, chatbot, game) pada sistem nyata</li>
    <li>Pokok chatbot pada subbab ini</li>
    <li>Pokok game) pada subbab ini</li>
    <li>Kerangka: DFS menyelam satu cabang dan tak menjamin terpendek; kerangka kerja terkait: BFS menjamin jalur terpendek menurut jumlah langkah</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi: robot, chatbot, game) dipahami mengikuti pakem kelompok Fondasi AI: Pencarian, Logika, dan Agen — pencarian terinformasi memakai heuristik menuju goal. Unsur istilah yang menyusunnya (aplikasi: robot; chatbot; game)) diurai lebih dulu, sebab kekeliruan pada studi kasus: aplikasi: robot, chatbot, game) pada sistem nyata umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi: robot, chatbot, game) bertumpu pada pakem kelompok ini: agen cerdas merasakan lingkungan lalu bertindak. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi: robot, chatbot, game) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi studi kasus: aplikasi: robot, chatbot, game) pada sistem nyata diambil kasus yang memuat aplikasi: robot, lalu aplikasi: robot, chatbot, game) dikerjakan mengikuti pakem BFS menjamin jalur terpendek menurut jumlah langkah sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi: robot dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi: robot, chatbot, game) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam studi kasus: aplikasi: robot, chatbot, game) pada sistem nyata. Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar aplikasi: robot, chatbot, game)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, aplikasi: robot, chatbot, game) meletakkan bekal bagi seluruh rangkaian studi kasus: aplikasi: robot, chatbot, game) pada sistem nyata. Ke depan, hasilnya diteruskan ke "Besaran penentu dan hubungan dasar aplikasi: robot, chatbot, game)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kecerdasan Artifisial dan Pembelajaran Mesin, subbab ini menempati simpul yang menghubungkan studi kasus: aplikasi: robot, chatbot, game) pada sistem nyata dengan pakem A* memakai heuristik jarak garis lurus; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar aplikasi: robot, chatbot, game)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi: robot, chatbot, game) secara tepat dalam rangkaian studi kasus: aplikasi: robot, chatbot, game) pada sistem nyata. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil aplikasi: robot dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam studi kasus: aplikasi: robot, chatbot, game) pada sistem nyata</li>
    <li>Pokok hubungan dasar aplikasi: robot pada subbab ini</li>
    <li>Pokok chatbot pada subbab ini</li>
    <li>Kerangka: agen cerdas merasakan lingkungan lalu bertindak; dimensi hitung terkait: BFS menjamin jalur terpendek menurut jumlah langkah</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi: robot, chatbot, game) dipahami mengikuti pakem kelompok Fondasi AI: Pencarian, Logika, dan Agen — A* memakai heuristik jarak garis lurus. Unsur istilah yang menyusunnya (aplikasi: robot; chatbot; game)) diurai lebih dulu, sebab kekeliruan pada studi kasus: aplikasi: robot, chatbot, game) pada sistem nyata umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi: robot, chatbot, game) bertumpu pada pakem kelompok ini: BFS menjamin jalur terpendek menurut jumlah langkah. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi: robot, chatbot, game) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi studi kasus: aplikasi: robot, chatbot, game) pada sistem nyata diambil kasus yang memuat aplikasi: robot, lalu aplikasi: robot, chatbot, game) dikerjakan mengikuti pakem minimax memilih hasil minimum terbaik bagi penentu langkah sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi: robot dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi: robot, chatbot, game) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini studi kasus: aplikasi: robot, chatbot, game) pada sistem nyata dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pengertian aplikasi: robot, chatbot, game) dan kedudukannya dalam bab ini") dan subbab berikutnya ("Penerapan aplikasi: robot, chatbot, game) pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian aplikasi: robot, chatbot, game) dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, aplikasi: robot, chatbot, game) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan aplikasi: robot, chatbot, game) pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kecerdasan Artifisial dan Pembelajaran Mesin, subbab ini menempati simpul yang menghubungkan studi kasus: aplikasi: robot, chatbot, game) pada sistem nyata dengan pakem DFS menyelam satu cabang dan tak menjamin terpendek; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada aplikasi: robot, chatbot, game), kekeliruan khas pembaca adalah tertukar antara aplikasi: robot dan chatbot, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>C. Penerapan aplikasi: robot, chatbot, game) pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi: robot, chatbot, game) secara tepat dalam rangkaian studi kasus: aplikasi: robot, chatbot, game) pada sistem nyata. Pada akhir subbab, pembaca sanggup membedakan aplikasi: robot dari chatbot dan memilih pendekatan yang tepat untuk masing-masing di dalam studi kasus: aplikasi: robot, chatbot, game) pada sistem nyata.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan aplikasi: robot dalam studi kasus: aplikasi: robot, chatbot, game) pada sistem nyata</li>
    <li>Pokok chatbot pada subbab ini</li>
    <li>Pokok game) pada kasus nyata pada subbab ini</li>
    <li>Kerangka: A* memakai heuristik jarak garis lurus; dimensi hitung terkait: minimax memilih hasil minimum terbaik bagi penentu langkah</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi: robot, chatbot, game), dibaca persis dalam pakem kelompok Fondasi AI: Pencarian, Logika, dan Agen: minimax memilih hasil minimum terbaik bagi penentu langkah. Pembaca dikenalkan pada kosakata pokoknya — aplikasi: robot; chatbot; game) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di studi kasus: aplikasi: robot, chatbot, game) pada sistem nyata, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: A* memakai heuristik jarak garis lurus. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi: robot, chatbot, game).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi: robot, chatbot, game), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang studi kasus: aplikasi: robot, chatbot, game) pada sistem nyata yang memuat aplikasi: robot: diketahui dan ditanyakan ditulis lebih dulu, pakem pencarian terinformasi memakai heuristik menuju goal diterapkan pada aplikasi: robot, chatbot, game) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi: robot diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi: robot, chatbot, game), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam studi kasus: aplikasi: robot, chatbot, game) pada sistem nyata. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar aplikasi: robot, chatbot, game)") dan subbab berikutnya ("Salah tafsir yang lazim mengenai aplikasi: robot, chatbot, game)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar aplikasi: robot, chatbot, game)" sebagai bekal masuk; tanpa bekal itu, aplikasi: robot, chatbot, game) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai aplikasi: robot, chatbot, game)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kecerdasan Artifisial dan Pembelajaran Mesin, pokok ini bertumpu pada pakem BFS menjamin jalur terpendek menurut jumlah langkah dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada aplikasi: robot, chatbot, game) ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (A* memakai heuristik jarak garis lurus); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>D. Salah tafsir yang lazim mengenai aplikasi: robot, chatbot, game)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi: robot, chatbot, game) secara tepat dalam rangkaian studi kasus: aplikasi: robot, chatbot, game) pada sistem nyata. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil aplikasi: robot dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai aplikasi: robot dalam studi kasus: aplikasi: robot, chatbot, game) pada sistem nyata</li>
    <li>Pokok chatbot pada subbab ini</li>
    <li>Pokok game) pada subbab ini</li>
    <li>Kerangka: minimax memilih hasil minimum terbaik bagi penentu langkah; dimensi hitung terkait: agen cerdas merasakan lingkungan lalu bertindak</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi: robot, chatbot, game), dibaca persis dalam pakem kelompok Fondasi AI: Pencarian, Logika, dan Agen: agen cerdas merasakan lingkungan lalu bertindak. Istilah penyusunnya — aplikasi: robot; chatbot; game) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam studi kasus: aplikasi: robot, chatbot, game) pada sistem nyata. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: BFS menjamin jalur terpendek menurut jumlah langkah. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi: robot, chatbot, game).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi: robot, chatbot, game), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang studi kasus: aplikasi: robot, chatbot, game) pada sistem nyata yang memuat aplikasi: robot: diketahui dan ditanyakan ditulis lebih dulu, pakem A* memakai heuristik jarak garis lurus diterapkan pada aplikasi: robot, chatbot, game) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi: robot diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi: robot, chatbot, game), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam studi kasus: aplikasi: robot, chatbot, game) pada sistem nyata. Ruang subbab sebelumnya ("Penerapan aplikasi: robot, chatbot, game) pada kasus nyata") dan subbab berikutnya ("Sejarah singkat pemahaman tentang aplikasi: robot, chatbot, game)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan aplikasi: robot, chatbot, game) pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, aplikasi: robot, chatbot, game) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang aplikasi: robot, chatbot, game)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kecerdasan Artifisial dan Pembelajaran Mesin, pokok ini bertumpu pada pakem pencarian terinformasi memakai heuristik menuju goal dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada aplikasi: robot, chatbot, game) ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (BFS menjamin jalur terpendek menurut jumlah langkah); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>E. Sejarah singkat pemahaman tentang aplikasi: robot, chatbot, game)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi: robot, chatbot, game) secara tepat dalam rangkaian studi kasus: aplikasi: robot, chatbot, game) pada sistem nyata. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok aplikasi: robot tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang aplikasi: robot dalam studi kasus: aplikasi: robot, chatbot, game) pada sistem nyata</li>
    <li>Pokok chatbot pada subbab ini</li>
    <li>Pokok game) pada subbab ini</li>
    <li>Kerangka: DFS menyelam satu cabang dan tak menjamin terpendek; kerangka kerja terkait: BFS menjamin jalur terpendek menurut jumlah langkah</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi: robot, chatbot, game), dibaca persis dalam pakem kelompok Fondasi AI: Pencarian, Logika, dan Agen: DFS menyelam satu cabang dan tak menjamin terpendek. Pembaca dikenalkan pada kosakata pokoknya — aplikasi: robot; chatbot; game) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di studi kasus: aplikasi: robot, chatbot, game) pada sistem nyata, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: BFS menjamin jalur terpendek menurut jumlah langkah. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi: robot, chatbot, game).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi: robot, chatbot, game), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang studi kasus: aplikasi: robot, chatbot, game) pada sistem nyata yang memuat aplikasi: robot: diketahui dan ditanyakan ditulis lebih dulu, pakem pencarian terinformasi memakai heuristik menuju goal diterapkan pada aplikasi: robot, chatbot, game) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi: robot diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi: robot, chatbot, game), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam studi kasus: aplikasi: robot, chatbot, game) pada sistem nyata. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai aplikasi: robot, chatbot, game)") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam aplikasi: robot, chatbot, game)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai aplikasi: robot, chatbot, game)" sebagai bekal masuk; tanpa bekal itu, aplikasi: robot, chatbot, game) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam aplikasi: robot, chatbot, game)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kecerdasan Artifisial dan Pembelajaran Mesin, pokok ini bertumpu pada pakem A* memakai heuristik jarak garis lurus dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>F. Perbandingan dengan pendekatan lain dalam aplikasi: robot, chatbot, game)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi: robot, chatbot, game) secara tepat dalam rangkaian studi kasus: aplikasi: robot, chatbot, game) pada sistem nyata. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok aplikasi: robot tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam aplikasi: robot dalam studi kasus: aplikasi: robot, chatbot, game) pada sistem nyata</li>
    <li>Pokok chatbot pada subbab ini</li>
    <li>Pokok game) pada subbab ini</li>
    <li>Kerangka: pencarian terinformasi memakai heuristik menuju goal; kerangka kerja terkait: agen cerdas merasakan lingkungan lalu bertindak</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi: robot, chatbot, game), dibaca persis dalam pakem kelompok Fondasi AI: Pencarian, Logika, dan Agen: BFS menjamin jalur terpendek menurut jumlah langkah. Unsur istilah yang menyusunnya (aplikasi: robot; chatbot; game)) diurai lebih dulu, sebab kekeliruan pada studi kasus: aplikasi: robot, chatbot, game) pada sistem nyata umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: minimax memilih hasil minimum terbaik bagi penentu langkah. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi: robot, chatbot, game).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi: robot, chatbot, game), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang studi kasus: aplikasi: robot, chatbot, game) pada sistem nyata yang memuat aplikasi: robot: diketahui dan ditanyakan ditulis lebih dulu, pakem A* memakai heuristik jarak garis lurus diterapkan pada aplikasi: robot, chatbot, game) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi: robot diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi: robot, chatbot, game), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini studi kasus: aplikasi: robot, chatbot, game) pada sistem nyata dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang aplikasi: robot, chatbot, game)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang aplikasi: robot, chatbot, game)" sebagai bekal masuk; tanpa bekal itu, aplikasi: robot, chatbot, game) kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal studi kasus: aplikasi: robot, chatbot, game) pada sistem nyata untuk dipakai pada bab berikutnya, "Perbandingan pendekatan dalam memahami PEAS". Pada peta cabang Kecerdasan Artifisial dan Pembelajaran Mesin, pokok ini bertumpu pada pakem DFS menyelam satu cabang dan tak menjamin terpendek dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 15: Perbandingan pendekatan dalam memahami PEAS</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Agen AI: Rasional, Persepsi, dan Aksi" (Bidang Ilmu Komputer, cabang Kecerdasan Artifisial dan Pembelajaran Mesin, kelompok Fondasi AI: Pencarian, Logika, dan Agen). Isi bab bergerak melalui pengertian PEAS dan kedudukannya dalam bab ini; Bukti, data, dan contoh pendukung PEAS; Pertanyaan terbuka terkait PEAS; Teknik pengukuran yang terkait dengan PEAS. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan perbandingan pendekatan dalam memahami PEAS sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian PEAS dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan PEAS secara tepat dalam rangkaian perbandingan pendekatan dalam memahami PEAS. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil PEAS dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian PEAS dalam perbandingan pendekatan dalam memahami PEAS</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: minimax memilih hasil minimum terbaik bagi penentu langkah; kerangka kerja terkait: A* memakai heuristik jarak garis lurus</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: PEAS dipahami mengikuti pakem kelompok Fondasi AI: Pencarian, Logika, dan Agen — A* memakai heuristik jarak garis lurus. Istilah penyusunnya — PEAS — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam perbandingan pendekatan dalam memahami PEAS. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada PEAS bertumpu pada pakem kelompok ini: BFS menjamin jalur terpendek menurut jumlah langkah. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal PEAS dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi perbandingan pendekatan dalam memahami PEAS diambil kasus yang memuat PEAS, lalu PEAS dikerjakan mengikuti pakem DFS menyelam satu cabang dan tak menjamin terpendek sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data PEAS dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga PEAS harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam perbandingan pendekatan dalam memahami PEAS. Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung PEAS") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, PEAS meletakkan bekal bagi seluruh rangkaian perbandingan pendekatan dalam memahami PEAS. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung PEAS", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kecerdasan Artifisial dan Pembelajaran Mesin, subbab ini menempati simpul yang menghubungkan perbandingan pendekatan dalam memahami PEAS dengan pakem agen cerdas merasakan lingkungan lalu bertindak; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung PEAS</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan PEAS secara tepat dalam rangkaian perbandingan pendekatan dalam memahami PEAS. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok PEAS tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam perbandingan pendekatan dalam memahami PEAS</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung PEAS pada subbab ini</li>
    <li>Kerangka: A* memakai heuristik jarak garis lurus; kerangka kerja terkait: DFS menyelam satu cabang dan tak menjamin terpendek</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah PEAS, dibaca persis dalam pakem kelompok Fondasi AI: Pencarian, Logika, dan Agen: BFS menjamin jalur terpendek menurut jumlah langkah. Pembaca dikenalkan pada kosakata pokoknya — PEAS — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di perbandingan pendekatan dalam memahami PEAS, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: agen cerdas merasakan lingkungan lalu bertindak. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks PEAS.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada PEAS, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang perbandingan pendekatan dalam memahami PEAS yang memuat PEAS: diketahui dan ditanyakan ditulis lebih dulu, pakem minimax memilih hasil minimum terbaik bagi penentu langkah diterapkan pada PEAS baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada PEAS diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada PEAS, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam perbandingan pendekatan dalam memahami PEAS. Ruang subbab sebelumnya ("Pengertian PEAS dan kedudukannya dalam bab ini") dan subbab berikutnya ("Pertanyaan terbuka terkait PEAS") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian PEAS dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, PEAS kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait PEAS", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kecerdasan Artifisial dan Pembelajaran Mesin, pokok ini bertumpu pada pakem A* memakai heuristik jarak garis lurus dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>C. Pertanyaan terbuka terkait PEAS</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan PEAS secara tepat dalam rangkaian perbandingan pendekatan dalam memahami PEAS. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok PEAS tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait PEAS dalam perbandingan pendekatan dalam memahami PEAS</li>
    <li>Kerangka: pencarian terinformasi memakai heuristik menuju goal; dimensi hitung terkait: agen cerdas merasakan lingkungan lalu bertindak</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah PEAS, dibaca persis dalam pakem kelompok Fondasi AI: Pencarian, Logika, dan Agen: A* memakai heuristik jarak garis lurus. Pembaca dikenalkan pada kosakata pokoknya — PEAS — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di perbandingan pendekatan dalam memahami PEAS, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: BFS menjamin jalur terpendek menurut jumlah langkah. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks PEAS.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada PEAS, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang perbandingan pendekatan dalam memahami PEAS yang memuat PEAS: diketahui dan ditanyakan ditulis lebih dulu, pakem agen cerdas merasakan lingkungan lalu bertindak diterapkan pada PEAS baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada PEAS diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada PEAS, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam perbandingan pendekatan dalam memahami PEAS. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung PEAS") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan PEAS") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung PEAS" sebagai bekal masuk; tanpa bekal itu, PEAS kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan PEAS", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kecerdasan Artifisial dan Pembelajaran Mesin, pokok ini bertumpu pada pakem pencarian terinformasi memakai heuristik menuju goal dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>D. Teknik pengukuran yang terkait dengan PEAS</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan PEAS secara tepat dalam rangkaian perbandingan pendekatan dalam memahami PEAS. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai PEAS — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan PEAS dalam perbandingan pendekatan dalam memahami PEAS</li>
    <li>Kerangka: A* memakai heuristik jarak garis lurus; kerangka kerja terkait: BFS menjamin jalur terpendek menurut jumlah langkah</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah PEAS, dibaca persis dalam pakem kelompok Fondasi AI: Pencarian, Logika, dan Agen: A* memakai heuristik jarak garis lurus. Istilah penyusunnya — PEAS — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam perbandingan pendekatan dalam memahami PEAS. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: pencarian terinformasi memakai heuristik menuju goal. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks PEAS.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada PEAS, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang perbandingan pendekatan dalam memahami PEAS yang memuat PEAS: diketahui dan ditanyakan ditulis lebih dulu, pakem BFS menjamin jalur terpendek menurut jumlah langkah diterapkan pada PEAS baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada PEAS diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada PEAS, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini perbandingan pendekatan dalam memahami PEAS dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait PEAS") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam PEAS") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait PEAS" sebagai bekal masuk; tanpa bekal itu, PEAS kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam PEAS", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kecerdasan Artifisial dan Pembelajaran Mesin, pokok ini bertumpu pada pakem minimax memilih hasil minimum terbaik bagi penentu langkah dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada PEAS ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (pencarian terinformasi memakai heuristik menuju goal); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>E. Perbandingan dengan pendekatan lain dalam PEAS</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan PEAS secara tepat dalam rangkaian perbandingan pendekatan dalam memahami PEAS. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok PEAS tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam PEAS dalam perbandingan pendekatan dalam memahami PEAS</li>
    <li>Kerangka: pencarian terinformasi memakai heuristik menuju goal; dimensi hitung terkait: agen cerdas merasakan lingkungan lalu bertindak</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah PEAS, dibaca persis dalam pakem kelompok Fondasi AI: Pencarian, Logika, dan Agen: A* memakai heuristik jarak garis lurus. Istilah penyusunnya — PEAS — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam perbandingan pendekatan dalam memahami PEAS. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: BFS menjamin jalur terpendek menurut jumlah langkah. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks PEAS.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada PEAS, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang perbandingan pendekatan dalam memahami PEAS yang memuat PEAS: diketahui dan ditanyakan ditulis lebih dulu, pakem DFS menyelam satu cabang dan tak menjamin terpendek diterapkan pada PEAS baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada PEAS diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada PEAS, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam perbandingan pendekatan dalam memahami PEAS. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan PEAS") dan subbab berikutnya ("Sintesis sementara mengenai PEAS") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan PEAS" sebagai bekal masuk; tanpa bekal itu, PEAS kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai PEAS", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kecerdasan Artifisial dan Pembelajaran Mesin, pokok ini bertumpu pada pakem agen cerdas merasakan lingkungan lalu bertindak dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>F. Sintesis sementara mengenai PEAS</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan PEAS secara tepat dalam rangkaian perbandingan pendekatan dalam memahami PEAS. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai PEAS — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai PEAS dalam perbandingan pendekatan dalam memahami PEAS</li>
    <li>Kerangka: BFS menjamin jalur terpendek menurut jumlah langkah; kerangka kerja terkait: minimax memilih hasil minimum terbaik bagi penentu langkah</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah PEAS, dibaca persis dalam pakem kelompok Fondasi AI: Pencarian, Logika, dan Agen: BFS menjamin jalur terpendek menurut jumlah langkah. Pembaca dikenalkan pada kosakata pokoknya — PEAS — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di perbandingan pendekatan dalam memahami PEAS, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: agen cerdas merasakan lingkungan lalu bertindak. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks PEAS.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada PEAS, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang perbandingan pendekatan dalam memahami PEAS yang memuat PEAS: diketahui dan ditanyakan ditulis lebih dulu, pakem pencarian terinformasi memakai heuristik menuju goal diterapkan pada PEAS baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada PEAS diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada PEAS, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini perbandingan pendekatan dalam memahami PEAS dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam PEAS") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Perbandingan dengan pendekatan lain dalam PEAS" sebagai bekal masuk; tanpa bekal itu, PEAS kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal perbandingan pendekatan dalam memahami PEAS untuk dipakai pada bab berikutnya, "Contoh penerapan gagasan reflex, goal-based, utility-based agent". Pada peta cabang Kecerdasan Artifisial dan Pembelajaran Mesin, pokok ini bertumpu pada pakem DFS menyelam satu cabang dan tak menjamin terpendek dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 16: Contoh penerapan gagasan reflex, goal-based, utility-based agent</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Agen AI: Rasional, Persepsi, dan Aksi" (Bidang Ilmu Komputer, cabang Kecerdasan Artifisial dan Pembelajaran Mesin, kelompok Fondasi AI: Pencarian, Logika, dan Agen). Isi bab bergerak melalui pengertian reflex, goal-based, utility-based agent dan kedudukannya dalam bab ini; Salah tafsir yang lazim mengenai reflex, goal-based, utility-based agent; Sejarah singkat pemahaman tentang reflex, goal-based, utility-based agent; Perbandingan dengan pendekatan lain dalam reflex, goal-based, utility-based agent. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan contoh penerapan gagasan reflex, goal-based, utility-based agent sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian reflex, goal-based, utility-based agent dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan reflex, goal-based, utility-based agent secara tepat dalam rangkaian contoh penerapan gagasan reflex, goal-based, utility-based agent. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai reflex — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian reflex dalam contoh penerapan gagasan reflex, goal-based, utility-based agent</li>
    <li>Pokok goal-based pada subbab ini</li>
    <li>Pokok utility-based agent pada subbab ini</li>
    <li>Kerangka: agen cerdas merasakan lingkungan lalu bertindak; kerangka kerja terkait: minimax memilih hasil minimum terbaik bagi penentu langkah</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: reflex, goal-based, utility-based agent dipahami mengikuti pakem kelompok Fondasi AI: Pencarian, Logika, dan Agen — DFS menyelam satu cabang dan tak menjamin terpendek. Istilah penyusunnya — reflex; goal-based; utility-based agent — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam contoh penerapan gagasan reflex, goal-based, utility-based agent. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada reflex, goal-based, utility-based agent bertumpu pada pakem kelompok ini: agen cerdas merasakan lingkungan lalu bertindak. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal reflex, goal-based, utility-based agent dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi contoh penerapan gagasan reflex, goal-based, utility-based agent diambil kasus yang memuat reflex, lalu reflex, goal-based, utility-based agent dikerjakan mengikuti pakem minimax memilih hasil minimum terbaik bagi penentu langkah sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data reflex dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga reflex, goal-based, utility-based agent harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam contoh penerapan gagasan reflex, goal-based, utility-based agent. Ruang subbab berikutnya ("Salah tafsir yang lazim mengenai reflex, goal-based, utility-based agent") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, reflex, goal-based, utility-based agent meletakkan bekal bagi seluruh rangkaian contoh penerapan gagasan reflex, goal-based, utility-based agent. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai reflex, goal-based, utility-based agent", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kecerdasan Artifisial dan Pembelajaran Mesin, subbab ini menempati simpul yang menghubungkan contoh penerapan gagasan reflex, goal-based, utility-based agent dengan pakem A* memakai heuristik jarak garis lurus; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>B. Salah tafsir yang lazim mengenai reflex, goal-based, utility-based agent</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan reflex, goal-based, utility-based agent secara tepat dalam rangkaian contoh penerapan gagasan reflex, goal-based, utility-based agent. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai reflex — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai reflex dalam contoh penerapan gagasan reflex, goal-based, utility-based agent</li>
    <li>Pokok goal-based pada subbab ini</li>
    <li>Pokok utility-based agent pada subbab ini</li>
    <li>Kerangka: BFS menjamin jalur terpendek menurut jumlah langkah; kerangka kerja terkait: agen cerdas merasakan lingkungan lalu bertindak</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah reflex, goal-based, utility-based agent, dibaca persis dalam pakem kelompok Fondasi AI: Pencarian, Logika, dan Agen: BFS menjamin jalur terpendek menurut jumlah langkah. Pembaca dikenalkan pada kosakata pokoknya — reflex; goal-based; utility-based agent — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di contoh penerapan gagasan reflex, goal-based, utility-based agent, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: agen cerdas merasakan lingkungan lalu bertindak. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks reflex, goal-based, utility-based agent.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada reflex, goal-based, utility-based agent, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang contoh penerapan gagasan reflex, goal-based, utility-based agent yang memuat reflex: diketahui dan ditanyakan ditulis lebih dulu, pakem DFS menyelam satu cabang dan tak menjamin terpendek diterapkan pada reflex, goal-based, utility-based agent baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada reflex diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada reflex, goal-based, utility-based agent, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam contoh penerapan gagasan reflex, goal-based, utility-based agent. Ruang subbab sebelumnya ("Pengertian reflex, goal-based, utility-based agent dan kedudukannya dalam bab ini") dan subbab berikutnya ("Sejarah singkat pemahaman tentang reflex, goal-based, utility-based agent") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian reflex, goal-based, utility-based agent dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, reflex, goal-based, utility-based agent kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang reflex, goal-based, utility-based agent", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kecerdasan Artifisial dan Pembelajaran Mesin, pokok ini bertumpu pada pakem pencarian terinformasi memakai heuristik menuju goal dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada reflex, goal-based, utility-based agent ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (agen cerdas merasakan lingkungan lalu bertindak); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>C. Sejarah singkat pemahaman tentang reflex, goal-based, utility-based agent</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan reflex, goal-based, utility-based agent secara tepat dalam rangkaian contoh penerapan gagasan reflex, goal-based, utility-based agent. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai reflex — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang reflex dalam contoh penerapan gagasan reflex, goal-based, utility-based agent</li>
    <li>Pokok goal-based pada subbab ini</li>
    <li>Pokok utility-based agent pada subbab ini</li>
    <li>Kerangka: agen cerdas merasakan lingkungan lalu bertindak; kerangka kerja terkait: A* memakai heuristik jarak garis lurus</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: reflex, goal-based, utility-based agent dipahami mengikuti pakem kelompok Fondasi AI: Pencarian, Logika, dan Agen — pencarian terinformasi memakai heuristik menuju goal. Unsur istilah yang menyusunnya (reflex; goal-based; utility-based agent) diurai lebih dulu, sebab kekeliruan pada contoh penerapan gagasan reflex, goal-based, utility-based agent umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada reflex, goal-based, utility-based agent bertumpu pada pakem kelompok ini: minimax memilih hasil minimum terbaik bagi penentu langkah. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal reflex, goal-based, utility-based agent dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi contoh penerapan gagasan reflex, goal-based, utility-based agent diambil kasus yang memuat reflex, lalu reflex, goal-based, utility-based agent dikerjakan mengikuti pakem DFS menyelam satu cabang dan tak menjamin terpendek sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data reflex dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga reflex, goal-based, utility-based agent harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam contoh penerapan gagasan reflex, goal-based, utility-based agent. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai reflex, goal-based, utility-based agent") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam reflex, goal-based, utility-based agent") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai reflex, goal-based, utility-based agent" sebagai bekal masuk; tanpa bekal itu, reflex, goal-based, utility-based agent kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam reflex, goal-based, utility-based agent", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kecerdasan Artifisial dan Pembelajaran Mesin, subbab ini menempati simpul yang menghubungkan contoh penerapan gagasan reflex, goal-based, utility-based agent dengan pakem A* memakai heuristik jarak garis lurus; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>D. Perbandingan dengan pendekatan lain dalam reflex, goal-based, utility-based agent</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan reflex, goal-based, utility-based agent secara tepat dalam rangkaian contoh penerapan gagasan reflex, goal-based, utility-based agent. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai reflex — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam reflex dalam contoh penerapan gagasan reflex, goal-based, utility-based agent</li>
    <li>Pokok goal-based pada subbab ini</li>
    <li>Pokok utility-based agent pada subbab ini</li>
    <li>Kerangka: agen cerdas merasakan lingkungan lalu bertindak; dimensi hitung terkait: BFS menjamin jalur terpendek menurut jumlah langkah</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah reflex, goal-based, utility-based agent, dibaca persis dalam pakem kelompok Fondasi AI: Pencarian, Logika, dan Agen: A* memakai heuristik jarak garis lurus. Istilah penyusunnya — reflex; goal-based; utility-based agent — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam contoh penerapan gagasan reflex, goal-based, utility-based agent. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: BFS menjamin jalur terpendek menurut jumlah langkah. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks reflex, goal-based, utility-based agent.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada reflex, goal-based, utility-based agent, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang contoh penerapan gagasan reflex, goal-based, utility-based agent yang memuat reflex: diketahui dan ditanyakan ditulis lebih dulu, pakem agen cerdas merasakan lingkungan lalu bertindak diterapkan pada reflex, goal-based, utility-based agent baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada reflex diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada reflex, goal-based, utility-based agent, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini contoh penerapan gagasan reflex, goal-based, utility-based agent dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang reflex, goal-based, utility-based agent") dan subbab berikutnya ("Sintesis sementara mengenai reflex, goal-based, utility-based agent") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang reflex, goal-based, utility-based agent" sebagai bekal masuk; tanpa bekal itu, reflex, goal-based, utility-based agent kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai reflex, goal-based, utility-based agent", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kecerdasan Artifisial dan Pembelajaran Mesin, pokok ini bertumpu pada pakem pencarian terinformasi memakai heuristik menuju goal dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>E. Sintesis sementara mengenai reflex, goal-based, utility-based agent</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan reflex, goal-based, utility-based agent secara tepat dalam rangkaian contoh penerapan gagasan reflex, goal-based, utility-based agent. Pada akhir subbab, pembaca sanggup membedakan reflex dari goal-based dan memilih pendekatan yang tepat untuk masing-masing di dalam contoh penerapan gagasan reflex, goal-based, utility-based agent.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai reflex dalam contoh penerapan gagasan reflex, goal-based, utility-based agent</li>
    <li>Pokok goal-based pada subbab ini</li>
    <li>Pokok utility-based agent pada subbab ini</li>
    <li>Kerangka: A* memakai heuristik jarak garis lurus; dimensi hitung terkait: DFS menyelam satu cabang dan tak menjamin terpendek</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: reflex, goal-based, utility-based agent dipahami mengikuti pakem kelompok Fondasi AI: Pencarian, Logika, dan Agen — agen cerdas merasakan lingkungan lalu bertindak. Istilah penyusunnya — reflex; goal-based; utility-based agent — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam contoh penerapan gagasan reflex, goal-based, utility-based agent. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada reflex, goal-based, utility-based agent bertumpu pada pakem kelompok ini: A* memakai heuristik jarak garis lurus. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal reflex, goal-based, utility-based agent dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi contoh penerapan gagasan reflex, goal-based, utility-based agent diambil kasus yang memuat reflex, lalu reflex, goal-based, utility-based agent dikerjakan mengikuti pakem minimax memilih hasil minimum terbaik bagi penentu langkah sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data reflex dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga reflex, goal-based, utility-based agent harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam contoh penerapan gagasan reflex, goal-based, utility-based agent. Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam reflex, goal-based, utility-based agent") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Perbandingan dengan pendekatan lain dalam reflex, goal-based, utility-based agent" sebagai bekal masuk; tanpa bekal itu, reflex, goal-based, utility-based agent kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal contoh penerapan gagasan reflex, goal-based, utility-based agent untuk dipakai pada bab berikutnya, "Sejarah perkembangan pemahaman tentang PEAS". Dalam susunan cabang Kecerdasan Artifisial dan Pembelajaran Mesin, subbab ini menempati simpul yang menghubungkan contoh penerapan gagasan reflex, goal-based, utility-based agent dengan pakem DFS menyelam satu cabang dan tak menjamin terpendek; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 17: Sejarah perkembangan pemahaman tentang PEAS</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Agen AI: Rasional, Persepsi, dan Aksi" (Bidang Ilmu Komputer, cabang Kecerdasan Artifisial dan Pembelajaran Mesin, kelompok Fondasi AI: Pencarian, Logika, dan Agen). Isi bab bergerak melalui pengertian PEAS dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar PEAS; Pertanyaan terbuka terkait PEAS; Teknik pengukuran yang terkait dengan PEAS. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan sejarah perkembangan pemahaman tentang PEAS sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian PEAS dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan PEAS secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang PEAS. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai PEAS — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian PEAS dalam sejarah perkembangan pemahaman tentang PEAS</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: DFS menyelam satu cabang dan tak menjamin terpendek; kerangka kerja terkait: agen cerdas merasakan lingkungan lalu bertindak</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: PEAS dipahami mengikuti pakem kelompok Fondasi AI: Pencarian, Logika, dan Agen — pencarian terinformasi memakai heuristik menuju goal. Unsur istilah yang menyusunnya (PEAS) diurai lebih dulu, sebab kekeliruan pada sejarah perkembangan pemahaman tentang PEAS umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada PEAS bertumpu pada pakem kelompok ini: A* memakai heuristik jarak garis lurus. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal PEAS dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi sejarah perkembangan pemahaman tentang PEAS diambil kasus yang memuat PEAS, lalu PEAS dikerjakan mengikuti pakem BFS menjamin jalur terpendek menurut jumlah langkah sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data PEAS dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga PEAS harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam sejarah perkembangan pemahaman tentang PEAS. Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar PEAS") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, PEAS meletakkan bekal bagi seluruh rangkaian sejarah perkembangan pemahaman tentang PEAS. Ke depan, hasilnya diteruskan ke "Besaran penentu dan hubungan dasar PEAS", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kecerdasan Artifisial dan Pembelajaran Mesin, subbab ini menempati simpul yang menghubungkan sejarah perkembangan pemahaman tentang PEAS dengan pakem minimax memilih hasil minimum terbaik bagi penentu langkah; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar PEAS</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan PEAS secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang PEAS. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai PEAS — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam sejarah perkembangan pemahaman tentang PEAS</li>
    <li>Pokok hubungan dasar PEAS pada subbab ini</li>
    <li>Kerangka: A* memakai heuristik jarak garis lurus; kerangka kerja terkait: DFS menyelam satu cabang dan tak menjamin terpendek</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah PEAS, dibaca persis dalam pakem kelompok Fondasi AI: Pencarian, Logika, dan Agen: pencarian terinformasi memakai heuristik menuju goal. Unsur istilah yang menyusunnya (PEAS) diurai lebih dulu, sebab kekeliruan pada sejarah perkembangan pemahaman tentang PEAS umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: DFS menyelam satu cabang dan tak menjamin terpendek. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks PEAS.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada PEAS, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang sejarah perkembangan pemahaman tentang PEAS yang memuat PEAS: diketahui dan ditanyakan ditulis lebih dulu, pakem agen cerdas merasakan lingkungan lalu bertindak diterapkan pada PEAS baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada PEAS diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada PEAS, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini sejarah perkembangan pemahaman tentang PEAS dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pengertian PEAS dan kedudukannya dalam bab ini") dan subbab berikutnya ("Pertanyaan terbuka terkait PEAS") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian PEAS dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, PEAS kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait PEAS", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kecerdasan Artifisial dan Pembelajaran Mesin, pokok ini bertumpu pada pakem A* memakai heuristik jarak garis lurus dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada PEAS ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (DFS menyelam satu cabang dan tak menjamin terpendek); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>C. Pertanyaan terbuka terkait PEAS</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan PEAS secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang PEAS. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil PEAS dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait PEAS dalam sejarah perkembangan pemahaman tentang PEAS</li>
    <li>Kerangka: A* memakai heuristik jarak garis lurus; dimensi hitung terkait: minimax memilih hasil minimum terbaik bagi penentu langkah</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: PEAS dipahami mengikuti pakem kelompok Fondasi AI: Pencarian, Logika, dan Agen — A* memakai heuristik jarak garis lurus. Istilah penyusunnya — PEAS — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam sejarah perkembangan pemahaman tentang PEAS. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada PEAS bertumpu pada pakem kelompok ini: BFS menjamin jalur terpendek menurut jumlah langkah. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal PEAS dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi sejarah perkembangan pemahaman tentang PEAS diambil kasus yang memuat PEAS, lalu PEAS dikerjakan mengikuti pakem agen cerdas merasakan lingkungan lalu bertindak sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data PEAS dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga PEAS harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam sejarah perkembangan pemahaman tentang PEAS. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar PEAS") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan PEAS") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar PEAS" sebagai bekal masuk; tanpa bekal itu, PEAS kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan PEAS", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kecerdasan Artifisial dan Pembelajaran Mesin, subbab ini menempati simpul yang menghubungkan sejarah perkembangan pemahaman tentang PEAS dengan pakem minimax memilih hasil minimum terbaik bagi penentu langkah; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>D. Teknik pengukuran yang terkait dengan PEAS</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan PEAS secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang PEAS. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai PEAS — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan PEAS dalam sejarah perkembangan pemahaman tentang PEAS</li>
    <li>Kerangka: minimax memilih hasil minimum terbaik bagi penentu langkah; dimensi hitung terkait: agen cerdas merasakan lingkungan lalu bertindak</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah PEAS, dibaca persis dalam pakem kelompok Fondasi AI: Pencarian, Logika, dan Agen: agen cerdas merasakan lingkungan lalu bertindak. Unsur istilah yang menyusunnya (PEAS) diurai lebih dulu, sebab kekeliruan pada sejarah perkembangan pemahaman tentang PEAS umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: pencarian terinformasi memakai heuristik menuju goal. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks PEAS.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada PEAS, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang sejarah perkembangan pemahaman tentang PEAS yang memuat PEAS: diketahui dan ditanyakan ditulis lebih dulu, pakem DFS menyelam satu cabang dan tak menjamin terpendek diterapkan pada PEAS baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada PEAS diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada PEAS, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam sejarah perkembangan pemahaman tentang PEAS. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait PEAS") dan subbab berikutnya ("Sintesis sementara mengenai PEAS") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait PEAS" sebagai bekal masuk; tanpa bekal itu, PEAS kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai PEAS", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kecerdasan Artifisial dan Pembelajaran Mesin, pokok ini bertumpu pada pakem BFS menjamin jalur terpendek menurut jumlah langkah dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada PEAS ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (pencarian terinformasi memakai heuristik menuju goal); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>E. Sintesis sementara mengenai PEAS</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan PEAS secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang PEAS. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok PEAS tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai PEAS dalam sejarah perkembangan pemahaman tentang PEAS</li>
    <li>Kerangka: agen cerdas merasakan lingkungan lalu bertindak; kerangka kerja terkait: pencarian terinformasi memakai heuristik menuju goal</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: PEAS dipahami mengikuti pakem kelompok Fondasi AI: Pencarian, Logika, dan Agen — agen cerdas merasakan lingkungan lalu bertindak. Pembaca dikenalkan pada kosakata pokoknya — PEAS — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di sejarah perkembangan pemahaman tentang PEAS, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada PEAS bertumpu pada pakem kelompok ini: A* memakai heuristik jarak garis lurus. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal PEAS dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi sejarah perkembangan pemahaman tentang PEAS diambil kasus yang memuat PEAS, lalu PEAS dikerjakan mengikuti pakem minimax memilih hasil minimum terbaik bagi penentu langkah sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data PEAS dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga PEAS harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam sejarah perkembangan pemahaman tentang PEAS. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan PEAS") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan PEAS" sebagai bekal masuk; tanpa bekal itu, PEAS kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal sejarah perkembangan pemahaman tentang PEAS untuk dipakai pada bab berikutnya, "Pertanyaan terbuka seputar aplikasi industri". Dalam susunan cabang Kecerdasan Artifisial dan Pembelajaran Mesin, subbab ini menempati simpul yang menghubungkan sejarah perkembangan pemahaman tentang PEAS dengan pakem BFS menjamin jalur terpendek menurut jumlah langkah; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 18: Pertanyaan terbuka seputar aplikasi industri</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Agen AI: Rasional, Persepsi, dan Aksi" (Bidang Ilmu Komputer, cabang Kecerdasan Artifisial dan Pembelajaran Mesin, kelompok Fondasi AI: Pencarian, Logika, dan Agen). Isi bab bergerak melalui besaran penentu dan hubungan dasar aplikasi industri; Mekanisme aplikasi industri langkah demi langkah; Teknik pengukuran yang terkait dengan aplikasi industri; Perbandingan dengan pendekatan lain dalam aplikasi industri. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan pertanyaan terbuka seputar aplikasi industri sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar aplikasi industri</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi industri secara tepat dalam rangkaian pertanyaan terbuka seputar aplikasi industri. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil aplikasi industri dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam pertanyaan terbuka seputar aplikasi industri</li>
    <li>Pokok hubungan dasar aplikasi industri pada subbab ini</li>
    <li>Kerangka: DFS menyelam satu cabang dan tak menjamin terpendek; kerangka kerja terkait: pencarian terinformasi memakai heuristik menuju goal</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi industri, dibaca persis dalam pakem kelompok Fondasi AI: Pencarian, Logika, dan Agen: BFS menjamin jalur terpendek menurut jumlah langkah. Istilah penyusunnya — aplikasi industri — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam pertanyaan terbuka seputar aplikasi industri. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: agen cerdas merasakan lingkungan lalu bertindak. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi industri.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi industri, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang pertanyaan terbuka seputar aplikasi industri yang memuat aplikasi industri: diketahui dan ditanyakan ditulis lebih dulu, pakem pencarian terinformasi memakai heuristik menuju goal diterapkan pada aplikasi industri baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi industri diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi industri, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pertanyaan terbuka seputar aplikasi industri. Ruang subbab berikutnya ("Mekanisme aplikasi industri langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, aplikasi industri meletakkan bekal bagi seluruh rangkaian pertanyaan terbuka seputar aplikasi industri. Ke depan, hasilnya diteruskan ke "Mekanisme aplikasi industri langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kecerdasan Artifisial dan Pembelajaran Mesin, pokok ini bertumpu pada pakem DFS menyelam satu cabang dan tak menjamin terpendek dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada aplikasi industri ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (agen cerdas merasakan lingkungan lalu bertindak); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>B. Mekanisme aplikasi industri langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi industri secara tepat dalam rangkaian pertanyaan terbuka seputar aplikasi industri. Pada akhir subbab, pembaca sanggup membedakan aplikasi industri dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam pertanyaan terbuka seputar aplikasi industri.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme aplikasi industri langkah demi langkah dalam pertanyaan terbuka seputar aplikasi industri</li>
    <li>Kerangka: pencarian terinformasi memakai heuristik menuju goal; kerangka kerja terkait: minimax memilih hasil minimum terbaik bagi penentu langkah</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi industri dipahami mengikuti pakem kelompok Fondasi AI: Pencarian, Logika, dan Agen — A* memakai heuristik jarak garis lurus. Istilah penyusunnya — aplikasi industri — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam pertanyaan terbuka seputar aplikasi industri. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi industri bertumpu pada pakem kelompok ini: agen cerdas merasakan lingkungan lalu bertindak. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi industri dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi pertanyaan terbuka seputar aplikasi industri diambil kasus yang memuat aplikasi industri, lalu aplikasi industri dikerjakan mengikuti pakem DFS menyelam satu cabang dan tak menjamin terpendek sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi industri dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi industri harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pertanyaan terbuka seputar aplikasi industri. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar aplikasi industri") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan aplikasi industri") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar aplikasi industri" sebagai bekal masuk; tanpa bekal itu, aplikasi industri kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan aplikasi industri", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kecerdasan Artifisial dan Pembelajaran Mesin, subbab ini menempati simpul yang menghubungkan pertanyaan terbuka seputar aplikasi industri dengan pakem pencarian terinformasi memakai heuristik menuju goal; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada aplikasi industri, kekeliruan khas pembaca adalah tertukar antara aplikasi industri dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>C. Teknik pengukuran yang terkait dengan aplikasi industri</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi industri secara tepat dalam rangkaian pertanyaan terbuka seputar aplikasi industri. Pada akhir subbab, pembaca sanggup membedakan aplikasi industri dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam pertanyaan terbuka seputar aplikasi industri.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan aplikasi industri dalam pertanyaan terbuka seputar aplikasi industri</li>
    <li>Kerangka: DFS menyelam satu cabang dan tak menjamin terpendek; kerangka kerja terkait: A* memakai heuristik jarak garis lurus</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi industri, dibaca persis dalam pakem kelompok Fondasi AI: Pencarian, Logika, dan Agen: DFS menyelam satu cabang dan tak menjamin terpendek. Unsur istilah yang menyusunnya (aplikasi industri) diurai lebih dulu, sebab kekeliruan pada pertanyaan terbuka seputar aplikasi industri umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: BFS menjamin jalur terpendek menurut jumlah langkah. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi industri.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi industri, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang pertanyaan terbuka seputar aplikasi industri yang memuat aplikasi industri: diketahui dan ditanyakan ditulis lebih dulu, pakem minimax memilih hasil minimum terbaik bagi penentu langkah diterapkan pada aplikasi industri baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi industri diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi industri, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pertanyaan terbuka seputar aplikasi industri. Ruang subbab sebelumnya ("Mekanisme aplikasi industri langkah demi langkah") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam aplikasi industri") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme aplikasi industri langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, aplikasi industri kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam aplikasi industri", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kecerdasan Artifisial dan Pembelajaran Mesin, pokok ini bertumpu pada pakem agen cerdas merasakan lingkungan lalu bertindak dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada aplikasi industri ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (BFS menjamin jalur terpendek menurut jumlah langkah); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>D. Perbandingan dengan pendekatan lain dalam aplikasi industri</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi industri secara tepat dalam rangkaian pertanyaan terbuka seputar aplikasi industri. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok aplikasi industri tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam aplikasi industri dalam pertanyaan terbuka seputar aplikasi industri</li>
    <li>Kerangka: A* memakai heuristik jarak garis lurus; kerangka kerja terkait: BFS menjamin jalur terpendek menurut jumlah langkah</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aplikasi industri sebagaimana dirumuskan pakem kelompok Fondasi AI: Pencarian, Logika, dan Agen: pencarian terinformasi memakai heuristik menuju goal. Unsur istilah yang menyusunnya (aplikasi industri) diurai lebih dulu, sebab kekeliruan pada pertanyaan terbuka seputar aplikasi industri umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aplikasi industri diringkas oleh pakem kelompok berikut: minimax memilih hasil minimum terbaik bagi penentu langkah. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aplikasi industri pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aplikasi industri dari awal sampai akhir: rumusan soal, penerapan pakem BFS menjamin jalur terpendek menurut jumlah langkah pada aplikasi industri, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aplikasi industri yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aplikasi industri dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pertanyaan terbuka seputar aplikasi industri. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan aplikasi industri") dan subbab berikutnya ("Sintesis sementara mengenai aplikasi industri") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan aplikasi industri" sebagai bekal masuk; tanpa bekal itu, aplikasi industri kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai aplikasi industri", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kecerdasan Artifisial dan Pembelajaran Mesin ditopang oleh pakem agen cerdas merasakan lingkungan lalu bertindak; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aplikasi industri sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>E. Sintesis sementara mengenai aplikasi industri</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi industri secara tepat dalam rangkaian pertanyaan terbuka seputar aplikasi industri. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai aplikasi industri — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai aplikasi industri dalam pertanyaan terbuka seputar aplikasi industri</li>
    <li>Kerangka: DFS menyelam satu cabang dan tak menjamin terpendek; kerangka kerja terkait: BFS menjamin jalur terpendek menurut jumlah langkah</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aplikasi industri sebagaimana dirumuskan pakem kelompok Fondasi AI: Pencarian, Logika, dan Agen: A* memakai heuristik jarak garis lurus. Istilah penyusunnya — aplikasi industri — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam pertanyaan terbuka seputar aplikasi industri. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aplikasi industri diringkas oleh pakem kelompok berikut: minimax memilih hasil minimum terbaik bagi penentu langkah. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aplikasi industri pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aplikasi industri dari awal sampai akhir: rumusan soal, penerapan pakem agen cerdas merasakan lingkungan lalu bertindak pada aplikasi industri, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aplikasi industri yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aplikasi industri dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini pertanyaan terbuka seputar aplikasi industri dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam aplikasi industri") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Perbandingan dengan pendekatan lain dalam aplikasi industri" sebagai bekal masuk; tanpa bekal itu, aplikasi industri kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal pertanyaan terbuka seputar aplikasi industri untuk dipakai pada bab berikutnya, "Studi kasus: PEAS pada sistem nyata". Kedudukan subbab ini pada cabang Kecerdasan Artifisial dan Pembelajaran Mesin ditopang oleh pakem BFS menjamin jalur terpendek menurut jumlah langkah; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aplikasi industri sebagai bahan mentahnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 19: Studi kasus: PEAS pada sistem nyata</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Agen AI: Rasional, Persepsi, dan Aksi" (Bidang Ilmu Komputer, cabang Kecerdasan Artifisial dan Pembelajaran Mesin, kelompok Fondasi AI: Pencarian, Logika, dan Agen). Isi bab bergerak melalui pengertian PEAS dan kedudukannya dalam bab ini; Batas keabsahan dan kegagalan model PEAS; Salah tafsir yang lazim mengenai PEAS; Teknik pengukuran yang terkait dengan PEAS. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan studi kasus: PEAS pada sistem nyata sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian PEAS dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan PEAS secara tepat dalam rangkaian studi kasus: PEAS pada sistem nyata. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai PEAS — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian PEAS dalam studi kasus: PEAS pada sistem nyata</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: A* memakai heuristik jarak garis lurus; dimensi hitung terkait: minimax memilih hasil minimum terbaik bagi penentu langkah</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah PEAS, dibaca persis dalam pakem kelompok Fondasi AI: Pencarian, Logika, dan Agen: BFS menjamin jalur terpendek menurut jumlah langkah. Pembaca dikenalkan pada kosakata pokoknya — PEAS — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di studi kasus: PEAS pada sistem nyata, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: A* memakai heuristik jarak garis lurus. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks PEAS.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada PEAS, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang studi kasus: PEAS pada sistem nyata yang memuat PEAS: diketahui dan ditanyakan ditulis lebih dulu, pakem pencarian terinformasi memakai heuristik menuju goal diterapkan pada PEAS baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada PEAS diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada PEAS, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam studi kasus: PEAS pada sistem nyata. Ruang subbab berikutnya ("Batas keabsahan dan kegagalan model PEAS") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, PEAS meletakkan bekal bagi seluruh rangkaian studi kasus: PEAS pada sistem nyata. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model PEAS", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kecerdasan Artifisial dan Pembelajaran Mesin, pokok ini bertumpu pada pakem minimax memilih hasil minimum terbaik bagi penentu langkah dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>B. Batas keabsahan dan kegagalan model PEAS</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan PEAS secara tepat dalam rangkaian studi kasus: PEAS pada sistem nyata. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok PEAS tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam studi kasus: PEAS pada sistem nyata</li>
    <li>Pokok kegagalan model PEAS pada subbab ini</li>
    <li>Kerangka: minimax memilih hasil minimum terbaik bagi penentu langkah; dimensi hitung terkait: agen cerdas merasakan lingkungan lalu bertindak</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: PEAS dipahami mengikuti pakem kelompok Fondasi AI: Pencarian, Logika, dan Agen — DFS menyelam satu cabang dan tak menjamin terpendek. Unsur istilah yang menyusunnya (PEAS) diurai lebih dulu, sebab kekeliruan pada studi kasus: PEAS pada sistem nyata umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada PEAS bertumpu pada pakem kelompok ini: minimax memilih hasil minimum terbaik bagi penentu langkah. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal PEAS dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi studi kasus: PEAS pada sistem nyata diambil kasus yang memuat PEAS, lalu PEAS dikerjakan mengikuti pakem A* memakai heuristik jarak garis lurus sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data PEAS dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga PEAS harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam studi kasus: PEAS pada sistem nyata. Ruang subbab sebelumnya ("Pengertian PEAS dan kedudukannya dalam bab ini") dan subbab berikutnya ("Salah tafsir yang lazim mengenai PEAS") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian PEAS dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, PEAS kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai PEAS", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kecerdasan Artifisial dan Pembelajaran Mesin, subbab ini menempati simpul yang menghubungkan studi kasus: PEAS pada sistem nyata dengan pakem pencarian terinformasi memakai heuristik menuju goal; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>C. Salah tafsir yang lazim mengenai PEAS</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan PEAS secara tepat dalam rangkaian studi kasus: PEAS pada sistem nyata. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil PEAS dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai PEAS dalam studi kasus: PEAS pada sistem nyata</li>
    <li>Kerangka: BFS menjamin jalur terpendek menurut jumlah langkah; dimensi hitung terkait: agen cerdas merasakan lingkungan lalu bertindak</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: PEAS dipahami mengikuti pakem kelompok Fondasi AI: Pencarian, Logika, dan Agen — minimax memilih hasil minimum terbaik bagi penentu langkah. Istilah penyusunnya — PEAS — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam studi kasus: PEAS pada sistem nyata. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada PEAS bertumpu pada pakem kelompok ini: DFS menyelam satu cabang dan tak menjamin terpendek. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal PEAS dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi studi kasus: PEAS pada sistem nyata diambil kasus yang memuat PEAS, lalu PEAS dikerjakan mengikuti pakem A* memakai heuristik jarak garis lurus sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data PEAS dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga PEAS harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam studi kasus: PEAS pada sistem nyata. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model PEAS") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan PEAS") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model PEAS" sebagai bekal masuk; tanpa bekal itu, PEAS kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan PEAS", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kecerdasan Artifisial dan Pembelajaran Mesin, subbab ini menempati simpul yang menghubungkan studi kasus: PEAS pada sistem nyata dengan pakem agen cerdas merasakan lingkungan lalu bertindak; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada PEAS, kekeliruan khas pembaca adalah tertukar antara PEAS dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>D. Teknik pengukuran yang terkait dengan PEAS</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan PEAS secara tepat dalam rangkaian studi kasus: PEAS pada sistem nyata. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil PEAS dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan PEAS dalam studi kasus: PEAS pada sistem nyata</li>
    <li>Kerangka: BFS menjamin jalur terpendek menurut jumlah langkah; kerangka kerja terkait: agen cerdas merasakan lingkungan lalu bertindak</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah PEAS, dibaca persis dalam pakem kelompok Fondasi AI: Pencarian, Logika, dan Agen: DFS menyelam satu cabang dan tak menjamin terpendek. Pembaca dikenalkan pada kosakata pokoknya — PEAS — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di studi kasus: PEAS pada sistem nyata, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: pencarian terinformasi memakai heuristik menuju goal. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks PEAS.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada PEAS, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang studi kasus: PEAS pada sistem nyata yang memuat PEAS: diketahui dan ditanyakan ditulis lebih dulu, pakem agen cerdas merasakan lingkungan lalu bertindak diterapkan pada PEAS baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada PEAS diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada PEAS, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam studi kasus: PEAS pada sistem nyata. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai PEAS") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam PEAS") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai PEAS" sebagai bekal masuk; tanpa bekal itu, PEAS kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam PEAS", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kecerdasan Artifisial dan Pembelajaran Mesin, pokok ini bertumpu pada pakem BFS menjamin jalur terpendek menurut jumlah langkah dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada PEAS ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (pencarian terinformasi memakai heuristik menuju goal); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>E. Perbandingan dengan pendekatan lain dalam PEAS</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan PEAS secara tepat dalam rangkaian studi kasus: PEAS pada sistem nyata. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok PEAS tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam PEAS dalam studi kasus: PEAS pada sistem nyata</li>
    <li>Kerangka: BFS menjamin jalur terpendek menurut jumlah langkah; dimensi hitung terkait: DFS menyelam satu cabang dan tak menjamin terpendek</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah PEAS, dibaca persis dalam pakem kelompok Fondasi AI: Pencarian, Logika, dan Agen: DFS menyelam satu cabang dan tak menjamin terpendek. Unsur istilah yang menyusunnya (PEAS) diurai lebih dulu, sebab kekeliruan pada studi kasus: PEAS pada sistem nyata umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: BFS menjamin jalur terpendek menurut jumlah langkah. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks PEAS.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada PEAS, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang studi kasus: PEAS pada sistem nyata yang memuat PEAS: diketahui dan ditanyakan ditulis lebih dulu, pakem A* memakai heuristik jarak garis lurus diterapkan pada PEAS baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada PEAS diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada PEAS, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam studi kasus: PEAS pada sistem nyata. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan PEAS") dan subbab berikutnya ("Sintesis sementara mengenai PEAS") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan PEAS" sebagai bekal masuk; tanpa bekal itu, PEAS kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai PEAS", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kecerdasan Artifisial dan Pembelajaran Mesin, pokok ini bertumpu pada pakem agen cerdas merasakan lingkungan lalu bertindak dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>F. Sintesis sementara mengenai PEAS</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan PEAS secara tepat dalam rangkaian studi kasus: PEAS pada sistem nyata. Pada akhir subbab, pembaca sanggup membedakan PEAS dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam studi kasus: PEAS pada sistem nyata.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai PEAS dalam studi kasus: PEAS pada sistem nyata</li>
    <li>Kerangka: A* memakai heuristik jarak garis lurus; kerangka kerja terkait: DFS menyelam satu cabang dan tak menjamin terpendek</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: PEAS dipahami mengikuti pakem kelompok Fondasi AI: Pencarian, Logika, dan Agen — A* memakai heuristik jarak garis lurus. Pembaca dikenalkan pada kosakata pokoknya — PEAS — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di studi kasus: PEAS pada sistem nyata, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada PEAS bertumpu pada pakem kelompok ini: minimax memilih hasil minimum terbaik bagi penentu langkah. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal PEAS dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi studi kasus: PEAS pada sistem nyata diambil kasus yang memuat PEAS, lalu PEAS dikerjakan mengikuti pakem agen cerdas merasakan lingkungan lalu bertindak sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data PEAS dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga PEAS harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini studi kasus: PEAS pada sistem nyata dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam PEAS") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Perbandingan dengan pendekatan lain dalam PEAS" sebagai bekal masuk; tanpa bekal itu, PEAS kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal studi kasus: PEAS pada sistem nyata untuk dipakai pada bab berikutnya, "Teknik analisis terkait PEAS". Dalam susunan cabang Kecerdasan Artifisial dan Pembelajaran Mesin, subbab ini menempati simpul yang menghubungkan studi kasus: PEAS pada sistem nyata dengan pakem pencarian terinformasi memakai heuristik menuju goal; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 20: Teknik analisis terkait PEAS</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Agen AI: Rasional, Persepsi, dan Aksi" (Bidang Ilmu Komputer, cabang Kecerdasan Artifisial dan Pembelajaran Mesin, kelompok Fondasi AI: Pencarian, Logika, dan Agen). Isi bab bergerak melalui pengertian PEAS dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar PEAS; Mekanisme PEAS langkah demi langkah; Salah tafsir yang lazim mengenai PEAS. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan teknik analisis terkait PEAS sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian PEAS dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan PEAS secara tepat dalam rangkaian teknik analisis terkait PEAS. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil PEAS dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian PEAS dalam teknik analisis terkait PEAS</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: minimax memilih hasil minimum terbaik bagi penentu langkah; kerangka kerja terkait: A* memakai heuristik jarak garis lurus</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah PEAS, dibaca persis dalam pakem kelompok Fondasi AI: Pencarian, Logika, dan Agen: A* memakai heuristik jarak garis lurus. Pembaca dikenalkan pada kosakata pokoknya — PEAS — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di teknik analisis terkait PEAS, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: BFS menjamin jalur terpendek menurut jumlah langkah. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks PEAS.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada PEAS, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang teknik analisis terkait PEAS yang memuat PEAS: diketahui dan ditanyakan ditulis lebih dulu, pakem agen cerdas merasakan lingkungan lalu bertindak diterapkan pada PEAS baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada PEAS diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada PEAS, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam teknik analisis terkait PEAS. Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar PEAS") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, PEAS meletakkan bekal bagi seluruh rangkaian teknik analisis terkait PEAS. Ke depan, hasilnya diteruskan ke "Besaran penentu dan hubungan dasar PEAS", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kecerdasan Artifisial dan Pembelajaran Mesin, pokok ini bertumpu pada pakem pencarian terinformasi memakai heuristik menuju goal dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar PEAS</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan PEAS secara tepat dalam rangkaian teknik analisis terkait PEAS. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok PEAS tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam teknik analisis terkait PEAS</li>
    <li>Pokok hubungan dasar PEAS pada subbab ini</li>
    <li>Kerangka: pencarian terinformasi memakai heuristik menuju goal; kerangka kerja terkait: BFS menjamin jalur terpendek menurut jumlah langkah</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah PEAS, dibaca persis dalam pakem kelompok Fondasi AI: Pencarian, Logika, dan Agen: minimax memilih hasil minimum terbaik bagi penentu langkah. Pembaca dikenalkan pada kosakata pokoknya — PEAS — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di teknik analisis terkait PEAS, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: agen cerdas merasakan lingkungan lalu bertindak. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks PEAS.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada PEAS, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang teknik analisis terkait PEAS yang memuat PEAS: diketahui dan ditanyakan ditulis lebih dulu, pakem A* memakai heuristik jarak garis lurus diterapkan pada PEAS baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada PEAS diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada PEAS, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini teknik analisis terkait PEAS dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pengertian PEAS dan kedudukannya dalam bab ini") dan subbab berikutnya ("Mekanisme PEAS langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian PEAS dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, PEAS kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Mekanisme PEAS langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kecerdasan Artifisial dan Pembelajaran Mesin, pokok ini bertumpu pada pakem pencarian terinformasi memakai heuristik menuju goal dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada PEAS ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (agen cerdas merasakan lingkungan lalu bertindak); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>C. Mekanisme PEAS langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan PEAS secara tepat dalam rangkaian teknik analisis terkait PEAS. Pada akhir subbab, pembaca sanggup membedakan PEAS dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam teknik analisis terkait PEAS.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme PEAS langkah demi langkah dalam teknik analisis terkait PEAS</li>
    <li>Kerangka: minimax memilih hasil minimum terbaik bagi penentu langkah; kerangka kerja terkait: BFS menjamin jalur terpendek menurut jumlah langkah</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti PEAS sebagaimana dirumuskan pakem kelompok Fondasi AI: Pencarian, Logika, dan Agen: pencarian terinformasi memakai heuristik menuju goal. Pembaca dikenalkan pada kosakata pokoknya — PEAS — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di teknik analisis terkait PEAS, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur PEAS diringkas oleh pakem kelompok berikut: A* memakai heuristik jarak garis lurus. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi PEAS pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus PEAS dari awal sampai akhir: rumusan soal, penerapan pakem BFS menjamin jalur terpendek menurut jumlah langkah pada PEAS, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data PEAS yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang PEAS dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam teknik analisis terkait PEAS. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar PEAS") dan subbab berikutnya ("Salah tafsir yang lazim mengenai PEAS") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar PEAS" sebagai bekal masuk; tanpa bekal itu, PEAS kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai PEAS", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kecerdasan Artifisial dan Pembelajaran Mesin ditopang oleh pakem DFS menyelam satu cabang dan tak menjamin terpendek; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil PEAS sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada PEAS rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam teknik analisis terkait PEAS. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem A* memakai heuristik jarak garis lurus, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>D. Salah tafsir yang lazim mengenai PEAS</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan PEAS secara tepat dalam rangkaian teknik analisis terkait PEAS. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai PEAS — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai PEAS dalam teknik analisis terkait PEAS</li>
    <li>Kerangka: DFS menyelam satu cabang dan tak menjamin terpendek; dimensi hitung terkait: A* memakai heuristik jarak garis lurus</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: PEAS dipahami mengikuti pakem kelompok Fondasi AI: Pencarian, Logika, dan Agen — pencarian terinformasi memakai heuristik menuju goal. Pembaca dikenalkan pada kosakata pokoknya — PEAS — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di teknik analisis terkait PEAS, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada PEAS bertumpu pada pakem kelompok ini: DFS menyelam satu cabang dan tak menjamin terpendek. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal PEAS dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi teknik analisis terkait PEAS diambil kasus yang memuat PEAS, lalu PEAS dikerjakan mengikuti pakem agen cerdas merasakan lingkungan lalu bertindak sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data PEAS dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga PEAS harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini teknik analisis terkait PEAS dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Mekanisme PEAS langkah demi langkah") dan subbab berikutnya ("Pertanyaan terbuka terkait PEAS") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme PEAS langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, PEAS kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait PEAS", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kecerdasan Artifisial dan Pembelajaran Mesin, subbab ini menempati simpul yang menghubungkan teknik analisis terkait PEAS dengan pakem BFS menjamin jalur terpendek menurut jumlah langkah; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada PEAS, kekeliruan khas pembaca adalah tertukar antara PEAS dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>E. Pertanyaan terbuka terkait PEAS</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan PEAS secara tepat dalam rangkaian teknik analisis terkait PEAS. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai PEAS — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait PEAS dalam teknik analisis terkait PEAS</li>
    <li>Kerangka: BFS menjamin jalur terpendek menurut jumlah langkah; dimensi hitung terkait: A* memakai heuristik jarak garis lurus</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: PEAS dipahami mengikuti pakem kelompok Fondasi AI: Pencarian, Logika, dan Agen — BFS menjamin jalur terpendek menurut jumlah langkah. Unsur istilah yang menyusunnya (PEAS) diurai lebih dulu, sebab kekeliruan pada teknik analisis terkait PEAS umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada PEAS bertumpu pada pakem kelompok ini: pencarian terinformasi memakai heuristik menuju goal. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal PEAS dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi teknik analisis terkait PEAS diambil kasus yang memuat PEAS, lalu PEAS dikerjakan mengikuti pakem DFS menyelam satu cabang dan tak menjamin terpendek sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data PEAS dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga PEAS harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam teknik analisis terkait PEAS. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai PEAS") dan subbab berikutnya ("Sejarah singkat pemahaman tentang PEAS") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai PEAS" sebagai bekal masuk; tanpa bekal itu, PEAS kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang PEAS", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kecerdasan Artifisial dan Pembelajaran Mesin, subbab ini menempati simpul yang menghubungkan teknik analisis terkait PEAS dengan pakem agen cerdas merasakan lingkungan lalu bertindak; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>F. Sejarah singkat pemahaman tentang PEAS</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan PEAS secara tepat dalam rangkaian teknik analisis terkait PEAS. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok PEAS tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang PEAS dalam teknik analisis terkait PEAS</li>
    <li>Kerangka: agen cerdas merasakan lingkungan lalu bertindak; dimensi hitung terkait: A* memakai heuristik jarak garis lurus</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti PEAS sebagaimana dirumuskan pakem kelompok Fondasi AI: Pencarian, Logika, dan Agen: A* memakai heuristik jarak garis lurus. Unsur istilah yang menyusunnya (PEAS) diurai lebih dulu, sebab kekeliruan pada teknik analisis terkait PEAS umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur PEAS diringkas oleh pakem kelompok berikut: pencarian terinformasi memakai heuristik menuju goal. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi PEAS pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus PEAS dari awal sampai akhir: rumusan soal, penerapan pakem DFS menyelam satu cabang dan tak menjamin terpendek pada PEAS, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data PEAS yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang PEAS dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam teknik analisis terkait PEAS. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait PEAS") dan subbab berikutnya ("Sintesis sementara mengenai PEAS") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait PEAS" sebagai bekal masuk; tanpa bekal itu, PEAS kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai PEAS", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kecerdasan Artifisial dan Pembelajaran Mesin ditopang oleh pakem minimax memilih hasil minimum terbaik bagi penentu langkah; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil PEAS sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>G. Sintesis sementara mengenai PEAS</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan PEAS secara tepat dalam rangkaian teknik analisis terkait PEAS. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok PEAS tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai PEAS dalam teknik analisis terkait PEAS</li>
    <li>Kerangka: minimax memilih hasil minimum terbaik bagi penentu langkah; kerangka kerja terkait: A* memakai heuristik jarak garis lurus</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: PEAS dipahami mengikuti pakem kelompok Fondasi AI: Pencarian, Logika, dan Agen — DFS menyelam satu cabang dan tak menjamin terpendek. Istilah penyusunnya — PEAS — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam teknik analisis terkait PEAS. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada PEAS bertumpu pada pakem kelompok ini: pencarian terinformasi memakai heuristik menuju goal. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal PEAS dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi teknik analisis terkait PEAS diambil kasus yang memuat PEAS, lalu PEAS dikerjakan mengikuti pakem minimax memilih hasil minimum terbaik bagi penentu langkah sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data PEAS dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga PEAS harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini teknik analisis terkait PEAS dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang PEAS") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang PEAS" sebagai bekal masuk; tanpa bekal itu, PEAS kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal teknik analisis terkait PEAS untuk dipakai pada bab berikutnya, "Sintesis dan pertanyaan terbuka: agen AI: Rasional, Persepsi, dan Aksi". Dalam susunan cabang Kecerdasan Artifisial dan Pembelajaran Mesin, subbab ini menempati simpul yang menghubungkan teknik analisis terkait PEAS dengan pakem BFS menjamin jalur terpendek menurut jumlah langkah; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 21: Sintesis dan pertanyaan terbuka: agen AI: Rasional, Persepsi, dan Aksi</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Agen AI: Rasional, Persepsi, dan Aksi" (Bidang Ilmu Komputer, cabang Kecerdasan Artifisial dan Pembelajaran Mesin, kelompok Fondasi AI: Pencarian, Logika, dan Agen). Isi bab bergerak melalui mekanisme sintesis dan pertanyaan terbuka buku ini langkah demi langkah; Bukti, data, dan contoh pendukung sintesis dan pertanyaan terbuka buku ini; Penerapan sintesis dan pertanyaan terbuka buku ini pada kasus nyata; Batas keabsahan dan kegagalan model sintesis dan pertanyaan terbuka buku ini. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan sintesis dan pertanyaan terbuka: agen AI: Rasional, Persepsi, dan Aksi sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Mekanisme sintesis dan pertanyaan terbuka buku ini langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: agen AI: Rasional, Persepsi, dan Aksi. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok sintesis tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme sintesis dalam sintesis dan pertanyaan terbuka: agen AI: Rasional, Persepsi, dan Aksi</li>
    <li>Pokok pertanyaan terbuka buku ini langkah demi langkah pada subbab ini</li>
    <li>Kerangka: DFS menyelam satu cabang dan tak menjamin terpendek; kerangka kerja terkait: A* memakai heuristik jarak garis lurus</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti sintesis dan pertanyaan terbuka buku ini sebagaimana dirumuskan pakem kelompok Fondasi AI: Pencarian, Logika, dan Agen: agen cerdas merasakan lingkungan lalu bertindak. Pembaca dikenalkan pada kosakata pokoknya — sintesis; pertanyaan terbuka buku ini — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di sintesis dan pertanyaan terbuka: agen AI: Rasional, Persepsi, dan Aksi, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur sintesis dan pertanyaan terbuka buku ini diringkas oleh pakem kelompok berikut: BFS menjamin jalur terpendek menurut jumlah langkah. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi sintesis dan pertanyaan terbuka buku ini pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus sintesis dari awal sampai akhir: rumusan soal, penerapan pakem A* memakai heuristik jarak garis lurus pada sintesis dan pertanyaan terbuka buku ini, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data sintesis yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang sintesis dan pertanyaan terbuka buku ini dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini sintesis dan pertanyaan terbuka: agen AI: Rasional, Persepsi, dan Aksi dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, sintesis dan pertanyaan terbuka buku ini meletakkan bekal bagi seluruh rangkaian sintesis dan pertanyaan terbuka: agen AI: Rasional, Persepsi, dan Aksi. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung sintesis dan pertanyaan terbuka buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kecerdasan Artifisial dan Pembelajaran Mesin ditopang oleh pakem minimax memilih hasil minimum terbaik bagi penentu langkah; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil sintesis dan pertanyaan terbuka buku ini sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada sintesis dan pertanyaan terbuka buku ini rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam sintesis dan pertanyaan terbuka: agen AI: Rasional, Persepsi, dan Aksi. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem BFS menjamin jalur terpendek menurut jumlah langkah, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung sintesis dan pertanyaan terbuka buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: agen AI: Rasional, Persepsi, dan Aksi. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai sintesis — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam sintesis dan pertanyaan terbuka: agen AI: Rasional, Persepsi, dan Aksi</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung sintesis pada subbab ini</li>
    <li>Kerangka: A* memakai heuristik jarak garis lurus; kerangka kerja terkait: BFS menjamin jalur terpendek menurut jumlah langkah</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: sintesis dan pertanyaan terbuka buku ini dipahami mengikuti pakem kelompok Fondasi AI: Pencarian, Logika, dan Agen — agen cerdas merasakan lingkungan lalu bertindak. Pembaca dikenalkan pada kosakata pokoknya — sintesis; pertanyaan terbuka buku ini — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di sintesis dan pertanyaan terbuka: agen AI: Rasional, Persepsi, dan Aksi, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada sintesis dan pertanyaan terbuka buku ini bertumpu pada pakem kelompok ini: A* memakai heuristik jarak garis lurus. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal sintesis dan pertanyaan terbuka buku ini dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi sintesis dan pertanyaan terbuka: agen AI: Rasional, Persepsi, dan Aksi diambil kasus yang memuat sintesis, lalu sintesis dan pertanyaan terbuka buku ini dikerjakan mengikuti pakem pencarian terinformasi memakai heuristik menuju goal sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data sintesis dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga sintesis dan pertanyaan terbuka buku ini harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam sintesis dan pertanyaan terbuka: agen AI: Rasional, Persepsi, dan Aksi. Ruang subbab sebelumnya ("Mekanisme sintesis dan pertanyaan terbuka buku ini langkah demi langkah") dan subbab berikutnya ("Penerapan sintesis dan pertanyaan terbuka buku ini pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme sintesis dan pertanyaan terbuka buku ini langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, sintesis dan pertanyaan terbuka buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan sintesis dan pertanyaan terbuka buku ini pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kecerdasan Artifisial dan Pembelajaran Mesin, subbab ini menempati simpul yang menghubungkan sintesis dan pertanyaan terbuka: agen AI: Rasional, Persepsi, dan Aksi dengan pakem DFS menyelam satu cabang dan tak menjamin terpendek; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>C. Penerapan sintesis dan pertanyaan terbuka buku ini pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: agen AI: Rasional, Persepsi, dan Aksi. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai sintesis — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan sintesis dalam sintesis dan pertanyaan terbuka: agen AI: Rasional, Persepsi, dan Aksi</li>
    <li>Pokok pertanyaan terbuka buku ini pada kasus nyata pada subbab ini</li>
    <li>Kerangka: minimax memilih hasil minimum terbaik bagi penentu langkah; kerangka kerja terkait: pencarian terinformasi memakai heuristik menuju goal</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: sintesis dan pertanyaan terbuka buku ini dipahami mengikuti pakem kelompok Fondasi AI: Pencarian, Logika, dan Agen — agen cerdas merasakan lingkungan lalu bertindak. Istilah penyusunnya — sintesis; pertanyaan terbuka buku ini — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam sintesis dan pertanyaan terbuka: agen AI: Rasional, Persepsi, dan Aksi. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada sintesis dan pertanyaan terbuka buku ini bertumpu pada pakem kelompok ini: A* memakai heuristik jarak garis lurus. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal sintesis dan pertanyaan terbuka buku ini dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi sintesis dan pertanyaan terbuka: agen AI: Rasional, Persepsi, dan Aksi diambil kasus yang memuat sintesis, lalu sintesis dan pertanyaan terbuka buku ini dikerjakan mengikuti pakem DFS menyelam satu cabang dan tak menjamin terpendek sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data sintesis dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga sintesis dan pertanyaan terbuka buku ini harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam sintesis dan pertanyaan terbuka: agen AI: Rasional, Persepsi, dan Aksi. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung sintesis dan pertanyaan terbuka buku ini") dan subbab berikutnya ("Batas keabsahan dan kegagalan model sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung sintesis dan pertanyaan terbuka buku ini" sebagai bekal masuk; tanpa bekal itu, sintesis dan pertanyaan terbuka buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model sintesis dan pertanyaan terbuka buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kecerdasan Artifisial dan Pembelajaran Mesin, subbab ini menempati simpul yang menghubungkan sintesis dan pertanyaan terbuka: agen AI: Rasional, Persepsi, dan Aksi dengan pakem pencarian terinformasi memakai heuristik menuju goal; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada sintesis dan pertanyaan terbuka buku ini, kekeliruan khas pembaca adalah tertukar antara sintesis dan pertanyaan terbuka buku ini, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>D. Batas keabsahan dan kegagalan model sintesis dan pertanyaan terbuka buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: agen AI: Rasional, Persepsi, dan Aksi. Pada akhir subbab, pembaca sanggup membedakan sintesis dari pertanyaan terbuka buku ini dan memilih pendekatan yang tepat untuk masing-masing di dalam sintesis dan pertanyaan terbuka: agen AI: Rasional, Persepsi, dan Aksi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam sintesis dan pertanyaan terbuka: agen AI: Rasional, Persepsi, dan Aksi</li>
    <li>Pokok kegagalan model sintesis pada subbab ini</li>
    <li>Pokok pertanyaan terbuka buku ini pada subbab ini</li>
    <li>Kerangka: pencarian terinformasi memakai heuristik menuju goal; kerangka kerja terkait: agen cerdas merasakan lingkungan lalu bertindak</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: sintesis dan pertanyaan terbuka buku ini dipahami mengikuti pakem kelompok Fondasi AI: Pencarian, Logika, dan Agen — agen cerdas merasakan lingkungan lalu bertindak. Pembaca dikenalkan pada kosakata pokoknya — sintesis; pertanyaan terbuka buku ini — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di sintesis dan pertanyaan terbuka: agen AI: Rasional, Persepsi, dan Aksi, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada sintesis dan pertanyaan terbuka buku ini bertumpu pada pakem kelompok ini: BFS menjamin jalur terpendek menurut jumlah langkah. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal sintesis dan pertanyaan terbuka buku ini dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi sintesis dan pertanyaan terbuka: agen AI: Rasional, Persepsi, dan Aksi diambil kasus yang memuat sintesis, lalu sintesis dan pertanyaan terbuka buku ini dikerjakan mengikuti pakem A* memakai heuristik jarak garis lurus sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data sintesis dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga sintesis dan pertanyaan terbuka buku ini harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam sintesis dan pertanyaan terbuka: agen AI: Rasional, Persepsi, dan Aksi. Ruang subbab sebelumnya ("Penerapan sintesis dan pertanyaan terbuka buku ini pada kasus nyata") dan subbab berikutnya ("Salah tafsir yang lazim mengenai sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan sintesis dan pertanyaan terbuka buku ini pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, sintesis dan pertanyaan terbuka buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai sintesis dan pertanyaan terbuka buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kecerdasan Artifisial dan Pembelajaran Mesin, subbab ini menempati simpul yang menghubungkan sintesis dan pertanyaan terbuka: agen AI: Rasional, Persepsi, dan Aksi dengan pakem minimax memilih hasil minimum terbaik bagi penentu langkah; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>E. Salah tafsir yang lazim mengenai sintesis dan pertanyaan terbuka buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: agen AI: Rasional, Persepsi, dan Aksi. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok sintesis tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai sintesis dalam sintesis dan pertanyaan terbuka: agen AI: Rasional, Persepsi, dan Aksi</li>
    <li>Pokok pertanyaan terbuka buku ini pada subbab ini</li>
    <li>Kerangka: BFS menjamin jalur terpendek menurut jumlah langkah; dimensi hitung terkait: minimax memilih hasil minimum terbaik bagi penentu langkah</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti sintesis dan pertanyaan terbuka buku ini sebagaimana dirumuskan pakem kelompok Fondasi AI: Pencarian, Logika, dan Agen: agen cerdas merasakan lingkungan lalu bertindak. Pembaca dikenalkan pada kosakata pokoknya — sintesis; pertanyaan terbuka buku ini — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di sintesis dan pertanyaan terbuka: agen AI: Rasional, Persepsi, dan Aksi, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur sintesis dan pertanyaan terbuka buku ini diringkas oleh pakem kelompok berikut: minimax memilih hasil minimum terbaik bagi penentu langkah. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi sintesis dan pertanyaan terbuka buku ini pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus sintesis dari awal sampai akhir: rumusan soal, penerapan pakem DFS menyelam satu cabang dan tak menjamin terpendek pada sintesis dan pertanyaan terbuka buku ini, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data sintesis yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang sintesis dan pertanyaan terbuka buku ini dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini sintesis dan pertanyaan terbuka: agen AI: Rasional, Persepsi, dan Aksi dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model sintesis dan pertanyaan terbuka buku ini") dan subbab berikutnya ("Pertanyaan terbuka terkait sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model sintesis dan pertanyaan terbuka buku ini" sebagai bekal masuk; tanpa bekal itu, sintesis dan pertanyaan terbuka buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait sintesis dan pertanyaan terbuka buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kecerdasan Artifisial dan Pembelajaran Mesin ditopang oleh pakem pencarian terinformasi memakai heuristik menuju goal; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil sintesis dan pertanyaan terbuka buku ini sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada sintesis dan pertanyaan terbuka buku ini rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam sintesis dan pertanyaan terbuka: agen AI: Rasional, Persepsi, dan Aksi. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem minimax memilih hasil minimum terbaik bagi penentu langkah, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>F. Pertanyaan terbuka terkait sintesis dan pertanyaan terbuka buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: agen AI: Rasional, Persepsi, dan Aksi. Pada akhir subbab, pembaca sanggup membedakan sintesis dari pertanyaan terbuka buku ini dan memilih pendekatan yang tepat untuk masing-masing di dalam sintesis dan pertanyaan terbuka: agen AI: Rasional, Persepsi, dan Aksi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait sintesis dalam sintesis dan pertanyaan terbuka: agen AI: Rasional, Persepsi, dan Aksi</li>
    <li>Pokok pertanyaan terbuka buku ini pada subbab ini</li>
    <li>Kerangka: DFS menyelam satu cabang dan tak menjamin terpendek; dimensi hitung terkait: BFS menjamin jalur terpendek menurut jumlah langkah</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti sintesis dan pertanyaan terbuka buku ini sebagaimana dirumuskan pakem kelompok Fondasi AI: Pencarian, Logika, dan Agen: agen cerdas merasakan lingkungan lalu bertindak. Pembaca dikenalkan pada kosakata pokoknya — sintesis; pertanyaan terbuka buku ini — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di sintesis dan pertanyaan terbuka: agen AI: Rasional, Persepsi, dan Aksi, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur sintesis dan pertanyaan terbuka buku ini diringkas oleh pakem kelompok berikut: DFS menyelam satu cabang dan tak menjamin terpendek. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi sintesis dan pertanyaan terbuka buku ini pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus sintesis dari awal sampai akhir: rumusan soal, penerapan pakem BFS menjamin jalur terpendek menurut jumlah langkah pada sintesis dan pertanyaan terbuka buku ini, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data sintesis yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang sintesis dan pertanyaan terbuka buku ini dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam sintesis dan pertanyaan terbuka: agen AI: Rasional, Persepsi, dan Aksi. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai sintesis dan pertanyaan terbuka buku ini") dan subbab berikutnya ("Sintesis sementara mengenai sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai sintesis dan pertanyaan terbuka buku ini" sebagai bekal masuk; tanpa bekal itu, sintesis dan pertanyaan terbuka buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai sintesis dan pertanyaan terbuka buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kecerdasan Artifisial dan Pembelajaran Mesin ditopang oleh pakem pencarian terinformasi memakai heuristik menuju goal; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil sintesis dan pertanyaan terbuka buku ini sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>G. Sintesis sementara mengenai sintesis dan pertanyaan terbuka buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: agen AI: Rasional, Persepsi, dan Aksi. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok sintesis tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai sintesis dalam sintesis dan pertanyaan terbuka: agen AI: Rasional, Persepsi, dan Aksi</li>
    <li>Pokok pertanyaan terbuka buku ini pada subbab ini</li>
    <li>Kerangka: minimax memilih hasil minimum terbaik bagi penentu langkah; kerangka kerja terkait: A* memakai heuristik jarak garis lurus</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: sintesis dan pertanyaan terbuka buku ini dipahami mengikuti pakem kelompok Fondasi AI: Pencarian, Logika, dan Agen — agen cerdas merasakan lingkungan lalu bertindak. Pembaca dikenalkan pada kosakata pokoknya — sintesis; pertanyaan terbuka buku ini — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di sintesis dan pertanyaan terbuka: agen AI: Rasional, Persepsi, dan Aksi, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada sintesis dan pertanyaan terbuka buku ini bertumpu pada pakem kelompok ini: pencarian terinformasi memakai heuristik menuju goal. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal sintesis dan pertanyaan terbuka buku ini dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi sintesis dan pertanyaan terbuka: agen AI: Rasional, Persepsi, dan Aksi diambil kasus yang memuat sintesis, lalu sintesis dan pertanyaan terbuka buku ini dikerjakan mengikuti pakem minimax memilih hasil minimum terbaik bagi penentu langkah sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data sintesis dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga sintesis dan pertanyaan terbuka buku ini harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam sintesis dan pertanyaan terbuka: agen AI: Rasional, Persepsi, dan Aksi. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait sintesis dan pertanyaan terbuka buku ini" sebagai bekal masuk; tanpa bekal itu, sintesis dan pertanyaan terbuka buku ini kehilangan titik berangkatnya. Sebagai subbab penutup, pokok ini menjadi bekal akhir buku dan jembatan ke buku lain dalam kelompok Fondasi AI: Pencarian, Logika, dan Agen. Dalam susunan cabang Kecerdasan Artifisial dan Pembelajaran Mesin, subbab ini menempati simpul yang menghubungkan sintesis dan pertanyaan terbuka: agen AI: Rasional, Persepsi, dan Aksi dengan pakem A* memakai heuristik jarak garis lurus; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>
