<h1>Character Animation: Walk Cycle dan Facial</h1>

<h2>Daftar Bab Buku 08</h2>

<p><strong>Batas Cakupan:</strong> Karakter animasi (walk/run cycle, idle, facial animation: blendshape, lip sync, squash &amp; stretch); aplikasi (game, film, iklan); aplikasi industri (Blender, Maya). TIDAK membahas rigging dasar (dibahas di Buku 07)</p>

<details>
<summary><h2>Bab 1: Peta dan kedudukan bahasan: character Animation: Walk Cycle dan Facial</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Character Animation: Walk Cycle dan Facial" (Bidang Ilmu Komputer, cabang Grafika, Antarmuka, dan Multimedia, kelompok Animasi 3D). Isi bab bergerak melalui besaran penentu dan hubungan dasar peta dan kedudukan bahasan buku ini; Penerapan peta dan kedudukan bahasan buku ini pada kasus nyata; Batas keabsahan dan kegagalan model peta dan kedudukan bahasan buku ini; Pertanyaan terbuka terkait peta dan kedudukan bahasan buku ini. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan peta dan kedudukan bahasan: character Animation: Walk Cycle dan Facial sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar peta dan kedudukan bahasan buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: character Animation: Walk Cycle dan Facial. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil peta dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam peta dan kedudukan bahasan: character Animation: Walk Cycle dan Facial</li>
    <li>Pokok hubungan dasar peta pada subbab ini</li>
    <li>Pokok kedudukan bahasan buku ini pada subbab ini</li>
    <li>Kerangka: graph editor menyetel kurva interpolasi antar bingkai; kerangka kerja terkait: motion capture merekam gerak aktor nyata</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah peta dan kedudukan bahasan buku ini, dibaca persis dalam pakem kelompok Animasi 3D: dua belas prinsip animasi membuat gerak meyakinkan. Unsur istilah yang menyusunnya (peta; kedudukan bahasan buku ini) diurai lebih dulu, sebab kekeliruan pada peta dan kedudukan bahasan: character Animation: Walk Cycle dan Facial umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: tweening menginterpolasi gerak antar keyframe. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks peta dan kedudukan bahasan buku ini.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada peta dan kedudukan bahasan buku ini, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang peta dan kedudukan bahasan: character Animation: Walk Cycle dan Facial yang memuat peta: diketahui dan ditanyakan ditulis lebih dulu, pakem graph editor menyetel kurva interpolasi antar bingkai diterapkan pada peta dan kedudukan bahasan buku ini baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada peta diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada peta dan kedudukan bahasan buku ini, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini peta dan kedudukan bahasan: character Animation: Walk Cycle dan Facial dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Penerapan peta dan kedudukan bahasan buku ini pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, peta dan kedudukan bahasan buku ini meletakkan bekal bagi seluruh rangkaian peta dan kedudukan bahasan: character Animation: Walk Cycle dan Facial. Ke depan, hasilnya diteruskan ke "Penerapan peta dan kedudukan bahasan buku ini pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Grafika, Antarmuka, dan Multimedia, pokok ini bertumpu pada pakem skinning mengikat mesh ke rig lewat bobot verteks dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada peta dan kedudukan bahasan buku ini ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (tweening menginterpolasi gerak antar keyframe); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>B. Penerapan peta dan kedudukan bahasan buku ini pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: character Animation: Walk Cycle dan Facial. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil peta dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan peta dalam peta dan kedudukan bahasan: character Animation: Walk Cycle dan Facial</li>
    <li>Pokok kedudukan bahasan buku ini pada kasus nyata pada subbab ini</li>
    <li>Kerangka: dua belas prinsip animasi membuat gerak meyakinkan; dimensi hitung terkait: pemetaan UV menentukan letak tekstur pada model</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah peta dan kedudukan bahasan buku ini, dibaca persis dalam pakem kelompok Animasi 3D: skinning mengikat mesh ke rig lewat bobot verteks. Istilah penyusunnya — peta; kedudukan bahasan buku ini — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam peta dan kedudukan bahasan: character Animation: Walk Cycle dan Facial. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: tweening menginterpolasi gerak antar keyframe. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks peta dan kedudukan bahasan buku ini.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada peta dan kedudukan bahasan buku ini, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang peta dan kedudukan bahasan: character Animation: Walk Cycle dan Facial yang memuat peta: diketahui dan ditanyakan ditulis lebih dulu, pakem pemetaan UV menentukan letak tekstur pada model diterapkan pada peta dan kedudukan bahasan buku ini baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada peta diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada peta dan kedudukan bahasan buku ini, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini peta dan kedudukan bahasan: character Animation: Walk Cycle dan Facial dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar peta dan kedudukan bahasan buku ini") dan subbab berikutnya ("Batas keabsahan dan kegagalan model peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar peta dan kedudukan bahasan buku ini" sebagai bekal masuk; tanpa bekal itu, peta dan kedudukan bahasan buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model peta dan kedudukan bahasan buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Grafika, Antarmuka, dan Multimedia, pokok ini bertumpu pada pakem graph editor menyetel kurva interpolasi antar bingkai dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada peta dan kedudukan bahasan buku ini ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (tweening menginterpolasi gerak antar keyframe); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>C. Batas keabsahan dan kegagalan model peta dan kedudukan bahasan buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: character Animation: Walk Cycle dan Facial. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil peta dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam peta dan kedudukan bahasan: character Animation: Walk Cycle dan Facial</li>
    <li>Pokok kegagalan model peta pada subbab ini</li>
    <li>Pokok kedudukan bahasan buku ini pada subbab ini</li>
    <li>Kerangka: skinning mengikat mesh ke rig lewat bobot verteks; dimensi hitung terkait: pemetaan UV menentukan letak tekstur pada model</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah peta dan kedudukan bahasan buku ini, dibaca persis dalam pakem kelompok Animasi 3D: graph editor menyetel kurva interpolasi antar bingkai. Pembaca dikenalkan pada kosakata pokoknya — peta; kedudukan bahasan buku ini — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di peta dan kedudukan bahasan: character Animation: Walk Cycle dan Facial, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: dua belas prinsip animasi membuat gerak meyakinkan. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks peta dan kedudukan bahasan buku ini.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada peta dan kedudukan bahasan buku ini, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang peta dan kedudukan bahasan: character Animation: Walk Cycle dan Facial yang memuat peta: diketahui dan ditanyakan ditulis lebih dulu, pakem skinning mengikat mesh ke rig lewat bobot verteks diterapkan pada peta dan kedudukan bahasan buku ini baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada peta diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada peta dan kedudukan bahasan buku ini, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini peta dan kedudukan bahasan: character Animation: Walk Cycle dan Facial dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Penerapan peta dan kedudukan bahasan buku ini pada kasus nyata") dan subbab berikutnya ("Pertanyaan terbuka terkait peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan peta dan kedudukan bahasan buku ini pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, peta dan kedudukan bahasan buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait peta dan kedudukan bahasan buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Grafika, Antarmuka, dan Multimedia, pokok ini bertumpu pada pakem motion capture merekam gerak aktor nyata dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>D. Pertanyaan terbuka terkait peta dan kedudukan bahasan buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: character Animation: Walk Cycle dan Facial. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil peta dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait peta dalam peta dan kedudukan bahasan: character Animation: Walk Cycle dan Facial</li>
    <li>Pokok kedudukan bahasan buku ini pada subbab ini</li>
    <li>Kerangka: dua belas prinsip animasi membuat gerak meyakinkan; dimensi hitung terkait: skinning mengikat mesh ke rig lewat bobot verteks</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti peta dan kedudukan bahasan buku ini sebagaimana dirumuskan pakem kelompok Animasi 3D: tweening menginterpolasi gerak antar keyframe. Pembaca dikenalkan pada kosakata pokoknya — peta; kedudukan bahasan buku ini — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di peta dan kedudukan bahasan: character Animation: Walk Cycle dan Facial, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur peta dan kedudukan bahasan buku ini diringkas oleh pakem kelompok berikut: graph editor menyetel kurva interpolasi antar bingkai. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi peta dan kedudukan bahasan buku ini pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus peta dari awal sampai akhir: rumusan soal, penerapan pakem dua belas prinsip animasi membuat gerak meyakinkan pada peta dan kedudukan bahasan buku ini, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data peta yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang peta dan kedudukan bahasan buku ini dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam peta dan kedudukan bahasan: character Animation: Walk Cycle dan Facial. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model peta dan kedudukan bahasan buku ini") dan subbab berikutnya ("Sejarah singkat pemahaman tentang peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model peta dan kedudukan bahasan buku ini" sebagai bekal masuk; tanpa bekal itu, peta dan kedudukan bahasan buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang peta dan kedudukan bahasan buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Grafika, Antarmuka, dan Multimedia ditopang oleh pakem skinning mengikat mesh ke rig lewat bobot verteks; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil peta dan kedudukan bahasan buku ini sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>E. Sejarah singkat pemahaman tentang peta dan kedudukan bahasan buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: character Animation: Walk Cycle dan Facial. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil peta dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang peta dalam peta dan kedudukan bahasan: character Animation: Walk Cycle dan Facial</li>
    <li>Pokok kedudukan bahasan buku ini pada subbab ini</li>
    <li>Kerangka: graph editor menyetel kurva interpolasi antar bingkai; kerangka kerja terkait: tweening menginterpolasi gerak antar keyframe</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah peta dan kedudukan bahasan buku ini, dibaca persis dalam pakem kelompok Animasi 3D: dua belas prinsip animasi membuat gerak meyakinkan. Pembaca dikenalkan pada kosakata pokoknya — peta; kedudukan bahasan buku ini — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di peta dan kedudukan bahasan: character Animation: Walk Cycle dan Facial, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: skinning mengikat mesh ke rig lewat bobot verteks. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks peta dan kedudukan bahasan buku ini.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada peta dan kedudukan bahasan buku ini, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang peta dan kedudukan bahasan: character Animation: Walk Cycle dan Facial yang memuat peta: diketahui dan ditanyakan ditulis lebih dulu, pakem pemetaan UV menentukan letak tekstur pada model diterapkan pada peta dan kedudukan bahasan buku ini baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada peta diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada peta dan kedudukan bahasan buku ini, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini peta dan kedudukan bahasan: character Animation: Walk Cycle dan Facial dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait peta dan kedudukan bahasan buku ini") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait peta dan kedudukan bahasan buku ini" sebagai bekal masuk; tanpa bekal itu, peta dan kedudukan bahasan buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan peta dan kedudukan bahasan buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Grafika, Antarmuka, dan Multimedia, pokok ini bertumpu pada pakem tweening menginterpolasi gerak antar keyframe dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>F. Teknik pengukuran yang terkait dengan peta dan kedudukan bahasan buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: character Animation: Walk Cycle dan Facial. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil peta dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan peta dalam peta dan kedudukan bahasan: character Animation: Walk Cycle dan Facial</li>
    <li>Pokok kedudukan bahasan buku ini pada subbab ini</li>
    <li>Kerangka: pemetaan UV menentukan letak tekstur pada model; dimensi hitung terkait: graph editor menyetel kurva interpolasi antar bingkai</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: peta dan kedudukan bahasan buku ini dipahami mengikuti pakem kelompok Animasi 3D — dua belas prinsip animasi membuat gerak meyakinkan. Unsur istilah yang menyusunnya (peta; kedudukan bahasan buku ini) diurai lebih dulu, sebab kekeliruan pada peta dan kedudukan bahasan: character Animation: Walk Cycle dan Facial umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada peta dan kedudukan bahasan buku ini bertumpu pada pakem kelompok ini: graph editor menyetel kurva interpolasi antar bingkai. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal peta dan kedudukan bahasan buku ini dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi peta dan kedudukan bahasan: character Animation: Walk Cycle dan Facial diambil kasus yang memuat peta, lalu peta dan kedudukan bahasan buku ini dikerjakan mengikuti pakem motion capture merekam gerak aktor nyata sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data peta dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga peta dan kedudukan bahasan buku ini harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam peta dan kedudukan bahasan: character Animation: Walk Cycle dan Facial. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang peta dan kedudukan bahasan buku ini") dan subbab berikutnya ("Sintesis sementara mengenai peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang peta dan kedudukan bahasan buku ini" sebagai bekal masuk; tanpa bekal itu, peta dan kedudukan bahasan buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai peta dan kedudukan bahasan buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Grafika, Antarmuka, dan Multimedia, subbab ini menempati simpul yang menghubungkan peta dan kedudukan bahasan: character Animation: Walk Cycle dan Facial dengan pakem pemetaan UV menentukan letak tekstur pada model; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada peta dan kedudukan bahasan buku ini, kekeliruan khas pembaca adalah tertukar antara peta dan kedudukan bahasan buku ini, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>G. Sintesis sementara mengenai peta dan kedudukan bahasan buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: character Animation: Walk Cycle dan Facial. Pada akhir subbab, pembaca sanggup membedakan peta dari kedudukan bahasan buku ini dan memilih pendekatan yang tepat untuk masing-masing di dalam peta dan kedudukan bahasan: character Animation: Walk Cycle dan Facial.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai peta dalam peta dan kedudukan bahasan: character Animation: Walk Cycle dan Facial</li>
    <li>Pokok kedudukan bahasan buku ini pada subbab ini</li>
    <li>Kerangka: dua belas prinsip animasi membuat gerak meyakinkan; kerangka kerja terkait: graph editor menyetel kurva interpolasi antar bingkai</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: peta dan kedudukan bahasan buku ini dipahami mengikuti pakem kelompok Animasi 3D — dua belas prinsip animasi membuat gerak meyakinkan. Unsur istilah yang menyusunnya (peta; kedudukan bahasan buku ini) diurai lebih dulu, sebab kekeliruan pada peta dan kedudukan bahasan: character Animation: Walk Cycle dan Facial umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada peta dan kedudukan bahasan buku ini bertumpu pada pakem kelompok ini: graph editor menyetel kurva interpolasi antar bingkai. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal peta dan kedudukan bahasan buku ini dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi peta dan kedudukan bahasan: character Animation: Walk Cycle dan Facial diambil kasus yang memuat peta, lalu peta dan kedudukan bahasan buku ini dikerjakan mengikuti pakem motion capture merekam gerak aktor nyata sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data peta dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga peta dan kedudukan bahasan buku ini harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam peta dan kedudukan bahasan: character Animation: Walk Cycle dan Facial. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan peta dan kedudukan bahasan buku ini" sebagai bekal masuk; tanpa bekal itu, peta dan kedudukan bahasan buku ini kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal peta dan kedudukan bahasan: character Animation: Walk Cycle dan Facial untuk dipakai pada bab berikutnya, "Pendalaman: aplikasi industri (Blender, Maya)". Dalam susunan cabang Grafika, Antarmuka, dan Multimedia, subbab ini menempati simpul yang menghubungkan peta dan kedudukan bahasan: character Animation: Walk Cycle dan Facial dengan pakem skinning mengikat mesh ke rig lewat bobot verteks; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 2: Pendalaman: aplikasi industri (Blender, Maya)</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Character Animation: Walk Cycle dan Facial" (Bidang Ilmu Komputer, cabang Grafika, Antarmuka, dan Multimedia, kelompok Animasi 3D). Isi bab bergerak melalui besaran penentu dan hubungan dasar aplikasi industri (Blender, Maya); Bukti, data, dan contoh pendukung aplikasi industri (Blender, Maya); Pertanyaan terbuka terkait aplikasi industri (Blender, Maya); Teknik pengukuran yang terkait dengan aplikasi industri (Blender, Maya). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan pendalaman: aplikasi industri (Blender, Maya) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar aplikasi industri (Blender, Maya)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi industri (Blender, Maya) secara tepat dalam rangkaian pendalaman: aplikasi industri (Blender, Maya). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok aplikasi industri (Blender tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam pendalaman: aplikasi industri (Blender, Maya)</li>
    <li>Pokok hubungan dasar aplikasi industri (Blender pada subbab ini</li>
    <li>Pokok maya) pada subbab ini</li>
    <li>Kerangka: graph editor menyetel kurva interpolasi antar bingkai; kerangka kerja terkait: skinning mengikat mesh ke rig lewat bobot verteks</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi industri (Blender, Maya) dipahami mengikuti pakem kelompok Animasi 3D — skinning mengikat mesh ke rig lewat bobot verteks. Unsur istilah yang menyusunnya (aplikasi industri (Blender; maya)) diurai lebih dulu, sebab kekeliruan pada pendalaman: aplikasi industri (Blender, Maya) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi industri (Blender, Maya) bertumpu pada pakem kelompok ini: graph editor menyetel kurva interpolasi antar bingkai. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi industri (Blender, Maya) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi pendalaman: aplikasi industri (Blender, Maya) diambil kasus yang memuat aplikasi industri (Blender, lalu aplikasi industri (Blender, Maya) dikerjakan mengikuti pakem tweening menginterpolasi gerak antar keyframe sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi industri (Blender dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi industri (Blender, Maya) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini pendalaman: aplikasi industri (Blender, Maya) dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung aplikasi industri (Blender, Maya)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, aplikasi industri (Blender, Maya) meletakkan bekal bagi seluruh rangkaian pendalaman: aplikasi industri (Blender, Maya). Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung aplikasi industri (Blender, Maya)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Grafika, Antarmuka, dan Multimedia, subbab ini menempati simpul yang menghubungkan pendalaman: aplikasi industri (Blender, Maya) dengan pakem motion capture merekam gerak aktor nyata; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada aplikasi industri (Blender, Maya), kekeliruan khas pembaca adalah tertukar antara aplikasi industri (Blender dan maya), serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung aplikasi industri (Blender, Maya)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi industri (Blender, Maya) secara tepat dalam rangkaian pendalaman: aplikasi industri (Blender, Maya). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai aplikasi industri (Blender — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam pendalaman: aplikasi industri (Blender, Maya)</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung aplikasi industri (Blender pada subbab ini</li>
    <li>Kerangka: pemetaan UV menentukan letak tekstur pada model; dimensi hitung terkait: tweening menginterpolasi gerak antar keyframe</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aplikasi industri (Blender, Maya) sebagaimana dirumuskan pakem kelompok Animasi 3D: dua belas prinsip animasi membuat gerak meyakinkan. Istilah penyusunnya — aplikasi industri (Blender; maya) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam pendalaman: aplikasi industri (Blender, Maya). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aplikasi industri (Blender, Maya) diringkas oleh pakem kelompok berikut: skinning mengikat mesh ke rig lewat bobot verteks. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aplikasi industri (Blender, Maya) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aplikasi industri (Blender dari awal sampai akhir: rumusan soal, penerapan pakem motion capture merekam gerak aktor nyata pada aplikasi industri (Blender, Maya), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aplikasi industri (Blender yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aplikasi industri (Blender, Maya) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini pendalaman: aplikasi industri (Blender, Maya) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar aplikasi industri (Blender, Maya)") dan subbab berikutnya ("Pertanyaan terbuka terkait aplikasi industri (Blender, Maya)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar aplikasi industri (Blender, Maya)" sebagai bekal masuk; tanpa bekal itu, aplikasi industri (Blender, Maya) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait aplikasi industri (Blender, Maya)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Grafika, Antarmuka, dan Multimedia ditopang oleh pakem tweening menginterpolasi gerak antar keyframe; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aplikasi industri (Blender, Maya) sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>C. Pertanyaan terbuka terkait aplikasi industri (Blender, Maya)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi industri (Blender, Maya) secara tepat dalam rangkaian pendalaman: aplikasi industri (Blender, Maya). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil aplikasi industri (Blender dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait aplikasi industri (Blender dalam pendalaman: aplikasi industri (Blender, Maya)</li>
    <li>Pokok maya) pada subbab ini</li>
    <li>Kerangka: pemetaan UV menentukan letak tekstur pada model; kerangka kerja terkait: skinning mengikat mesh ke rig lewat bobot verteks</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi industri (Blender, Maya), dibaca persis dalam pakem kelompok Animasi 3D: pemetaan UV menentukan letak tekstur pada model. Istilah penyusunnya — aplikasi industri (Blender; maya) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam pendalaman: aplikasi industri (Blender, Maya). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: motion capture merekam gerak aktor nyata. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi industri (Blender, Maya).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi industri (Blender, Maya), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang pendalaman: aplikasi industri (Blender, Maya) yang memuat aplikasi industri (Blender: diketahui dan ditanyakan ditulis lebih dulu, pakem graph editor menyetel kurva interpolasi antar bingkai diterapkan pada aplikasi industri (Blender, Maya) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi industri (Blender diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi industri (Blender, Maya), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pendalaman: aplikasi industri (Blender, Maya). Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung aplikasi industri (Blender, Maya)") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan aplikasi industri (Blender, Maya)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung aplikasi industri (Blender, Maya)" sebagai bekal masuk; tanpa bekal itu, aplikasi industri (Blender, Maya) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan aplikasi industri (Blender, Maya)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Grafika, Antarmuka, dan Multimedia, pokok ini bertumpu pada pakem dua belas prinsip animasi membuat gerak meyakinkan dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>D. Teknik pengukuran yang terkait dengan aplikasi industri (Blender, Maya)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi industri (Blender, Maya) secara tepat dalam rangkaian pendalaman: aplikasi industri (Blender, Maya). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai aplikasi industri (Blender — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan aplikasi industri (Blender dalam pendalaman: aplikasi industri (Blender, Maya)</li>
    <li>Pokok maya) pada subbab ini</li>
    <li>Kerangka: skinning mengikat mesh ke rig lewat bobot verteks; kerangka kerja terkait: tweening menginterpolasi gerak antar keyframe</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi industri (Blender, Maya) dipahami mengikuti pakem kelompok Animasi 3D — motion capture merekam gerak aktor nyata. Unsur istilah yang menyusunnya (aplikasi industri (Blender; maya)) diurai lebih dulu, sebab kekeliruan pada pendalaman: aplikasi industri (Blender, Maya) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi industri (Blender, Maya) bertumpu pada pakem kelompok ini: dua belas prinsip animasi membuat gerak meyakinkan. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi industri (Blender, Maya) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi pendalaman: aplikasi industri (Blender, Maya) diambil kasus yang memuat aplikasi industri (Blender, lalu aplikasi industri (Blender, Maya) dikerjakan mengikuti pakem tweening menginterpolasi gerak antar keyframe sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi industri (Blender dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi industri (Blender, Maya) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pendalaman: aplikasi industri (Blender, Maya). Ruang subbab sebelumnya ("Pertanyaan terbuka terkait aplikasi industri (Blender, Maya)") dan subbab berikutnya ("Sintesis sementara mengenai aplikasi industri (Blender, Maya)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait aplikasi industri (Blender, Maya)" sebagai bekal masuk; tanpa bekal itu, aplikasi industri (Blender, Maya) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai aplikasi industri (Blender, Maya)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Grafika, Antarmuka, dan Multimedia, subbab ini menempati simpul yang menghubungkan pendalaman: aplikasi industri (Blender, Maya) dengan pakem graph editor menyetel kurva interpolasi antar bingkai; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada aplikasi industri (Blender, Maya), kekeliruan khas pembaca adalah tertukar antara aplikasi industri (Blender dan maya), serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>E. Sintesis sementara mengenai aplikasi industri (Blender, Maya)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi industri (Blender, Maya) secara tepat dalam rangkaian pendalaman: aplikasi industri (Blender, Maya). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil aplikasi industri (Blender dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai aplikasi industri (Blender dalam pendalaman: aplikasi industri (Blender, Maya)</li>
    <li>Pokok maya) pada subbab ini</li>
    <li>Kerangka: graph editor menyetel kurva interpolasi antar bingkai; kerangka kerja terkait: dua belas prinsip animasi membuat gerak meyakinkan</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi industri (Blender, Maya) dipahami mengikuti pakem kelompok Animasi 3D — tweening menginterpolasi gerak antar keyframe. Pembaca dikenalkan pada kosakata pokoknya — aplikasi industri (Blender; maya) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di pendalaman: aplikasi industri (Blender, Maya), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi industri (Blender, Maya) bertumpu pada pakem kelompok ini: pemetaan UV menentukan letak tekstur pada model. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi industri (Blender, Maya) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi pendalaman: aplikasi industri (Blender, Maya) diambil kasus yang memuat aplikasi industri (Blender, lalu aplikasi industri (Blender, Maya) dikerjakan mengikuti pakem skinning mengikat mesh ke rig lewat bobot verteks sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi industri (Blender dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi industri (Blender, Maya) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pendalaman: aplikasi industri (Blender, Maya). Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan aplikasi industri (Blender, Maya)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan aplikasi industri (Blender, Maya)" sebagai bekal masuk; tanpa bekal itu, aplikasi industri (Blender, Maya) kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal pendalaman: aplikasi industri (Blender, Maya) untuk dipakai pada bab berikutnya, "Studi kasus: aplikasi industri (Blender, Maya) pada sistem nyata". Dalam susunan cabang Grafika, Antarmuka, dan Multimedia, subbab ini menempati simpul yang menghubungkan pendalaman: aplikasi industri (Blender, Maya) dengan pakem graph editor menyetel kurva interpolasi antar bingkai; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 3: Studi kasus: aplikasi industri (Blender, Maya) pada sistem nyata</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Character Animation: Walk Cycle dan Facial" (Bidang Ilmu Komputer, cabang Grafika, Antarmuka, dan Multimedia, kelompok Animasi 3D). Isi bab bergerak melalui pengertian aplikasi industri (Blender, Maya) dan kedudukannya dalam bab ini; Mekanisme aplikasi industri (Blender, Maya) langkah demi langkah; Salah tafsir yang lazim mengenai aplikasi industri (Blender, Maya); Pertanyaan terbuka terkait aplikasi industri (Blender, Maya). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan studi kasus: aplikasi industri (Blender, Maya) pada sistem nyata sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian aplikasi industri (Blender, Maya) dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi industri (Blender, Maya) secara tepat dalam rangkaian studi kasus: aplikasi industri (Blender, Maya) pada sistem nyata. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil aplikasi industri (Blender dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian aplikasi industri (Blender dalam studi kasus: aplikasi industri (Blender, Maya) pada sistem nyata</li>
    <li>Pokok maya) pada subbab ini</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: dua belas prinsip animasi membuat gerak meyakinkan; kerangka kerja terkait: skinning mengikat mesh ke rig lewat bobot verteks</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi industri (Blender, Maya), dibaca persis dalam pakem kelompok Animasi 3D: motion capture merekam gerak aktor nyata. Pembaca dikenalkan pada kosakata pokoknya — aplikasi industri (Blender; maya) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di studi kasus: aplikasi industri (Blender, Maya) pada sistem nyata, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: pemetaan UV menentukan letak tekstur pada model. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi industri (Blender, Maya).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi industri (Blender, Maya), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang studi kasus: aplikasi industri (Blender, Maya) pada sistem nyata yang memuat aplikasi industri (Blender: diketahui dan ditanyakan ditulis lebih dulu, pakem graph editor menyetel kurva interpolasi antar bingkai diterapkan pada aplikasi industri (Blender, Maya) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi industri (Blender diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi industri (Blender, Maya), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini studi kasus: aplikasi industri (Blender, Maya) pada sistem nyata dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Mekanisme aplikasi industri (Blender, Maya) langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, aplikasi industri (Blender, Maya) meletakkan bekal bagi seluruh rangkaian studi kasus: aplikasi industri (Blender, Maya) pada sistem nyata. Ke depan, hasilnya diteruskan ke "Mekanisme aplikasi industri (Blender, Maya) langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Grafika, Antarmuka, dan Multimedia, pokok ini bertumpu pada pakem dua belas prinsip animasi membuat gerak meyakinkan dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>B. Mekanisme aplikasi industri (Blender, Maya) langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi industri (Blender, Maya) secara tepat dalam rangkaian studi kasus: aplikasi industri (Blender, Maya) pada sistem nyata. Pada akhir subbab, pembaca sanggup membedakan aplikasi industri (Blender dari maya) dan memilih pendekatan yang tepat untuk masing-masing di dalam studi kasus: aplikasi industri (Blender, Maya) pada sistem nyata.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme aplikasi industri (Blender dalam studi kasus: aplikasi industri (Blender, Maya) pada sistem nyata</li>
    <li>Pokok maya) langkah demi langkah pada subbab ini</li>
    <li>Kerangka: skinning mengikat mesh ke rig lewat bobot verteks; kerangka kerja terkait: dua belas prinsip animasi membuat gerak meyakinkan</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi industri (Blender, Maya) dipahami mengikuti pakem kelompok Animasi 3D — motion capture merekam gerak aktor nyata. Unsur istilah yang menyusunnya (aplikasi industri (Blender; maya)) diurai lebih dulu, sebab kekeliruan pada studi kasus: aplikasi industri (Blender, Maya) pada sistem nyata umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi industri (Blender, Maya) bertumpu pada pakem kelompok ini: dua belas prinsip animasi membuat gerak meyakinkan. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi industri (Blender, Maya) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi studi kasus: aplikasi industri (Blender, Maya) pada sistem nyata diambil kasus yang memuat aplikasi industri (Blender, lalu aplikasi industri (Blender, Maya) dikerjakan mengikuti pakem graph editor menyetel kurva interpolasi antar bingkai sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi industri (Blender dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi industri (Blender, Maya) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam studi kasus: aplikasi industri (Blender, Maya) pada sistem nyata. Ruang subbab sebelumnya ("Pengertian aplikasi industri (Blender, Maya) dan kedudukannya dalam bab ini") dan subbab berikutnya ("Salah tafsir yang lazim mengenai aplikasi industri (Blender, Maya)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian aplikasi industri (Blender, Maya) dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, aplikasi industri (Blender, Maya) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai aplikasi industri (Blender, Maya)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Grafika, Antarmuka, dan Multimedia, subbab ini menempati simpul yang menghubungkan studi kasus: aplikasi industri (Blender, Maya) pada sistem nyata dengan pakem tweening menginterpolasi gerak antar keyframe; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada aplikasi industri (Blender, Maya), kekeliruan khas pembaca adalah tertukar antara aplikasi industri (Blender dan maya), serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>C. Salah tafsir yang lazim mengenai aplikasi industri (Blender, Maya)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi industri (Blender, Maya) secara tepat dalam rangkaian studi kasus: aplikasi industri (Blender, Maya) pada sistem nyata. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai aplikasi industri (Blender — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai aplikasi industri (Blender dalam studi kasus: aplikasi industri (Blender, Maya) pada sistem nyata</li>
    <li>Pokok maya) pada subbab ini</li>
    <li>Kerangka: dua belas prinsip animasi membuat gerak meyakinkan; kerangka kerja terkait: skinning mengikat mesh ke rig lewat bobot verteks</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi industri (Blender, Maya) dipahami mengikuti pakem kelompok Animasi 3D — motion capture merekam gerak aktor nyata. Istilah penyusunnya — aplikasi industri (Blender; maya) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam studi kasus: aplikasi industri (Blender, Maya) pada sistem nyata. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi industri (Blender, Maya) bertumpu pada pakem kelompok ini: tweening menginterpolasi gerak antar keyframe. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi industri (Blender, Maya) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi studi kasus: aplikasi industri (Blender, Maya) pada sistem nyata diambil kasus yang memuat aplikasi industri (Blender, lalu aplikasi industri (Blender, Maya) dikerjakan mengikuti pakem pemetaan UV menentukan letak tekstur pada model sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi industri (Blender dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi industri (Blender, Maya) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini studi kasus: aplikasi industri (Blender, Maya) pada sistem nyata dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Mekanisme aplikasi industri (Blender, Maya) langkah demi langkah") dan subbab berikutnya ("Pertanyaan terbuka terkait aplikasi industri (Blender, Maya)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme aplikasi industri (Blender, Maya) langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, aplikasi industri (Blender, Maya) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait aplikasi industri (Blender, Maya)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Grafika, Antarmuka, dan Multimedia, subbab ini menempati simpul yang menghubungkan studi kasus: aplikasi industri (Blender, Maya) pada sistem nyata dengan pakem skinning mengikat mesh ke rig lewat bobot verteks; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada aplikasi industri (Blender, Maya), kekeliruan khas pembaca adalah tertukar antara aplikasi industri (Blender dan maya), serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>D. Pertanyaan terbuka terkait aplikasi industri (Blender, Maya)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi industri (Blender, Maya) secara tepat dalam rangkaian studi kasus: aplikasi industri (Blender, Maya) pada sistem nyata. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai aplikasi industri (Blender — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait aplikasi industri (Blender dalam studi kasus: aplikasi industri (Blender, Maya) pada sistem nyata</li>
    <li>Pokok maya) pada subbab ini</li>
    <li>Kerangka: motion capture merekam gerak aktor nyata; kerangka kerja terkait: tweening menginterpolasi gerak antar keyframe</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi industri (Blender, Maya), dibaca persis dalam pakem kelompok Animasi 3D: motion capture merekam gerak aktor nyata. Pembaca dikenalkan pada kosakata pokoknya — aplikasi industri (Blender; maya) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di studi kasus: aplikasi industri (Blender, Maya) pada sistem nyata, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: skinning mengikat mesh ke rig lewat bobot verteks. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi industri (Blender, Maya).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi industri (Blender, Maya), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang studi kasus: aplikasi industri (Blender, Maya) pada sistem nyata yang memuat aplikasi industri (Blender: diketahui dan ditanyakan ditulis lebih dulu, pakem pemetaan UV menentukan letak tekstur pada model diterapkan pada aplikasi industri (Blender, Maya) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi industri (Blender diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi industri (Blender, Maya), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini studi kasus: aplikasi industri (Blender, Maya) pada sistem nyata dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai aplikasi industri (Blender, Maya)") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan aplikasi industri (Blender, Maya)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai aplikasi industri (Blender, Maya)" sebagai bekal masuk; tanpa bekal itu, aplikasi industri (Blender, Maya) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan aplikasi industri (Blender, Maya)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Grafika, Antarmuka, dan Multimedia, pokok ini bertumpu pada pakem graph editor menyetel kurva interpolasi antar bingkai dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>E. Teknik pengukuran yang terkait dengan aplikasi industri (Blender, Maya)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi industri (Blender, Maya) secara tepat dalam rangkaian studi kasus: aplikasi industri (Blender, Maya) pada sistem nyata. Pada akhir subbab, pembaca sanggup membedakan aplikasi industri (Blender dari maya) dan memilih pendekatan yang tepat untuk masing-masing di dalam studi kasus: aplikasi industri (Blender, Maya) pada sistem nyata.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan aplikasi industri (Blender dalam studi kasus: aplikasi industri (Blender, Maya) pada sistem nyata</li>
    <li>Pokok maya) pada subbab ini</li>
    <li>Kerangka: dua belas prinsip animasi membuat gerak meyakinkan; kerangka kerja terkait: tweening menginterpolasi gerak antar keyframe</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aplikasi industri (Blender, Maya) sebagaimana dirumuskan pakem kelompok Animasi 3D: motion capture merekam gerak aktor nyata. Unsur istilah yang menyusunnya (aplikasi industri (Blender; maya)) diurai lebih dulu, sebab kekeliruan pada studi kasus: aplikasi industri (Blender, Maya) pada sistem nyata umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aplikasi industri (Blender, Maya) diringkas oleh pakem kelompok berikut: pemetaan UV menentukan letak tekstur pada model. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aplikasi industri (Blender, Maya) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aplikasi industri (Blender dari awal sampai akhir: rumusan soal, penerapan pakem tweening menginterpolasi gerak antar keyframe pada aplikasi industri (Blender, Maya), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aplikasi industri (Blender yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aplikasi industri (Blender, Maya) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam studi kasus: aplikasi industri (Blender, Maya) pada sistem nyata. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait aplikasi industri (Blender, Maya)") dan subbab berikutnya ("Sintesis sementara mengenai aplikasi industri (Blender, Maya)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait aplikasi industri (Blender, Maya)" sebagai bekal masuk; tanpa bekal itu, aplikasi industri (Blender, Maya) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai aplikasi industri (Blender, Maya)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Grafika, Antarmuka, dan Multimedia ditopang oleh pakem skinning mengikat mesh ke rig lewat bobot verteks; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aplikasi industri (Blender, Maya) sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada aplikasi industri (Blender, Maya) rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam studi kasus: aplikasi industri (Blender, Maya) pada sistem nyata. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem pemetaan UV menentukan letak tekstur pada model, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>F. Sintesis sementara mengenai aplikasi industri (Blender, Maya)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi industri (Blender, Maya) secara tepat dalam rangkaian studi kasus: aplikasi industri (Blender, Maya) pada sistem nyata. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai aplikasi industri (Blender — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai aplikasi industri (Blender dalam studi kasus: aplikasi industri (Blender, Maya) pada sistem nyata</li>
    <li>Pokok maya) pada subbab ini</li>
    <li>Kerangka: tweening menginterpolasi gerak antar keyframe; kerangka kerja terkait: dua belas prinsip animasi membuat gerak meyakinkan</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi industri (Blender, Maya) dipahami mengikuti pakem kelompok Animasi 3D — motion capture merekam gerak aktor nyata. Istilah penyusunnya — aplikasi industri (Blender; maya) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam studi kasus: aplikasi industri (Blender, Maya) pada sistem nyata. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi industri (Blender, Maya) bertumpu pada pakem kelompok ini: dua belas prinsip animasi membuat gerak meyakinkan. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi industri (Blender, Maya) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi studi kasus: aplikasi industri (Blender, Maya) pada sistem nyata diambil kasus yang memuat aplikasi industri (Blender, lalu aplikasi industri (Blender, Maya) dikerjakan mengikuti pakem skinning mengikat mesh ke rig lewat bobot verteks sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi industri (Blender dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi industri (Blender, Maya) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam studi kasus: aplikasi industri (Blender, Maya) pada sistem nyata. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan aplikasi industri (Blender, Maya)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan aplikasi industri (Blender, Maya)" sebagai bekal masuk; tanpa bekal itu, aplikasi industri (Blender, Maya) kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal studi kasus: aplikasi industri (Blender, Maya) pada sistem nyata untuk dipakai pada bab berikutnya, "Salah tafsir yang lazim tentang karakter animasi (walk/run cycle, idle, facial animation". Dalam susunan cabang Grafika, Antarmuka, dan Multimedia, subbab ini menempati simpul yang menghubungkan studi kasus: aplikasi industri (Blender, Maya) pada sistem nyata dengan pakem pemetaan UV menentukan letak tekstur pada model; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 4: Salah tafsir yang lazim tentang karakter animasi (walk/run cycle, idle, facial animation</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Character Animation: Walk Cycle dan Facial" (Bidang Ilmu Komputer, cabang Grafika, Antarmuka, dan Multimedia, kelompok Animasi 3D). Isi bab bergerak melalui besaran penentu dan hubungan dasar karakter animasi (walk/run cycle, idle, facial animation; Bukti, data, dan contoh pendukung karakter animasi (walk/run cycle, idle, facial animation; Penerapan karakter animasi (walk/run cycle, idle, facial animation pada kasus nyata; Salah tafsir yang lazim mengenai karakter animasi (walk/run cycle, idle, facial animation. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan salah tafsir yang lazim tentang karakter animasi (walk/run cycle, idle, facial animation sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar karakter animasi (walk/run cycle, idle, facial animation</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan karakter animasi (walk/run cycle, idle, facial animation secara tepat dalam rangkaian salah tafsir yang lazim tentang karakter animasi (walk/run cycle, idle, facial animation. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai karakter animasi (walk/run cycle — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam salah tafsir yang lazim tentang karakter animasi (walk/run cycle, idle, facial animation</li>
    <li>Pokok hubungan dasar karakter animasi (walk/run cycle pada subbab ini</li>
    <li>Pokok idle pada subbab ini</li>
    <li>Kerangka: skinning mengikat mesh ke rig lewat bobot verteks; dimensi hitung terkait: pemetaan UV menentukan letak tekstur pada model</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: karakter animasi (walk/run cycle, idle, facial animation dipahami mengikuti pakem kelompok Animasi 3D — dua belas prinsip animasi membuat gerak meyakinkan. Istilah penyusunnya — karakter animasi (walk/run cycle; idle; facial animation — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam salah tafsir yang lazim tentang karakter animasi (walk/run cycle, idle, facial animation. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada karakter animasi (walk/run cycle, idle, facial animation bertumpu pada pakem kelompok ini: graph editor menyetel kurva interpolasi antar bingkai. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal karakter animasi (walk/run cycle, idle, facial animation dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi salah tafsir yang lazim tentang karakter animasi (walk/run cycle, idle, facial animation diambil kasus yang memuat karakter animasi (walk/run cycle, lalu karakter animasi (walk/run cycle, idle, facial animation dikerjakan mengikuti pakem motion capture merekam gerak aktor nyata sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data karakter animasi (walk/run cycle dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga karakter animasi (walk/run cycle, idle, facial animation harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini salah tafsir yang lazim tentang karakter animasi (walk/run cycle, idle, facial animation dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung karakter animasi (walk/run cycle, idle, facial animation") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, karakter animasi (walk/run cycle, idle, facial animation meletakkan bekal bagi seluruh rangkaian salah tafsir yang lazim tentang karakter animasi (walk/run cycle, idle, facial animation. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung karakter animasi (walk/run cycle, idle, facial animation", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Grafika, Antarmuka, dan Multimedia, subbab ini menempati simpul yang menghubungkan salah tafsir yang lazim tentang karakter animasi (walk/run cycle, idle, facial animation dengan pakem pemetaan UV menentukan letak tekstur pada model; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada karakter animasi (walk/run cycle, idle, facial animation, kekeliruan khas pembaca adalah tertukar antara karakter animasi (walk/run cycle dan idle, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung karakter animasi (walk/run cycle, idle, facial animation</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan karakter animasi (walk/run cycle, idle, facial animation secara tepat dalam rangkaian salah tafsir yang lazim tentang karakter animasi (walk/run cycle, idle, facial animation. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil karakter animasi (walk/run cycle dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam salah tafsir yang lazim tentang karakter animasi (walk/run cycle, idle, facial animation</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung karakter animasi (walk/run cycle pada subbab ini</li>
    <li>Kerangka: pemetaan UV menentukan letak tekstur pada model; dimensi hitung terkait: motion capture merekam gerak aktor nyata</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah karakter animasi (walk/run cycle, idle, facial animation, dibaca persis dalam pakem kelompok Animasi 3D: dua belas prinsip animasi membuat gerak meyakinkan. Unsur istilah yang menyusunnya (karakter animasi (walk/run cycle; idle; facial animation) diurai lebih dulu, sebab kekeliruan pada salah tafsir yang lazim tentang karakter animasi (walk/run cycle, idle, facial animation umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: pemetaan UV menentukan letak tekstur pada model. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks karakter animasi (walk/run cycle, idle, facial animation.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada karakter animasi (walk/run cycle, idle, facial animation, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang salah tafsir yang lazim tentang karakter animasi (walk/run cycle, idle, facial animation yang memuat karakter animasi (walk/run cycle: diketahui dan ditanyakan ditulis lebih dulu, pakem tweening menginterpolasi gerak antar keyframe diterapkan pada karakter animasi (walk/run cycle, idle, facial animation baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada karakter animasi (walk/run cycle diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada karakter animasi (walk/run cycle, idle, facial animation, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini salah tafsir yang lazim tentang karakter animasi (walk/run cycle, idle, facial animation dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar karakter animasi (walk/run cycle, idle, facial animation") dan subbab berikutnya ("Penerapan karakter animasi (walk/run cycle, idle, facial animation pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar karakter animasi (walk/run cycle, idle, facial animation" sebagai bekal masuk; tanpa bekal itu, karakter animasi (walk/run cycle, idle, facial animation kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan karakter animasi (walk/run cycle, idle, facial animation pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Grafika, Antarmuka, dan Multimedia, pokok ini bertumpu pada pakem graph editor menyetel kurva interpolasi antar bingkai dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>C. Penerapan karakter animasi (walk/run cycle, idle, facial animation pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan karakter animasi (walk/run cycle, idle, facial animation secara tepat dalam rangkaian salah tafsir yang lazim tentang karakter animasi (walk/run cycle, idle, facial animation. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok karakter animasi (walk/run cycle tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan karakter animasi (walk/run cycle dalam salah tafsir yang lazim tentang karakter animasi (walk/run cycle, idle, facial animation</li>
    <li>Pokok idle pada subbab ini</li>
    <li>Pokok facial animation pada kasus nyata pada subbab ini</li>
    <li>Kerangka: dua belas prinsip animasi membuat gerak meyakinkan; kerangka kerja terkait: skinning mengikat mesh ke rig lewat bobot verteks</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah karakter animasi (walk/run cycle, idle, facial animation, dibaca persis dalam pakem kelompok Animasi 3D: dua belas prinsip animasi membuat gerak meyakinkan. Unsur istilah yang menyusunnya (karakter animasi (walk/run cycle; idle; facial animation) diurai lebih dulu, sebab kekeliruan pada salah tafsir yang lazim tentang karakter animasi (walk/run cycle, idle, facial animation umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: skinning mengikat mesh ke rig lewat bobot verteks. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks karakter animasi (walk/run cycle, idle, facial animation.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada karakter animasi (walk/run cycle, idle, facial animation, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang salah tafsir yang lazim tentang karakter animasi (walk/run cycle, idle, facial animation yang memuat karakter animasi (walk/run cycle: diketahui dan ditanyakan ditulis lebih dulu, pakem motion capture merekam gerak aktor nyata diterapkan pada karakter animasi (walk/run cycle, idle, facial animation baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada karakter animasi (walk/run cycle diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada karakter animasi (walk/run cycle, idle, facial animation, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam salah tafsir yang lazim tentang karakter animasi (walk/run cycle, idle, facial animation. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung karakter animasi (walk/run cycle, idle, facial animation") dan subbab berikutnya ("Salah tafsir yang lazim mengenai karakter animasi (walk/run cycle, idle, facial animation") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung karakter animasi (walk/run cycle, idle, facial animation" sebagai bekal masuk; tanpa bekal itu, karakter animasi (walk/run cycle, idle, facial animation kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai karakter animasi (walk/run cycle, idle, facial animation", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Grafika, Antarmuka, dan Multimedia, pokok ini bertumpu pada pakem pemetaan UV menentukan letak tekstur pada model dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada karakter animasi (walk/run cycle, idle, facial animation ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (skinning mengikat mesh ke rig lewat bobot verteks); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>D. Salah tafsir yang lazim mengenai karakter animasi (walk/run cycle, idle, facial animation</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan karakter animasi (walk/run cycle, idle, facial animation secara tepat dalam rangkaian salah tafsir yang lazim tentang karakter animasi (walk/run cycle, idle, facial animation. Pada akhir subbab, pembaca sanggup membedakan karakter animasi (walk/run cycle dari idle dan memilih pendekatan yang tepat untuk masing-masing di dalam salah tafsir yang lazim tentang karakter animasi (walk/run cycle, idle, facial animation.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai karakter animasi (walk/run cycle dalam salah tafsir yang lazim tentang karakter animasi (walk/run cycle, idle, facial animation</li>
    <li>Pokok idle pada subbab ini</li>
    <li>Pokok facial animation pada subbab ini</li>
    <li>Kerangka: skinning mengikat mesh ke rig lewat bobot verteks; kerangka kerja terkait: dua belas prinsip animasi membuat gerak meyakinkan</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: karakter animasi (walk/run cycle, idle, facial animation dipahami mengikuti pakem kelompok Animasi 3D — dua belas prinsip animasi membuat gerak meyakinkan. Istilah penyusunnya — karakter animasi (walk/run cycle; idle; facial animation — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam salah tafsir yang lazim tentang karakter animasi (walk/run cycle, idle, facial animation. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada karakter animasi (walk/run cycle, idle, facial animation bertumpu pada pakem kelompok ini: pemetaan UV menentukan letak tekstur pada model. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal karakter animasi (walk/run cycle, idle, facial animation dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi salah tafsir yang lazim tentang karakter animasi (walk/run cycle, idle, facial animation diambil kasus yang memuat karakter animasi (walk/run cycle, lalu karakter animasi (walk/run cycle, idle, facial animation dikerjakan mengikuti pakem motion capture merekam gerak aktor nyata sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data karakter animasi (walk/run cycle dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga karakter animasi (walk/run cycle, idle, facial animation harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam salah tafsir yang lazim tentang karakter animasi (walk/run cycle, idle, facial animation. Ruang subbab sebelumnya ("Penerapan karakter animasi (walk/run cycle, idle, facial animation pada kasus nyata") dan subbab berikutnya ("Sejarah singkat pemahaman tentang karakter animasi (walk/run cycle, idle, facial animation") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan karakter animasi (walk/run cycle, idle, facial animation pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, karakter animasi (walk/run cycle, idle, facial animation kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang karakter animasi (walk/run cycle, idle, facial animation", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Grafika, Antarmuka, dan Multimedia, subbab ini menempati simpul yang menghubungkan salah tafsir yang lazim tentang karakter animasi (walk/run cycle, idle, facial animation dengan pakem graph editor menyetel kurva interpolasi antar bingkai; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada karakter animasi (walk/run cycle, idle, facial animation, kekeliruan khas pembaca adalah tertukar antara karakter animasi (walk/run cycle dan idle, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>E. Sejarah singkat pemahaman tentang karakter animasi (walk/run cycle, idle, facial animation</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan karakter animasi (walk/run cycle, idle, facial animation secara tepat dalam rangkaian salah tafsir yang lazim tentang karakter animasi (walk/run cycle, idle, facial animation. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok karakter animasi (walk/run cycle tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang karakter animasi (walk/run cycle dalam salah tafsir yang lazim tentang karakter animasi (walk/run cycle, idle, facial animation</li>
    <li>Pokok idle pada subbab ini</li>
    <li>Pokok facial animation pada subbab ini</li>
    <li>Kerangka: dua belas prinsip animasi membuat gerak meyakinkan; kerangka kerja terkait: tweening menginterpolasi gerak antar keyframe</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: karakter animasi (walk/run cycle, idle, facial animation dipahami mengikuti pakem kelompok Animasi 3D — dua belas prinsip animasi membuat gerak meyakinkan. Istilah penyusunnya — karakter animasi (walk/run cycle; idle; facial animation — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam salah tafsir yang lazim tentang karakter animasi (walk/run cycle, idle, facial animation. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada karakter animasi (walk/run cycle, idle, facial animation bertumpu pada pakem kelompok ini: skinning mengikat mesh ke rig lewat bobot verteks. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal karakter animasi (walk/run cycle, idle, facial animation dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi salah tafsir yang lazim tentang karakter animasi (walk/run cycle, idle, facial animation diambil kasus yang memuat karakter animasi (walk/run cycle, lalu karakter animasi (walk/run cycle, idle, facial animation dikerjakan mengikuti pakem graph editor menyetel kurva interpolasi antar bingkai sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data karakter animasi (walk/run cycle dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga karakter animasi (walk/run cycle, idle, facial animation harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini salah tafsir yang lazim tentang karakter animasi (walk/run cycle, idle, facial animation dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai karakter animasi (walk/run cycle, idle, facial animation") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai karakter animasi (walk/run cycle, idle, facial animation" sebagai bekal masuk; tanpa bekal itu, karakter animasi (walk/run cycle, idle, facial animation kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal salah tafsir yang lazim tentang karakter animasi (walk/run cycle, idle, facial animation untuk dipakai pada bab berikutnya, "Karakter animasi (walk/run cycle, idle, facial animation". Dalam susunan cabang Grafika, Antarmuka, dan Multimedia, subbab ini menempati simpul yang menghubungkan salah tafsir yang lazim tentang karakter animasi (walk/run cycle, idle, facial animation dengan pakem tweening menginterpolasi gerak antar keyframe; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 5: Karakter animasi (walk/run cycle, idle, facial animation</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Character Animation: Walk Cycle dan Facial" (Bidang Ilmu Komputer, cabang Grafika, Antarmuka, dan Multimedia, kelompok Animasi 3D). Isi bab bergerak melalui besaran penentu dan hubungan dasar karakter animasi (walk/run cycle, idle, facial animation; Mekanisme karakter animasi (walk/run cycle, idle, facial animation langkah demi langkah; Penerapan karakter animasi (walk/run cycle, idle, facial animation pada kasus nyata; Sejarah singkat pemahaman tentang karakter animasi (walk/run cycle, idle, facial animation. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan karakter animasi (walk/run cycle, idle, facial animation sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar karakter animasi (walk/run cycle, idle, facial animation</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan karakter animasi (walk/run cycle, idle, facial animation secara tepat dalam rangkaian karakter animasi (walk/run cycle, idle, facial animation. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok karakter animasi (walk/run cycle tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam karakter animasi (walk/run cycle, idle, facial animation</li>
    <li>Pokok hubungan dasar karakter animasi (walk/run cycle pada subbab ini</li>
    <li>Pokok idle pada subbab ini</li>
    <li>Kerangka: tweening menginterpolasi gerak antar keyframe; dimensi hitung terkait: graph editor menyetel kurva interpolasi antar bingkai</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti karakter animasi (walk/run cycle, idle, facial animation sebagaimana dirumuskan pakem kelompok Animasi 3D: dua belas prinsip animasi membuat gerak meyakinkan. Unsur istilah yang menyusunnya (karakter animasi (walk/run cycle; idle; facial animation) diurai lebih dulu, sebab kekeliruan pada karakter animasi (walk/run cycle, idle, facial animation umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur karakter animasi (walk/run cycle, idle, facial animation diringkas oleh pakem kelompok berikut: graph editor menyetel kurva interpolasi antar bingkai. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi karakter animasi (walk/run cycle, idle, facial animation pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus karakter animasi (walk/run cycle dari awal sampai akhir: rumusan soal, penerapan pakem tweening menginterpolasi gerak antar keyframe pada karakter animasi (walk/run cycle, idle, facial animation, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data karakter animasi (walk/run cycle yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang karakter animasi (walk/run cycle, idle, facial animation dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam karakter animasi (walk/run cycle, idle, facial animation. Ruang subbab berikutnya ("Mekanisme karakter animasi (walk/run cycle, idle, facial animation langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, karakter animasi (walk/run cycle, idle, facial animation meletakkan bekal bagi seluruh rangkaian karakter animasi (walk/run cycle, idle, facial animation. Ke depan, hasilnya diteruskan ke "Mekanisme karakter animasi (walk/run cycle, idle, facial animation langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Grafika, Antarmuka, dan Multimedia ditopang oleh pakem pemetaan UV menentukan letak tekstur pada model; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil karakter animasi (walk/run cycle, idle, facial animation sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada karakter animasi (walk/run cycle, idle, facial animation rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam karakter animasi (walk/run cycle, idle, facial animation. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem graph editor menyetel kurva interpolasi antar bingkai, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>B. Mekanisme karakter animasi (walk/run cycle, idle, facial animation langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan karakter animasi (walk/run cycle, idle, facial animation secara tepat dalam rangkaian karakter animasi (walk/run cycle, idle, facial animation. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok karakter animasi (walk/run cycle tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme karakter animasi (walk/run cycle dalam karakter animasi (walk/run cycle, idle, facial animation</li>
    <li>Pokok idle pada subbab ini</li>
    <li>Pokok facial animation langkah demi langkah pada subbab ini</li>
    <li>Kerangka: graph editor menyetel kurva interpolasi antar bingkai; dimensi hitung terkait: pemetaan UV menentukan letak tekstur pada model</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti karakter animasi (walk/run cycle, idle, facial animation sebagaimana dirumuskan pakem kelompok Animasi 3D: dua belas prinsip animasi membuat gerak meyakinkan. Pembaca dikenalkan pada kosakata pokoknya — karakter animasi (walk/run cycle; idle; facial animation — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di karakter animasi (walk/run cycle, idle, facial animation, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur karakter animasi (walk/run cycle, idle, facial animation diringkas oleh pakem kelompok berikut: skinning mengikat mesh ke rig lewat bobot verteks. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi karakter animasi (walk/run cycle, idle, facial animation pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus karakter animasi (walk/run cycle dari awal sampai akhir: rumusan soal, penerapan pakem graph editor menyetel kurva interpolasi antar bingkai pada karakter animasi (walk/run cycle, idle, facial animation, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data karakter animasi (walk/run cycle yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang karakter animasi (walk/run cycle, idle, facial animation dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam karakter animasi (walk/run cycle, idle, facial animation. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar karakter animasi (walk/run cycle, idle, facial animation") dan subbab berikutnya ("Penerapan karakter animasi (walk/run cycle, idle, facial animation pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar karakter animasi (walk/run cycle, idle, facial animation" sebagai bekal masuk; tanpa bekal itu, karakter animasi (walk/run cycle, idle, facial animation kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan karakter animasi (walk/run cycle, idle, facial animation pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Grafika, Antarmuka, dan Multimedia ditopang oleh pakem motion capture merekam gerak aktor nyata; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil karakter animasi (walk/run cycle, idle, facial animation sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada karakter animasi (walk/run cycle, idle, facial animation rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam karakter animasi (walk/run cycle, idle, facial animation. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem skinning mengikat mesh ke rig lewat bobot verteks, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>C. Penerapan karakter animasi (walk/run cycle, idle, facial animation pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan karakter animasi (walk/run cycle, idle, facial animation secara tepat dalam rangkaian karakter animasi (walk/run cycle, idle, facial animation. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil karakter animasi (walk/run cycle dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan karakter animasi (walk/run cycle dalam karakter animasi (walk/run cycle, idle, facial animation</li>
    <li>Pokok idle pada subbab ini</li>
    <li>Pokok facial animation pada kasus nyata pada subbab ini</li>
    <li>Kerangka: skinning mengikat mesh ke rig lewat bobot verteks; dimensi hitung terkait: pemetaan UV menentukan letak tekstur pada model</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah karakter animasi (walk/run cycle, idle, facial animation, dibaca persis dalam pakem kelompok Animasi 3D: dua belas prinsip animasi membuat gerak meyakinkan. Pembaca dikenalkan pada kosakata pokoknya — karakter animasi (walk/run cycle; idle; facial animation — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di karakter animasi (walk/run cycle, idle, facial animation, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: pemetaan UV menentukan letak tekstur pada model. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks karakter animasi (walk/run cycle, idle, facial animation.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada karakter animasi (walk/run cycle, idle, facial animation, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang karakter animasi (walk/run cycle, idle, facial animation yang memuat karakter animasi (walk/run cycle: diketahui dan ditanyakan ditulis lebih dulu, pakem tweening menginterpolasi gerak antar keyframe diterapkan pada karakter animasi (walk/run cycle, idle, facial animation baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada karakter animasi (walk/run cycle diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada karakter animasi (walk/run cycle, idle, facial animation, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam karakter animasi (walk/run cycle, idle, facial animation. Ruang subbab sebelumnya ("Mekanisme karakter animasi (walk/run cycle, idle, facial animation langkah demi langkah") dan subbab berikutnya ("Sejarah singkat pemahaman tentang karakter animasi (walk/run cycle, idle, facial animation") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme karakter animasi (walk/run cycle, idle, facial animation langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, karakter animasi (walk/run cycle, idle, facial animation kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang karakter animasi (walk/run cycle, idle, facial animation", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Grafika, Antarmuka, dan Multimedia, pokok ini bertumpu pada pakem skinning mengikat mesh ke rig lewat bobot verteks dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada karakter animasi (walk/run cycle, idle, facial animation ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (pemetaan UV menentukan letak tekstur pada model); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>D. Sejarah singkat pemahaman tentang karakter animasi (walk/run cycle, idle, facial animation</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan karakter animasi (walk/run cycle, idle, facial animation secara tepat dalam rangkaian karakter animasi (walk/run cycle, idle, facial animation. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok karakter animasi (walk/run cycle tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang karakter animasi (walk/run cycle dalam karakter animasi (walk/run cycle, idle, facial animation</li>
    <li>Pokok idle pada subbab ini</li>
    <li>Pokok facial animation pada subbab ini</li>
    <li>Kerangka: pemetaan UV menentukan letak tekstur pada model; dimensi hitung terkait: motion capture merekam gerak aktor nyata</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti karakter animasi (walk/run cycle, idle, facial animation sebagaimana dirumuskan pakem kelompok Animasi 3D: dua belas prinsip animasi membuat gerak meyakinkan. Pembaca dikenalkan pada kosakata pokoknya — karakter animasi (walk/run cycle; idle; facial animation — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di karakter animasi (walk/run cycle, idle, facial animation, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur karakter animasi (walk/run cycle, idle, facial animation diringkas oleh pakem kelompok berikut: pemetaan UV menentukan letak tekstur pada model. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi karakter animasi (walk/run cycle, idle, facial animation pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus karakter animasi (walk/run cycle dari awal sampai akhir: rumusan soal, penerapan pakem graph editor menyetel kurva interpolasi antar bingkai pada karakter animasi (walk/run cycle, idle, facial animation, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data karakter animasi (walk/run cycle yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang karakter animasi (walk/run cycle, idle, facial animation dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam karakter animasi (walk/run cycle, idle, facial animation. Ruang subbab sebelumnya ("Penerapan karakter animasi (walk/run cycle, idle, facial animation pada kasus nyata") dan subbab berikutnya ("Sintesis sementara mengenai karakter animasi (walk/run cycle, idle, facial animation") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan karakter animasi (walk/run cycle, idle, facial animation pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, karakter animasi (walk/run cycle, idle, facial animation kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai karakter animasi (walk/run cycle, idle, facial animation", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Grafika, Antarmuka, dan Multimedia ditopang oleh pakem motion capture merekam gerak aktor nyata; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil karakter animasi (walk/run cycle, idle, facial animation sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>E. Sintesis sementara mengenai karakter animasi (walk/run cycle, idle, facial animation</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan karakter animasi (walk/run cycle, idle, facial animation secara tepat dalam rangkaian karakter animasi (walk/run cycle, idle, facial animation. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai karakter animasi (walk/run cycle — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai karakter animasi (walk/run cycle dalam karakter animasi (walk/run cycle, idle, facial animation</li>
    <li>Pokok idle pada subbab ini</li>
    <li>Pokok facial animation pada subbab ini</li>
    <li>Kerangka: motion capture merekam gerak aktor nyata; dimensi hitung terkait: graph editor menyetel kurva interpolasi antar bingkai</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti karakter animasi (walk/run cycle, idle, facial animation sebagaimana dirumuskan pakem kelompok Animasi 3D: dua belas prinsip animasi membuat gerak meyakinkan. Pembaca dikenalkan pada kosakata pokoknya — karakter animasi (walk/run cycle; idle; facial animation — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di karakter animasi (walk/run cycle, idle, facial animation, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur karakter animasi (walk/run cycle, idle, facial animation diringkas oleh pakem kelompok berikut: motion capture merekam gerak aktor nyata. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi karakter animasi (walk/run cycle, idle, facial animation pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus karakter animasi (walk/run cycle dari awal sampai akhir: rumusan soal, penerapan pakem tweening menginterpolasi gerak antar keyframe pada karakter animasi (walk/run cycle, idle, facial animation, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data karakter animasi (walk/run cycle yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang karakter animasi (walk/run cycle, idle, facial animation dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini karakter animasi (walk/run cycle, idle, facial animation dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang karakter animasi (walk/run cycle, idle, facial animation") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang karakter animasi (walk/run cycle, idle, facial animation" sebagai bekal masuk; tanpa bekal itu, karakter animasi (walk/run cycle, idle, facial animation kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal karakter animasi (walk/run cycle, idle, facial animation untuk dipakai pada bab berikutnya, "Parameter penentu dan sensitivitasnya pada aplikasi (game, film, iklan)". Kedudukan subbab ini pada cabang Grafika, Antarmuka, dan Multimedia ditopang oleh pakem pemetaan UV menentukan letak tekstur pada model; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil karakter animasi (walk/run cycle, idle, facial animation sebagai bahan mentahnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 6: Parameter penentu dan sensitivitasnya pada aplikasi (game, film, iklan)</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Character Animation: Walk Cycle dan Facial" (Bidang Ilmu Komputer, cabang Grafika, Antarmuka, dan Multimedia, kelompok Animasi 3D). Isi bab bergerak melalui mekanisme aplikasi (game, film, iklan) langkah demi langkah; Bukti, data, dan contoh pendukung aplikasi (game, film, iklan); Penerapan aplikasi (game, film, iklan) pada kasus nyata; Sejarah singkat pemahaman tentang aplikasi (game, film, iklan). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan parameter penentu dan sensitivitasnya pada aplikasi (game, film, iklan) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Mekanisme aplikasi (game, film, iklan) langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (game, film, iklan) secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada aplikasi (game, film, iklan). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai aplikasi (game — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme aplikasi (game dalam parameter penentu dan sensitivitasnya pada aplikasi (game, film, iklan)</li>
    <li>Pokok film pada subbab ini</li>
    <li>Pokok iklan) langkah demi langkah pada subbab ini</li>
    <li>Kerangka: pemetaan UV menentukan letak tekstur pada model; kerangka kerja terkait: skinning mengikat mesh ke rig lewat bobot verteks</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi (game, film, iklan) dipahami mengikuti pakem kelompok Animasi 3D — motion capture merekam gerak aktor nyata. Pembaca dikenalkan pada kosakata pokoknya — aplikasi (game; film; iklan) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di parameter penentu dan sensitivitasnya pada aplikasi (game, film, iklan), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi (game, film, iklan) bertumpu pada pakem kelompok ini: dua belas prinsip animasi membuat gerak meyakinkan. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi (game, film, iklan) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi parameter penentu dan sensitivitasnya pada aplikasi (game, film, iklan) diambil kasus yang memuat aplikasi (game, lalu aplikasi (game, film, iklan) dikerjakan mengikuti pakem graph editor menyetel kurva interpolasi antar bingkai sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi (game dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi (game, film, iklan) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam parameter penentu dan sensitivitasnya pada aplikasi (game, film, iklan). Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung aplikasi (game, film, iklan)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, aplikasi (game, film, iklan) meletakkan bekal bagi seluruh rangkaian parameter penentu dan sensitivitasnya pada aplikasi (game, film, iklan). Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung aplikasi (game, film, iklan)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Grafika, Antarmuka, dan Multimedia, subbab ini menempati simpul yang menghubungkan parameter penentu dan sensitivitasnya pada aplikasi (game, film, iklan) dengan pakem pemetaan UV menentukan letak tekstur pada model; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada aplikasi (game, film, iklan), kekeliruan khas pembaca adalah tertukar antara aplikasi (game dan film, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung aplikasi (game, film, iklan)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (game, film, iklan) secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada aplikasi (game, film, iklan). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok aplikasi (game tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam parameter penentu dan sensitivitasnya pada aplikasi (game, film, iklan)</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung aplikasi (game pada subbab ini</li>
    <li>Kerangka: pemetaan UV menentukan letak tekstur pada model; dimensi hitung terkait: graph editor menyetel kurva interpolasi antar bingkai</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi (game, film, iklan) dipahami mengikuti pakem kelompok Animasi 3D — tweening menginterpolasi gerak antar keyframe. Unsur istilah yang menyusunnya (aplikasi (game; film; iklan)) diurai lebih dulu, sebab kekeliruan pada parameter penentu dan sensitivitasnya pada aplikasi (game, film, iklan) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi (game, film, iklan) bertumpu pada pakem kelompok ini: graph editor menyetel kurva interpolasi antar bingkai. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi (game, film, iklan) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi parameter penentu dan sensitivitasnya pada aplikasi (game, film, iklan) diambil kasus yang memuat aplikasi (game, lalu aplikasi (game, film, iklan) dikerjakan mengikuti pakem skinning mengikat mesh ke rig lewat bobot verteks sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi (game dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi (game, film, iklan) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam parameter penentu dan sensitivitasnya pada aplikasi (game, film, iklan). Ruang subbab sebelumnya ("Mekanisme aplikasi (game, film, iklan) langkah demi langkah") dan subbab berikutnya ("Penerapan aplikasi (game, film, iklan) pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme aplikasi (game, film, iklan) langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, aplikasi (game, film, iklan) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan aplikasi (game, film, iklan) pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Grafika, Antarmuka, dan Multimedia, subbab ini menempati simpul yang menghubungkan parameter penentu dan sensitivitasnya pada aplikasi (game, film, iklan) dengan pakem motion capture merekam gerak aktor nyata; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>C. Penerapan aplikasi (game, film, iklan) pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (game, film, iklan) secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada aplikasi (game, film, iklan). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil aplikasi (game dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan aplikasi (game dalam parameter penentu dan sensitivitasnya pada aplikasi (game, film, iklan)</li>
    <li>Pokok film pada subbab ini</li>
    <li>Pokok iklan) pada kasus nyata pada subbab ini</li>
    <li>Kerangka: motion capture merekam gerak aktor nyata; dimensi hitung terkait: dua belas prinsip animasi membuat gerak meyakinkan</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi (game, film, iklan), dibaca persis dalam pakem kelompok Animasi 3D: graph editor menyetel kurva interpolasi antar bingkai. Unsur istilah yang menyusunnya (aplikasi (game; film; iklan)) diurai lebih dulu, sebab kekeliruan pada parameter penentu dan sensitivitasnya pada aplikasi (game, film, iklan) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: pemetaan UV menentukan letak tekstur pada model. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi (game, film, iklan).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi (game, film, iklan), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang parameter penentu dan sensitivitasnya pada aplikasi (game, film, iklan) yang memuat aplikasi (game: diketahui dan ditanyakan ditulis lebih dulu, pakem motion capture merekam gerak aktor nyata diterapkan pada aplikasi (game, film, iklan) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi (game diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi (game, film, iklan), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam parameter penentu dan sensitivitasnya pada aplikasi (game, film, iklan). Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung aplikasi (game, film, iklan)") dan subbab berikutnya ("Sejarah singkat pemahaman tentang aplikasi (game, film, iklan)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung aplikasi (game, film, iklan)" sebagai bekal masuk; tanpa bekal itu, aplikasi (game, film, iklan) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang aplikasi (game, film, iklan)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Grafika, Antarmuka, dan Multimedia, pokok ini bertumpu pada pakem tweening menginterpolasi gerak antar keyframe dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada aplikasi (game, film, iklan) ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (pemetaan UV menentukan letak tekstur pada model); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>D. Sejarah singkat pemahaman tentang aplikasi (game, film, iklan)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (game, film, iklan) secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada aplikasi (game, film, iklan). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil aplikasi (game dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang aplikasi (game dalam parameter penentu dan sensitivitasnya pada aplikasi (game, film, iklan)</li>
    <li>Pokok film pada subbab ini</li>
    <li>Pokok iklan) pada subbab ini</li>
    <li>Kerangka: dua belas prinsip animasi membuat gerak meyakinkan; dimensi hitung terkait: skinning mengikat mesh ke rig lewat bobot verteks</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi (game, film, iklan) dipahami mengikuti pakem kelompok Animasi 3D — motion capture merekam gerak aktor nyata. Unsur istilah yang menyusunnya (aplikasi (game; film; iklan)) diurai lebih dulu, sebab kekeliruan pada parameter penentu dan sensitivitasnya pada aplikasi (game, film, iklan) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi (game, film, iklan) bertumpu pada pakem kelompok ini: pemetaan UV menentukan letak tekstur pada model. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi (game, film, iklan) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi parameter penentu dan sensitivitasnya pada aplikasi (game, film, iklan) diambil kasus yang memuat aplikasi (game, lalu aplikasi (game, film, iklan) dikerjakan mengikuti pakem dua belas prinsip animasi membuat gerak meyakinkan sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi (game dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi (game, film, iklan) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam parameter penentu dan sensitivitasnya pada aplikasi (game, film, iklan). Ruang subbab sebelumnya ("Penerapan aplikasi (game, film, iklan) pada kasus nyata") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan aplikasi (game, film, iklan)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan aplikasi (game, film, iklan) pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, aplikasi (game, film, iklan) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan aplikasi (game, film, iklan)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Grafika, Antarmuka, dan Multimedia, subbab ini menempati simpul yang menghubungkan parameter penentu dan sensitivitasnya pada aplikasi (game, film, iklan) dengan pakem graph editor menyetel kurva interpolasi antar bingkai; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>E. Teknik pengukuran yang terkait dengan aplikasi (game, film, iklan)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (game, film, iklan) secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada aplikasi (game, film, iklan). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil aplikasi (game dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan aplikasi (game dalam parameter penentu dan sensitivitasnya pada aplikasi (game, film, iklan)</li>
    <li>Pokok film pada subbab ini</li>
    <li>Pokok iklan) pada subbab ini</li>
    <li>Kerangka: motion capture merekam gerak aktor nyata; dimensi hitung terkait: dua belas prinsip animasi membuat gerak meyakinkan</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aplikasi (game, film, iklan) sebagaimana dirumuskan pakem kelompok Animasi 3D: dua belas prinsip animasi membuat gerak meyakinkan. Pembaca dikenalkan pada kosakata pokoknya — aplikasi (game; film; iklan) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di parameter penentu dan sensitivitasnya pada aplikasi (game, film, iklan), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aplikasi (game, film, iklan) diringkas oleh pakem kelompok berikut: pemetaan UV menentukan letak tekstur pada model. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aplikasi (game, film, iklan) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aplikasi (game dari awal sampai akhir: rumusan soal, penerapan pakem tweening menginterpolasi gerak antar keyframe pada aplikasi (game, film, iklan), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aplikasi (game yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aplikasi (game, film, iklan) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini parameter penentu dan sensitivitasnya pada aplikasi (game, film, iklan) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang aplikasi (game, film, iklan)") dan subbab berikutnya ("Sintesis sementara mengenai aplikasi (game, film, iklan)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang aplikasi (game, film, iklan)" sebagai bekal masuk; tanpa bekal itu, aplikasi (game, film, iklan) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai aplikasi (game, film, iklan)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Grafika, Antarmuka, dan Multimedia ditopang oleh pakem motion capture merekam gerak aktor nyata; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aplikasi (game, film, iklan) sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada aplikasi (game, film, iklan) rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam parameter penentu dan sensitivitasnya pada aplikasi (game, film, iklan). Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem pemetaan UV menentukan letak tekstur pada model, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>F. Sintesis sementara mengenai aplikasi (game, film, iklan)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (game, film, iklan) secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada aplikasi (game, film, iklan). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil aplikasi (game dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai aplikasi (game dalam parameter penentu dan sensitivitasnya pada aplikasi (game, film, iklan)</li>
    <li>Pokok film pada subbab ini</li>
    <li>Pokok iklan) pada subbab ini</li>
    <li>Kerangka: graph editor menyetel kurva interpolasi antar bingkai; dimensi hitung terkait: dua belas prinsip animasi membuat gerak meyakinkan</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aplikasi (game, film, iklan) sebagaimana dirumuskan pakem kelompok Animasi 3D: motion capture merekam gerak aktor nyata. Unsur istilah yang menyusunnya (aplikasi (game; film; iklan)) diurai lebih dulu, sebab kekeliruan pada parameter penentu dan sensitivitasnya pada aplikasi (game, film, iklan) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aplikasi (game, film, iklan) diringkas oleh pakem kelompok berikut: skinning mengikat mesh ke rig lewat bobot verteks. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aplikasi (game, film, iklan) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aplikasi (game dari awal sampai akhir: rumusan soal, penerapan pakem dua belas prinsip animasi membuat gerak meyakinkan pada aplikasi (game, film, iklan), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aplikasi (game yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aplikasi (game, film, iklan) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam parameter penentu dan sensitivitasnya pada aplikasi (game, film, iklan). Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan aplikasi (game, film, iklan)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan aplikasi (game, film, iklan)" sebagai bekal masuk; tanpa bekal itu, aplikasi (game, film, iklan) kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal parameter penentu dan sensitivitasnya pada aplikasi (game, film, iklan) untuk dipakai pada bab berikutnya, "Pendalaman: aplikasi (game, film, iklan)". Kedudukan subbab ini pada cabang Grafika, Antarmuka, dan Multimedia ditopang oleh pakem pemetaan UV menentukan letak tekstur pada model; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aplikasi (game, film, iklan) sebagai bahan mentahnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 7: Pendalaman: aplikasi (game, film, iklan)</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Character Animation: Walk Cycle dan Facial" (Bidang Ilmu Komputer, cabang Grafika, Antarmuka, dan Multimedia, kelompok Animasi 3D). Isi bab bergerak melalui mekanisme aplikasi (game, film, iklan) langkah demi langkah; Penerapan aplikasi (game, film, iklan) pada kasus nyata; Sejarah singkat pemahaman tentang aplikasi (game, film, iklan); Teknik pengukuran yang terkait dengan aplikasi (game, film, iklan). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan pendalaman: aplikasi (game, film, iklan) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Mekanisme aplikasi (game, film, iklan) langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (game, film, iklan) secara tepat dalam rangkaian pendalaman: aplikasi (game, film, iklan). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil aplikasi (game dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme aplikasi (game dalam pendalaman: aplikasi (game, film, iklan)</li>
    <li>Pokok film pada subbab ini</li>
    <li>Pokok iklan) langkah demi langkah pada subbab ini</li>
    <li>Kerangka: graph editor menyetel kurva interpolasi antar bingkai; kerangka kerja terkait: skinning mengikat mesh ke rig lewat bobot verteks</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi (game, film, iklan) dipahami mengikuti pakem kelompok Animasi 3D — pemetaan UV menentukan letak tekstur pada model. Pembaca dikenalkan pada kosakata pokoknya — aplikasi (game; film; iklan) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di pendalaman: aplikasi (game, film, iklan), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi (game, film, iklan) bertumpu pada pakem kelompok ini: skinning mengikat mesh ke rig lewat bobot verteks. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi (game, film, iklan) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi pendalaman: aplikasi (game, film, iklan) diambil kasus yang memuat aplikasi (game, lalu aplikasi (game, film, iklan) dikerjakan mengikuti pakem tweening menginterpolasi gerak antar keyframe sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi (game dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi (game, film, iklan) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pendalaman: aplikasi (game, film, iklan). Ruang subbab berikutnya ("Penerapan aplikasi (game, film, iklan) pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, aplikasi (game, film, iklan) meletakkan bekal bagi seluruh rangkaian pendalaman: aplikasi (game, film, iklan). Ke depan, hasilnya diteruskan ke "Penerapan aplikasi (game, film, iklan) pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Grafika, Antarmuka, dan Multimedia, subbab ini menempati simpul yang menghubungkan pendalaman: aplikasi (game, film, iklan) dengan pakem graph editor menyetel kurva interpolasi antar bingkai; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada aplikasi (game, film, iklan), kekeliruan khas pembaca adalah tertukar antara aplikasi (game dan film, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>B. Penerapan aplikasi (game, film, iklan) pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (game, film, iklan) secara tepat dalam rangkaian pendalaman: aplikasi (game, film, iklan). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok aplikasi (game tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan aplikasi (game dalam pendalaman: aplikasi (game, film, iklan)</li>
    <li>Pokok film pada subbab ini</li>
    <li>Pokok iklan) pada kasus nyata pada subbab ini</li>
    <li>Kerangka: dua belas prinsip animasi membuat gerak meyakinkan; dimensi hitung terkait: graph editor menyetel kurva interpolasi antar bingkai</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aplikasi (game, film, iklan) sebagaimana dirumuskan pakem kelompok Animasi 3D: dua belas prinsip animasi membuat gerak meyakinkan. Istilah penyusunnya — aplikasi (game; film; iklan) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam pendalaman: aplikasi (game, film, iklan). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aplikasi (game, film, iklan) diringkas oleh pakem kelompok berikut: tweening menginterpolasi gerak antar keyframe. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aplikasi (game, film, iklan) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aplikasi (game dari awal sampai akhir: rumusan soal, penerapan pakem graph editor menyetel kurva interpolasi antar bingkai pada aplikasi (game, film, iklan), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aplikasi (game yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aplikasi (game, film, iklan) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini pendalaman: aplikasi (game, film, iklan) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Mekanisme aplikasi (game, film, iklan) langkah demi langkah") dan subbab berikutnya ("Sejarah singkat pemahaman tentang aplikasi (game, film, iklan)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme aplikasi (game, film, iklan) langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, aplikasi (game, film, iklan) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang aplikasi (game, film, iklan)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Grafika, Antarmuka, dan Multimedia ditopang oleh pakem motion capture merekam gerak aktor nyata; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aplikasi (game, film, iklan) sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada aplikasi (game, film, iklan) rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam pendalaman: aplikasi (game, film, iklan). Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem tweening menginterpolasi gerak antar keyframe, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>C. Sejarah singkat pemahaman tentang aplikasi (game, film, iklan)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (game, film, iklan) secara tepat dalam rangkaian pendalaman: aplikasi (game, film, iklan). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai aplikasi (game — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang aplikasi (game dalam pendalaman: aplikasi (game, film, iklan)</li>
    <li>Pokok film pada subbab ini</li>
    <li>Pokok iklan) pada subbab ini</li>
    <li>Kerangka: motion capture merekam gerak aktor nyata; dimensi hitung terkait: tweening menginterpolasi gerak antar keyframe</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi (game, film, iklan) dipahami mengikuti pakem kelompok Animasi 3D — graph editor menyetel kurva interpolasi antar bingkai. Unsur istilah yang menyusunnya (aplikasi (game; film; iklan)) diurai lebih dulu, sebab kekeliruan pada pendalaman: aplikasi (game, film, iklan) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi (game, film, iklan) bertumpu pada pakem kelompok ini: dua belas prinsip animasi membuat gerak meyakinkan. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi (game, film, iklan) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi pendalaman: aplikasi (game, film, iklan) diambil kasus yang memuat aplikasi (game, lalu aplikasi (game, film, iklan) dikerjakan mengikuti pakem tweening menginterpolasi gerak antar keyframe sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi (game dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi (game, film, iklan) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pendalaman: aplikasi (game, film, iklan). Ruang subbab sebelumnya ("Penerapan aplikasi (game, film, iklan) pada kasus nyata") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan aplikasi (game, film, iklan)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan aplikasi (game, film, iklan) pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, aplikasi (game, film, iklan) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan aplikasi (game, film, iklan)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Grafika, Antarmuka, dan Multimedia, subbab ini menempati simpul yang menghubungkan pendalaman: aplikasi (game, film, iklan) dengan pakem motion capture merekam gerak aktor nyata; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>D. Teknik pengukuran yang terkait dengan aplikasi (game, film, iklan)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (game, film, iklan) secara tepat dalam rangkaian pendalaman: aplikasi (game, film, iklan). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil aplikasi (game dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan aplikasi (game dalam pendalaman: aplikasi (game, film, iklan)</li>
    <li>Pokok film pada subbab ini</li>
    <li>Pokok iklan) pada subbab ini</li>
    <li>Kerangka: graph editor menyetel kurva interpolasi antar bingkai; dimensi hitung terkait: dua belas prinsip animasi membuat gerak meyakinkan</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi (game, film, iklan), dibaca persis dalam pakem kelompok Animasi 3D: graph editor menyetel kurva interpolasi antar bingkai. Unsur istilah yang menyusunnya (aplikasi (game; film; iklan)) diurai lebih dulu, sebab kekeliruan pada pendalaman: aplikasi (game, film, iklan) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: tweening menginterpolasi gerak antar keyframe. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi (game, film, iklan).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi (game, film, iklan), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang pendalaman: aplikasi (game, film, iklan) yang memuat aplikasi (game: diketahui dan ditanyakan ditulis lebih dulu, pakem dua belas prinsip animasi membuat gerak meyakinkan diterapkan pada aplikasi (game, film, iklan) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi (game diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi (game, film, iklan), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini pendalaman: aplikasi (game, film, iklan) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang aplikasi (game, film, iklan)") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam aplikasi (game, film, iklan)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang aplikasi (game, film, iklan)" sebagai bekal masuk; tanpa bekal itu, aplikasi (game, film, iklan) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam aplikasi (game, film, iklan)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Grafika, Antarmuka, dan Multimedia, pokok ini bertumpu pada pakem skinning mengikat mesh ke rig lewat bobot verteks dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada aplikasi (game, film, iklan) ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (tweening menginterpolasi gerak antar keyframe); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>E. Perbandingan dengan pendekatan lain dalam aplikasi (game, film, iklan)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (game, film, iklan) secara tepat dalam rangkaian pendalaman: aplikasi (game, film, iklan). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil aplikasi (game dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam aplikasi (game dalam pendalaman: aplikasi (game, film, iklan)</li>
    <li>Pokok film pada subbab ini</li>
    <li>Pokok iklan) pada subbab ini</li>
    <li>Kerangka: tweening menginterpolasi gerak antar keyframe; dimensi hitung terkait: dua belas prinsip animasi membuat gerak meyakinkan</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aplikasi (game, film, iklan) sebagaimana dirumuskan pakem kelompok Animasi 3D: motion capture merekam gerak aktor nyata. Pembaca dikenalkan pada kosakata pokoknya — aplikasi (game; film; iklan) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di pendalaman: aplikasi (game, film, iklan), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aplikasi (game, film, iklan) diringkas oleh pakem kelompok berikut: graph editor menyetel kurva interpolasi antar bingkai. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aplikasi (game, film, iklan) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aplikasi (game dari awal sampai akhir: rumusan soal, penerapan pakem dua belas prinsip animasi membuat gerak meyakinkan pada aplikasi (game, film, iklan), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aplikasi (game yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aplikasi (game, film, iklan) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pendalaman: aplikasi (game, film, iklan). Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan aplikasi (game, film, iklan)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan aplikasi (game, film, iklan)" sebagai bekal masuk; tanpa bekal itu, aplikasi (game, film, iklan) kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal pendalaman: aplikasi (game, film, iklan) untuk dipakai pada bab berikutnya, "Sejarah perkembangan pemahaman tentang karakter animasi (walk/run cycle, idle, facial animation". Kedudukan subbab ini pada cabang Grafika, Antarmuka, dan Multimedia ditopang oleh pakem pemetaan UV menentukan letak tekstur pada model; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aplikasi (game, film, iklan) sebagai bahan mentahnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 8: Sejarah perkembangan pemahaman tentang karakter animasi (walk/run cycle, idle, facial animation</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Character Animation: Walk Cycle dan Facial" (Bidang Ilmu Komputer, cabang Grafika, Antarmuka, dan Multimedia, kelompok Animasi 3D). Isi bab bergerak melalui besaran penentu dan hubungan dasar karakter animasi (walk/run cycle, idle, facial animation; Mekanisme karakter animasi (walk/run cycle, idle, facial animation langkah demi langkah; Bukti, data, dan contoh pendukung karakter animasi (walk/run cycle, idle, facial animation; Batas keabsahan dan kegagalan model karakter animasi (walk/run cycle, idle, facial animation. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan sejarah perkembangan pemahaman tentang karakter animasi (walk/run cycle, idle, facial animation sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar karakter animasi (walk/run cycle, idle, facial animation</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan karakter animasi (walk/run cycle, idle, facial animation secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang karakter animasi (walk/run cycle, idle, facial animation. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil karakter animasi (walk/run cycle dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam sejarah perkembangan pemahaman tentang karakter animasi (walk/run cycle, idle, facial animation</li>
    <li>Pokok hubungan dasar karakter animasi (walk/run cycle pada subbab ini</li>
    <li>Pokok idle pada subbab ini</li>
    <li>Kerangka: tweening menginterpolasi gerak antar keyframe; dimensi hitung terkait: dua belas prinsip animasi membuat gerak meyakinkan</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah karakter animasi (walk/run cycle, idle, facial animation, dibaca persis dalam pakem kelompok Animasi 3D: dua belas prinsip animasi membuat gerak meyakinkan. Istilah penyusunnya — karakter animasi (walk/run cycle; idle; facial animation — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam sejarah perkembangan pemahaman tentang karakter animasi (walk/run cycle, idle, facial animation. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: skinning mengikat mesh ke rig lewat bobot verteks. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks karakter animasi (walk/run cycle, idle, facial animation.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada karakter animasi (walk/run cycle, idle, facial animation, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang sejarah perkembangan pemahaman tentang karakter animasi (walk/run cycle, idle, facial animation yang memuat karakter animasi (walk/run cycle: diketahui dan ditanyakan ditulis lebih dulu, pakem tweening menginterpolasi gerak antar keyframe diterapkan pada karakter animasi (walk/run cycle, idle, facial animation baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada karakter animasi (walk/run cycle diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada karakter animasi (walk/run cycle, idle, facial animation, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam sejarah perkembangan pemahaman tentang karakter animasi (walk/run cycle, idle, facial animation. Ruang subbab berikutnya ("Mekanisme karakter animasi (walk/run cycle, idle, facial animation langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, karakter animasi (walk/run cycle, idle, facial animation meletakkan bekal bagi seluruh rangkaian sejarah perkembangan pemahaman tentang karakter animasi (walk/run cycle, idle, facial animation. Ke depan, hasilnya diteruskan ke "Mekanisme karakter animasi (walk/run cycle, idle, facial animation langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Grafika, Antarmuka, dan Multimedia, pokok ini bertumpu pada pakem pemetaan UV menentukan letak tekstur pada model dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada karakter animasi (walk/run cycle, idle, facial animation ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (skinning mengikat mesh ke rig lewat bobot verteks); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>B. Mekanisme karakter animasi (walk/run cycle, idle, facial animation langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan karakter animasi (walk/run cycle, idle, facial animation secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang karakter animasi (walk/run cycle, idle, facial animation. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok karakter animasi (walk/run cycle tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme karakter animasi (walk/run cycle dalam sejarah perkembangan pemahaman tentang karakter animasi (walk/run cycle, idle, facial animation</li>
    <li>Pokok idle pada subbab ini</li>
    <li>Pokok facial animation langkah demi langkah pada subbab ini</li>
    <li>Kerangka: skinning mengikat mesh ke rig lewat bobot verteks; kerangka kerja terkait: dua belas prinsip animasi membuat gerak meyakinkan</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti karakter animasi (walk/run cycle, idle, facial animation sebagaimana dirumuskan pakem kelompok Animasi 3D: dua belas prinsip animasi membuat gerak meyakinkan. Unsur istilah yang menyusunnya (karakter animasi (walk/run cycle; idle; facial animation) diurai lebih dulu, sebab kekeliruan pada sejarah perkembangan pemahaman tentang karakter animasi (walk/run cycle, idle, facial animation umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur karakter animasi (walk/run cycle, idle, facial animation diringkas oleh pakem kelompok berikut: pemetaan UV menentukan letak tekstur pada model. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi karakter animasi (walk/run cycle, idle, facial animation pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus karakter animasi (walk/run cycle dari awal sampai akhir: rumusan soal, penerapan pakem tweening menginterpolasi gerak antar keyframe pada karakter animasi (walk/run cycle, idle, facial animation, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data karakter animasi (walk/run cycle yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang karakter animasi (walk/run cycle, idle, facial animation dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini sejarah perkembangan pemahaman tentang karakter animasi (walk/run cycle, idle, facial animation dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar karakter animasi (walk/run cycle, idle, facial animation") dan subbab berikutnya ("Bukti, data, dan contoh pendukung karakter animasi (walk/run cycle, idle, facial animation") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar karakter animasi (walk/run cycle, idle, facial animation" sebagai bekal masuk; tanpa bekal itu, karakter animasi (walk/run cycle, idle, facial animation kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung karakter animasi (walk/run cycle, idle, facial animation", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Grafika, Antarmuka, dan Multimedia ditopang oleh pakem motion capture merekam gerak aktor nyata; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil karakter animasi (walk/run cycle, idle, facial animation sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada karakter animasi (walk/run cycle, idle, facial animation rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam sejarah perkembangan pemahaman tentang karakter animasi (walk/run cycle, idle, facial animation. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem pemetaan UV menentukan letak tekstur pada model, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>C. Bukti, data, dan contoh pendukung karakter animasi (walk/run cycle, idle, facial animation</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan karakter animasi (walk/run cycle, idle, facial animation secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang karakter animasi (walk/run cycle, idle, facial animation. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil karakter animasi (walk/run cycle dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam sejarah perkembangan pemahaman tentang karakter animasi (walk/run cycle, idle, facial animation</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung karakter animasi (walk/run cycle pada subbab ini</li>
    <li>Kerangka: tweening menginterpolasi gerak antar keyframe; dimensi hitung terkait: dua belas prinsip animasi membuat gerak meyakinkan</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah karakter animasi (walk/run cycle, idle, facial animation, dibaca persis dalam pakem kelompok Animasi 3D: dua belas prinsip animasi membuat gerak meyakinkan. Pembaca dikenalkan pada kosakata pokoknya — karakter animasi (walk/run cycle; idle; facial animation — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di sejarah perkembangan pemahaman tentang karakter animasi (walk/run cycle, idle, facial animation, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: graph editor menyetel kurva interpolasi antar bingkai. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks karakter animasi (walk/run cycle, idle, facial animation.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada karakter animasi (walk/run cycle, idle, facial animation, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang sejarah perkembangan pemahaman tentang karakter animasi (walk/run cycle, idle, facial animation yang memuat karakter animasi (walk/run cycle: diketahui dan ditanyakan ditulis lebih dulu, pakem pemetaan UV menentukan letak tekstur pada model diterapkan pada karakter animasi (walk/run cycle, idle, facial animation baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada karakter animasi (walk/run cycle diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada karakter animasi (walk/run cycle, idle, facial animation, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam sejarah perkembangan pemahaman tentang karakter animasi (walk/run cycle, idle, facial animation. Ruang subbab sebelumnya ("Mekanisme karakter animasi (walk/run cycle, idle, facial animation langkah demi langkah") dan subbab berikutnya ("Batas keabsahan dan kegagalan model karakter animasi (walk/run cycle, idle, facial animation") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme karakter animasi (walk/run cycle, idle, facial animation langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, karakter animasi (walk/run cycle, idle, facial animation kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model karakter animasi (walk/run cycle, idle, facial animation", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Grafika, Antarmuka, dan Multimedia, pokok ini bertumpu pada pakem skinning mengikat mesh ke rig lewat bobot verteks dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>D. Batas keabsahan dan kegagalan model karakter animasi (walk/run cycle, idle, facial animation</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan karakter animasi (walk/run cycle, idle, facial animation secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang karakter animasi (walk/run cycle, idle, facial animation. Pada akhir subbab, pembaca sanggup membedakan karakter animasi (walk/run cycle dari idle dan memilih pendekatan yang tepat untuk masing-masing di dalam sejarah perkembangan pemahaman tentang karakter animasi (walk/run cycle, idle, facial animation.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam sejarah perkembangan pemahaman tentang karakter animasi (walk/run cycle, idle, facial animation</li>
    <li>Pokok kegagalan model karakter animasi (walk/run cycle pada subbab ini</li>
    <li>Pokok idle pada subbab ini</li>
    <li>Kerangka: graph editor menyetel kurva interpolasi antar bingkai; dimensi hitung terkait: motion capture merekam gerak aktor nyata</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti karakter animasi (walk/run cycle, idle, facial animation sebagaimana dirumuskan pakem kelompok Animasi 3D: dua belas prinsip animasi membuat gerak meyakinkan. Pembaca dikenalkan pada kosakata pokoknya — karakter animasi (walk/run cycle; idle; facial animation — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di sejarah perkembangan pemahaman tentang karakter animasi (walk/run cycle, idle, facial animation, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur karakter animasi (walk/run cycle, idle, facial animation diringkas oleh pakem kelompok berikut: tweening menginterpolasi gerak antar keyframe. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi karakter animasi (walk/run cycle, idle, facial animation pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus karakter animasi (walk/run cycle dari awal sampai akhir: rumusan soal, penerapan pakem skinning mengikat mesh ke rig lewat bobot verteks pada karakter animasi (walk/run cycle, idle, facial animation, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data karakter animasi (walk/run cycle yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang karakter animasi (walk/run cycle, idle, facial animation dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam sejarah perkembangan pemahaman tentang karakter animasi (walk/run cycle, idle, facial animation. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung karakter animasi (walk/run cycle, idle, facial animation") dan subbab berikutnya ("Salah tafsir yang lazim mengenai karakter animasi (walk/run cycle, idle, facial animation") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung karakter animasi (walk/run cycle, idle, facial animation" sebagai bekal masuk; tanpa bekal itu, karakter animasi (walk/run cycle, idle, facial animation kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai karakter animasi (walk/run cycle, idle, facial animation", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Grafika, Antarmuka, dan Multimedia ditopang oleh pakem motion capture merekam gerak aktor nyata; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil karakter animasi (walk/run cycle, idle, facial animation sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>E. Salah tafsir yang lazim mengenai karakter animasi (walk/run cycle, idle, facial animation</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan karakter animasi (walk/run cycle, idle, facial animation secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang karakter animasi (walk/run cycle, idle, facial animation. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai karakter animasi (walk/run cycle — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai karakter animasi (walk/run cycle dalam sejarah perkembangan pemahaman tentang karakter animasi (walk/run cycle, idle, facial animation</li>
    <li>Pokok idle pada subbab ini</li>
    <li>Pokok facial animation pada subbab ini</li>
    <li>Kerangka: tweening menginterpolasi gerak antar keyframe; dimensi hitung terkait: motion capture merekam gerak aktor nyata</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah karakter animasi (walk/run cycle, idle, facial animation, dibaca persis dalam pakem kelompok Animasi 3D: dua belas prinsip animasi membuat gerak meyakinkan. Unsur istilah yang menyusunnya (karakter animasi (walk/run cycle; idle; facial animation) diurai lebih dulu, sebab kekeliruan pada sejarah perkembangan pemahaman tentang karakter animasi (walk/run cycle, idle, facial animation umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: tweening menginterpolasi gerak antar keyframe. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks karakter animasi (walk/run cycle, idle, facial animation.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada karakter animasi (walk/run cycle, idle, facial animation, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang sejarah perkembangan pemahaman tentang karakter animasi (walk/run cycle, idle, facial animation yang memuat karakter animasi (walk/run cycle: diketahui dan ditanyakan ditulis lebih dulu, pakem skinning mengikat mesh ke rig lewat bobot verteks diterapkan pada karakter animasi (walk/run cycle, idle, facial animation baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada karakter animasi (walk/run cycle diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada karakter animasi (walk/run cycle, idle, facial animation, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam sejarah perkembangan pemahaman tentang karakter animasi (walk/run cycle, idle, facial animation. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model karakter animasi (walk/run cycle, idle, facial animation") dan subbab berikutnya ("Sejarah singkat pemahaman tentang karakter animasi (walk/run cycle, idle, facial animation") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model karakter animasi (walk/run cycle, idle, facial animation" sebagai bekal masuk; tanpa bekal itu, karakter animasi (walk/run cycle, idle, facial animation kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang karakter animasi (walk/run cycle, idle, facial animation", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Grafika, Antarmuka, dan Multimedia, pokok ini bertumpu pada pakem motion capture merekam gerak aktor nyata dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada karakter animasi (walk/run cycle, idle, facial animation ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (tweening menginterpolasi gerak antar keyframe); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>F. Sejarah singkat pemahaman tentang karakter animasi (walk/run cycle, idle, facial animation</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan karakter animasi (walk/run cycle, idle, facial animation secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang karakter animasi (walk/run cycle, idle, facial animation. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil karakter animasi (walk/run cycle dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang karakter animasi (walk/run cycle dalam sejarah perkembangan pemahaman tentang karakter animasi (walk/run cycle, idle, facial animation</li>
    <li>Pokok idle pada subbab ini</li>
    <li>Pokok facial animation pada subbab ini</li>
    <li>Kerangka: pemetaan UV menentukan letak tekstur pada model; dimensi hitung terkait: tweening menginterpolasi gerak antar keyframe</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti karakter animasi (walk/run cycle, idle, facial animation sebagaimana dirumuskan pakem kelompok Animasi 3D: dua belas prinsip animasi membuat gerak meyakinkan. Pembaca dikenalkan pada kosakata pokoknya — karakter animasi (walk/run cycle; idle; facial animation — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di sejarah perkembangan pemahaman tentang karakter animasi (walk/run cycle, idle, facial animation, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur karakter animasi (walk/run cycle, idle, facial animation diringkas oleh pakem kelompok berikut: skinning mengikat mesh ke rig lewat bobot verteks. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi karakter animasi (walk/run cycle, idle, facial animation pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus karakter animasi (walk/run cycle dari awal sampai akhir: rumusan soal, penerapan pakem pemetaan UV menentukan letak tekstur pada model pada karakter animasi (walk/run cycle, idle, facial animation, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data karakter animasi (walk/run cycle yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang karakter animasi (walk/run cycle, idle, facial animation dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam sejarah perkembangan pemahaman tentang karakter animasi (walk/run cycle, idle, facial animation. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai karakter animasi (walk/run cycle, idle, facial animation") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan karakter animasi (walk/run cycle, idle, facial animation") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai karakter animasi (walk/run cycle, idle, facial animation" sebagai bekal masuk; tanpa bekal itu, karakter animasi (walk/run cycle, idle, facial animation kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan karakter animasi (walk/run cycle, idle, facial animation", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Grafika, Antarmuka, dan Multimedia ditopang oleh pakem motion capture merekam gerak aktor nyata; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil karakter animasi (walk/run cycle, idle, facial animation sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>G. Teknik pengukuran yang terkait dengan karakter animasi (walk/run cycle, idle, facial animation</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan karakter animasi (walk/run cycle, idle, facial animation secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang karakter animasi (walk/run cycle, idle, facial animation. Pada akhir subbab, pembaca sanggup membedakan karakter animasi (walk/run cycle dari idle dan memilih pendekatan yang tepat untuk masing-masing di dalam sejarah perkembangan pemahaman tentang karakter animasi (walk/run cycle, idle, facial animation.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan karakter animasi (walk/run cycle dalam sejarah perkembangan pemahaman tentang karakter animasi (walk/run cycle, idle, facial animation</li>
    <li>Pokok idle pada subbab ini</li>
    <li>Pokok facial animation pada subbab ini</li>
    <li>Kerangka: skinning mengikat mesh ke rig lewat bobot verteks; dimensi hitung terkait: dua belas prinsip animasi membuat gerak meyakinkan</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: karakter animasi (walk/run cycle, idle, facial animation dipahami mengikuti pakem kelompok Animasi 3D — dua belas prinsip animasi membuat gerak meyakinkan. Pembaca dikenalkan pada kosakata pokoknya — karakter animasi (walk/run cycle; idle; facial animation — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di sejarah perkembangan pemahaman tentang karakter animasi (walk/run cycle, idle, facial animation, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada karakter animasi (walk/run cycle, idle, facial animation bertumpu pada pakem kelompok ini: graph editor menyetel kurva interpolasi antar bingkai. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal karakter animasi (walk/run cycle, idle, facial animation dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi sejarah perkembangan pemahaman tentang karakter animasi (walk/run cycle, idle, facial animation diambil kasus yang memuat karakter animasi (walk/run cycle, lalu karakter animasi (walk/run cycle, idle, facial animation dikerjakan mengikuti pakem pemetaan UV menentukan letak tekstur pada model sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data karakter animasi (walk/run cycle dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga karakter animasi (walk/run cycle, idle, facial animation harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam sejarah perkembangan pemahaman tentang karakter animasi (walk/run cycle, idle, facial animation. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang karakter animasi (walk/run cycle, idle, facial animation") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang karakter animasi (walk/run cycle, idle, facial animation" sebagai bekal masuk; tanpa bekal itu, karakter animasi (walk/run cycle, idle, facial animation kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal sejarah perkembangan pemahaman tentang karakter animasi (walk/run cycle, idle, facial animation untuk dipakai pada bab berikutnya, "Aplikasi industri (Blender, Maya)". Dalam susunan cabang Grafika, Antarmuka, dan Multimedia, subbab ini menempati simpul yang menghubungkan sejarah perkembangan pemahaman tentang karakter animasi (walk/run cycle, idle, facial animation dengan pakem tweening menginterpolasi gerak antar keyframe; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada karakter animasi (walk/run cycle, idle, facial animation, kekeliruan khas pembaca adalah tertukar antara karakter animasi (walk/run cycle dan idle, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 9: Aplikasi industri (Blender, Maya)</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Character Animation: Walk Cycle dan Facial" (Bidang Ilmu Komputer, cabang Grafika, Antarmuka, dan Multimedia, kelompok Animasi 3D). Isi bab bergerak melalui bukti, data, dan contoh pendukung aplikasi industri (Blender, Maya); Penerapan aplikasi industri (Blender, Maya) pada kasus nyata; Batas keabsahan dan kegagalan model aplikasi industri (Blender, Maya); Salah tafsir yang lazim mengenai aplikasi industri (Blender, Maya). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan aplikasi industri (Blender, Maya) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Bukti, data, dan contoh pendukung aplikasi industri (Blender, Maya)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi industri (Blender, Maya) secara tepat dalam rangkaian aplikasi industri (Blender, Maya). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok aplikasi industri (Blender tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam aplikasi industri (Blender, Maya)</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung aplikasi industri (Blender pada subbab ini</li>
    <li>Kerangka: skinning mengikat mesh ke rig lewat bobot verteks; dimensi hitung terkait: dua belas prinsip animasi membuat gerak meyakinkan</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aplikasi industri (Blender, Maya) sebagaimana dirumuskan pakem kelompok Animasi 3D: motion capture merekam gerak aktor nyata. Unsur istilah yang menyusunnya (aplikasi industri (Blender; maya)) diurai lebih dulu, sebab kekeliruan pada aplikasi industri (Blender, Maya) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aplikasi industri (Blender, Maya) diringkas oleh pakem kelompok berikut: tweening menginterpolasi gerak antar keyframe. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aplikasi industri (Blender, Maya) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aplikasi industri (Blender dari awal sampai akhir: rumusan soal, penerapan pakem skinning mengikat mesh ke rig lewat bobot verteks pada aplikasi industri (Blender, Maya), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aplikasi industri (Blender yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aplikasi industri (Blender, Maya) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini aplikasi industri (Blender, Maya) dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Penerapan aplikasi industri (Blender, Maya) pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, aplikasi industri (Blender, Maya) meletakkan bekal bagi seluruh rangkaian aplikasi industri (Blender, Maya). Ke depan, hasilnya diteruskan ke "Penerapan aplikasi industri (Blender, Maya) pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Grafika, Antarmuka, dan Multimedia ditopang oleh pakem graph editor menyetel kurva interpolasi antar bingkai; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aplikasi industri (Blender, Maya) sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>B. Penerapan aplikasi industri (Blender, Maya) pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi industri (Blender, Maya) secara tepat dalam rangkaian aplikasi industri (Blender, Maya). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok aplikasi industri (Blender tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan aplikasi industri (Blender dalam aplikasi industri (Blender, Maya)</li>
    <li>Pokok maya) pada kasus nyata pada subbab ini</li>
    <li>Kerangka: skinning mengikat mesh ke rig lewat bobot verteks; kerangka kerja terkait: pemetaan UV menentukan letak tekstur pada model</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aplikasi industri (Blender, Maya) sebagaimana dirumuskan pakem kelompok Animasi 3D: pemetaan UV menentukan letak tekstur pada model. Istilah penyusunnya — aplikasi industri (Blender; maya) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam aplikasi industri (Blender, Maya). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aplikasi industri (Blender, Maya) diringkas oleh pakem kelompok berikut: dua belas prinsip animasi membuat gerak meyakinkan. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aplikasi industri (Blender, Maya) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aplikasi industri (Blender dari awal sampai akhir: rumusan soal, penerapan pakem motion capture merekam gerak aktor nyata pada aplikasi industri (Blender, Maya), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aplikasi industri (Blender yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aplikasi industri (Blender, Maya) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini aplikasi industri (Blender, Maya) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung aplikasi industri (Blender, Maya)") dan subbab berikutnya ("Batas keabsahan dan kegagalan model aplikasi industri (Blender, Maya)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung aplikasi industri (Blender, Maya)" sebagai bekal masuk; tanpa bekal itu, aplikasi industri (Blender, Maya) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model aplikasi industri (Blender, Maya)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Grafika, Antarmuka, dan Multimedia ditopang oleh pakem graph editor menyetel kurva interpolasi antar bingkai; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aplikasi industri (Blender, Maya) sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada aplikasi industri (Blender, Maya) rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam aplikasi industri (Blender, Maya). Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem dua belas prinsip animasi membuat gerak meyakinkan, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>C. Batas keabsahan dan kegagalan model aplikasi industri (Blender, Maya)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi industri (Blender, Maya) secara tepat dalam rangkaian aplikasi industri (Blender, Maya). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok aplikasi industri (Blender tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam aplikasi industri (Blender, Maya)</li>
    <li>Pokok kegagalan model aplikasi industri (Blender pada subbab ini</li>
    <li>Pokok maya) pada subbab ini</li>
    <li>Kerangka: dua belas prinsip animasi membuat gerak meyakinkan; kerangka kerja terkait: pemetaan UV menentukan letak tekstur pada model</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi industri (Blender, Maya) dipahami mengikuti pakem kelompok Animasi 3D — motion capture merekam gerak aktor nyata. Pembaca dikenalkan pada kosakata pokoknya — aplikasi industri (Blender; maya) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di aplikasi industri (Blender, Maya), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi industri (Blender, Maya) bertumpu pada pakem kelompok ini: dua belas prinsip animasi membuat gerak meyakinkan. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi industri (Blender, Maya) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi aplikasi industri (Blender, Maya) diambil kasus yang memuat aplikasi industri (Blender, lalu aplikasi industri (Blender, Maya) dikerjakan mengikuti pakem skinning mengikat mesh ke rig lewat bobot verteks sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi industri (Blender dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi industri (Blender, Maya) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini aplikasi industri (Blender, Maya) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Penerapan aplikasi industri (Blender, Maya) pada kasus nyata") dan subbab berikutnya ("Salah tafsir yang lazim mengenai aplikasi industri (Blender, Maya)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan aplikasi industri (Blender, Maya) pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, aplikasi industri (Blender, Maya) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai aplikasi industri (Blender, Maya)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Grafika, Antarmuka, dan Multimedia, subbab ini menempati simpul yang menghubungkan aplikasi industri (Blender, Maya) dengan pakem pemetaan UV menentukan letak tekstur pada model; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>D. Salah tafsir yang lazim mengenai aplikasi industri (Blender, Maya)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi industri (Blender, Maya) secara tepat dalam rangkaian aplikasi industri (Blender, Maya). Pada akhir subbab, pembaca sanggup membedakan aplikasi industri (Blender dari maya) dan memilih pendekatan yang tepat untuk masing-masing di dalam aplikasi industri (Blender, Maya).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai aplikasi industri (Blender dalam aplikasi industri (Blender, Maya)</li>
    <li>Pokok maya) pada subbab ini</li>
    <li>Kerangka: motion capture merekam gerak aktor nyata; kerangka kerja terkait: pemetaan UV menentukan letak tekstur pada model</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aplikasi industri (Blender, Maya) sebagaimana dirumuskan pakem kelompok Animasi 3D: pemetaan UV menentukan letak tekstur pada model. Istilah penyusunnya — aplikasi industri (Blender; maya) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam aplikasi industri (Blender, Maya). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aplikasi industri (Blender, Maya) diringkas oleh pakem kelompok berikut: dua belas prinsip animasi membuat gerak meyakinkan. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aplikasi industri (Blender, Maya) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aplikasi industri (Blender dari awal sampai akhir: rumusan soal, penerapan pakem tweening menginterpolasi gerak antar keyframe pada aplikasi industri (Blender, Maya), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aplikasi industri (Blender yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aplikasi industri (Blender, Maya) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam aplikasi industri (Blender, Maya). Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model aplikasi industri (Blender, Maya)") dan subbab berikutnya ("Sejarah singkat pemahaman tentang aplikasi industri (Blender, Maya)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model aplikasi industri (Blender, Maya)" sebagai bekal masuk; tanpa bekal itu, aplikasi industri (Blender, Maya) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang aplikasi industri (Blender, Maya)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Grafika, Antarmuka, dan Multimedia ditopang oleh pakem graph editor menyetel kurva interpolasi antar bingkai; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aplikasi industri (Blender, Maya) sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada aplikasi industri (Blender, Maya) rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam aplikasi industri (Blender, Maya). Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem dua belas prinsip animasi membuat gerak meyakinkan, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>E. Sejarah singkat pemahaman tentang aplikasi industri (Blender, Maya)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi industri (Blender, Maya) secara tepat dalam rangkaian aplikasi industri (Blender, Maya). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil aplikasi industri (Blender dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang aplikasi industri (Blender dalam aplikasi industri (Blender, Maya)</li>
    <li>Pokok maya) pada subbab ini</li>
    <li>Kerangka: skinning mengikat mesh ke rig lewat bobot verteks; dimensi hitung terkait: graph editor menyetel kurva interpolasi antar bingkai</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aplikasi industri (Blender, Maya) sebagaimana dirumuskan pakem kelompok Animasi 3D: tweening menginterpolasi gerak antar keyframe. Pembaca dikenalkan pada kosakata pokoknya — aplikasi industri (Blender; maya) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di aplikasi industri (Blender, Maya), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aplikasi industri (Blender, Maya) diringkas oleh pakem kelompok berikut: skinning mengikat mesh ke rig lewat bobot verteks. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aplikasi industri (Blender, Maya) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aplikasi industri (Blender dari awal sampai akhir: rumusan soal, penerapan pakem dua belas prinsip animasi membuat gerak meyakinkan pada aplikasi industri (Blender, Maya), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aplikasi industri (Blender yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aplikasi industri (Blender, Maya) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam aplikasi industri (Blender, Maya). Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai aplikasi industri (Blender, Maya)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai aplikasi industri (Blender, Maya)" sebagai bekal masuk; tanpa bekal itu, aplikasi industri (Blender, Maya) kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal aplikasi industri (Blender, Maya) untuk dipakai pada bab berikutnya, "Mekanisme di balik aplikasi (game, film, iklan)". Kedudukan subbab ini pada cabang Grafika, Antarmuka, dan Multimedia ditopang oleh pakem graph editor menyetel kurva interpolasi antar bingkai; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aplikasi industri (Blender, Maya) sebagai bahan mentahnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 10: Mekanisme di balik aplikasi (game, film, iklan)</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Character Animation: Walk Cycle dan Facial" (Bidang Ilmu Komputer, cabang Grafika, Antarmuka, dan Multimedia, kelompok Animasi 3D). Isi bab bergerak melalui bukti, data, dan contoh pendukung aplikasi (game, film, iklan); Batas keabsahan dan kegagalan model aplikasi (game, film, iklan); Salah tafsir yang lazim mengenai aplikasi (game, film, iklan); Teknik pengukuran yang terkait dengan aplikasi (game, film, iklan). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan mekanisme di balik aplikasi (game, film, iklan) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Bukti, data, dan contoh pendukung aplikasi (game, film, iklan)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (game, film, iklan) secara tepat dalam rangkaian mekanisme di balik aplikasi (game, film, iklan). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil aplikasi (game dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam mekanisme di balik aplikasi (game, film, iklan)</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung aplikasi (game pada subbab ini</li>
    <li>Kerangka: pemetaan UV menentukan letak tekstur pada model; kerangka kerja terkait: tweening menginterpolasi gerak antar keyframe</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi (game, film, iklan) dipahami mengikuti pakem kelompok Animasi 3D — motion capture merekam gerak aktor nyata. Unsur istilah yang menyusunnya (aplikasi (game; film; iklan)) diurai lebih dulu, sebab kekeliruan pada mekanisme di balik aplikasi (game, film, iklan) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi (game, film, iklan) bertumpu pada pakem kelompok ini: pemetaan UV menentukan letak tekstur pada model. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi (game, film, iklan) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi mekanisme di balik aplikasi (game, film, iklan) diambil kasus yang memuat aplikasi (game, lalu aplikasi (game, film, iklan) dikerjakan mengikuti pakem skinning mengikat mesh ke rig lewat bobot verteks sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi (game dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi (game, film, iklan) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam mekanisme di balik aplikasi (game, film, iklan). Ruang subbab berikutnya ("Batas keabsahan dan kegagalan model aplikasi (game, film, iklan)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, aplikasi (game, film, iklan) meletakkan bekal bagi seluruh rangkaian mekanisme di balik aplikasi (game, film, iklan). Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model aplikasi (game, film, iklan)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Grafika, Antarmuka, dan Multimedia, subbab ini menempati simpul yang menghubungkan mekanisme di balik aplikasi (game, film, iklan) dengan pakem graph editor menyetel kurva interpolasi antar bingkai; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>B. Batas keabsahan dan kegagalan model aplikasi (game, film, iklan)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (game, film, iklan) secara tepat dalam rangkaian mekanisme di balik aplikasi (game, film, iklan). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok aplikasi (game tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam mekanisme di balik aplikasi (game, film, iklan)</li>
    <li>Pokok kegagalan model aplikasi (game pada subbab ini</li>
    <li>Pokok film pada subbab ini</li>
    <li>Kerangka: pemetaan UV menentukan letak tekstur pada model; dimensi hitung terkait: tweening menginterpolasi gerak antar keyframe</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi (game, film, iklan), dibaca persis dalam pakem kelompok Animasi 3D: motion capture merekam gerak aktor nyata. Unsur istilah yang menyusunnya (aplikasi (game; film; iklan)) diurai lebih dulu, sebab kekeliruan pada mekanisme di balik aplikasi (game, film, iklan) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: skinning mengikat mesh ke rig lewat bobot verteks. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi (game, film, iklan).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi (game, film, iklan), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang mekanisme di balik aplikasi (game, film, iklan) yang memuat aplikasi (game: diketahui dan ditanyakan ditulis lebih dulu, pakem tweening menginterpolasi gerak antar keyframe diterapkan pada aplikasi (game, film, iklan) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi (game diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi (game, film, iklan), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam mekanisme di balik aplikasi (game, film, iklan). Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung aplikasi (game, film, iklan)") dan subbab berikutnya ("Salah tafsir yang lazim mengenai aplikasi (game, film, iklan)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung aplikasi (game, film, iklan)" sebagai bekal masuk; tanpa bekal itu, aplikasi (game, film, iklan) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai aplikasi (game, film, iklan)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Grafika, Antarmuka, dan Multimedia, pokok ini bertumpu pada pakem pemetaan UV menentukan letak tekstur pada model dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>C. Salah tafsir yang lazim mengenai aplikasi (game, film, iklan)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (game, film, iklan) secara tepat dalam rangkaian mekanisme di balik aplikasi (game, film, iklan). Pada akhir subbab, pembaca sanggup membedakan aplikasi (game dari film dan memilih pendekatan yang tepat untuk masing-masing di dalam mekanisme di balik aplikasi (game, film, iklan).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai aplikasi (game dalam mekanisme di balik aplikasi (game, film, iklan)</li>
    <li>Pokok film pada subbab ini</li>
    <li>Pokok iklan) pada subbab ini</li>
    <li>Kerangka: tweening menginterpolasi gerak antar keyframe; dimensi hitung terkait: pemetaan UV menentukan letak tekstur pada model</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aplikasi (game, film, iklan) sebagaimana dirumuskan pakem kelompok Animasi 3D: motion capture merekam gerak aktor nyata. Istilah penyusunnya — aplikasi (game; film; iklan) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam mekanisme di balik aplikasi (game, film, iklan). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aplikasi (game, film, iklan) diringkas oleh pakem kelompok berikut: pemetaan UV menentukan letak tekstur pada model. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aplikasi (game, film, iklan) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aplikasi (game dari awal sampai akhir: rumusan soal, penerapan pakem dua belas prinsip animasi membuat gerak meyakinkan pada aplikasi (game, film, iklan), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aplikasi (game yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aplikasi (game, film, iklan) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam mekanisme di balik aplikasi (game, film, iklan). Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model aplikasi (game, film, iklan)") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan aplikasi (game, film, iklan)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model aplikasi (game, film, iklan)" sebagai bekal masuk; tanpa bekal itu, aplikasi (game, film, iklan) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan aplikasi (game, film, iklan)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Grafika, Antarmuka, dan Multimedia ditopang oleh pakem tweening menginterpolasi gerak antar keyframe; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aplikasi (game, film, iklan) sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada aplikasi (game, film, iklan) rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam mekanisme di balik aplikasi (game, film, iklan). Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem pemetaan UV menentukan letak tekstur pada model, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>D. Teknik pengukuran yang terkait dengan aplikasi (game, film, iklan)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (game, film, iklan) secara tepat dalam rangkaian mekanisme di balik aplikasi (game, film, iklan). Pada akhir subbab, pembaca sanggup membedakan aplikasi (game dari film dan memilih pendekatan yang tepat untuk masing-masing di dalam mekanisme di balik aplikasi (game, film, iklan).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan aplikasi (game dalam mekanisme di balik aplikasi (game, film, iklan)</li>
    <li>Pokok film pada subbab ini</li>
    <li>Pokok iklan) pada subbab ini</li>
    <li>Kerangka: pemetaan UV menentukan letak tekstur pada model; dimensi hitung terkait: motion capture merekam gerak aktor nyata</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi (game, film, iklan), dibaca persis dalam pakem kelompok Animasi 3D: pemetaan UV menentukan letak tekstur pada model. Unsur istilah yang menyusunnya (aplikasi (game; film; iklan)) diurai lebih dulu, sebab kekeliruan pada mekanisme di balik aplikasi (game, film, iklan) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: motion capture merekam gerak aktor nyata. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi (game, film, iklan).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi (game, film, iklan), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang mekanisme di balik aplikasi (game, film, iklan) yang memuat aplikasi (game: diketahui dan ditanyakan ditulis lebih dulu, pakem graph editor menyetel kurva interpolasi antar bingkai diterapkan pada aplikasi (game, film, iklan) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi (game diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi (game, film, iklan), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini mekanisme di balik aplikasi (game, film, iklan) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai aplikasi (game, film, iklan)") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam aplikasi (game, film, iklan)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai aplikasi (game, film, iklan)" sebagai bekal masuk; tanpa bekal itu, aplikasi (game, film, iklan) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam aplikasi (game, film, iklan)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Grafika, Antarmuka, dan Multimedia, pokok ini bertumpu pada pakem dua belas prinsip animasi membuat gerak meyakinkan dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada aplikasi (game, film, iklan) ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (motion capture merekam gerak aktor nyata); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>E. Perbandingan dengan pendekatan lain dalam aplikasi (game, film, iklan)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (game, film, iklan) secara tepat dalam rangkaian mekanisme di balik aplikasi (game, film, iklan). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok aplikasi (game tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam aplikasi (game dalam mekanisme di balik aplikasi (game, film, iklan)</li>
    <li>Pokok film pada subbab ini</li>
    <li>Pokok iklan) pada subbab ini</li>
    <li>Kerangka: graph editor menyetel kurva interpolasi antar bingkai; kerangka kerja terkait: motion capture merekam gerak aktor nyata</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi (game, film, iklan) dipahami mengikuti pakem kelompok Animasi 3D — tweening menginterpolasi gerak antar keyframe. Istilah penyusunnya — aplikasi (game; film; iklan) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam mekanisme di balik aplikasi (game, film, iklan). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi (game, film, iklan) bertumpu pada pakem kelompok ini: graph editor menyetel kurva interpolasi antar bingkai. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi (game, film, iklan) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi mekanisme di balik aplikasi (game, film, iklan) diambil kasus yang memuat aplikasi (game, lalu aplikasi (game, film, iklan) dikerjakan mengikuti pakem pemetaan UV menentukan letak tekstur pada model sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi (game dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi (game, film, iklan) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam mekanisme di balik aplikasi (game, film, iklan). Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan aplikasi (game, film, iklan)") dan subbab berikutnya ("Sintesis sementara mengenai aplikasi (game, film, iklan)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan aplikasi (game, film, iklan)" sebagai bekal masuk; tanpa bekal itu, aplikasi (game, film, iklan) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai aplikasi (game, film, iklan)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Grafika, Antarmuka, dan Multimedia, subbab ini menempati simpul yang menghubungkan mekanisme di balik aplikasi (game, film, iklan) dengan pakem skinning mengikat mesh ke rig lewat bobot verteks; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>F. Sintesis sementara mengenai aplikasi (game, film, iklan)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (game, film, iklan) secara tepat dalam rangkaian mekanisme di balik aplikasi (game, film, iklan). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil aplikasi (game dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai aplikasi (game dalam mekanisme di balik aplikasi (game, film, iklan)</li>
    <li>Pokok film pada subbab ini</li>
    <li>Pokok iklan) pada subbab ini</li>
    <li>Kerangka: skinning mengikat mesh ke rig lewat bobot verteks; kerangka kerja terkait: dua belas prinsip animasi membuat gerak meyakinkan</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aplikasi (game, film, iklan) sebagaimana dirumuskan pakem kelompok Animasi 3D: graph editor menyetel kurva interpolasi antar bingkai. Pembaca dikenalkan pada kosakata pokoknya — aplikasi (game; film; iklan) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di mekanisme di balik aplikasi (game, film, iklan), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aplikasi (game, film, iklan) diringkas oleh pakem kelompok berikut: motion capture merekam gerak aktor nyata. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aplikasi (game, film, iklan) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aplikasi (game dari awal sampai akhir: rumusan soal, penerapan pakem skinning mengikat mesh ke rig lewat bobot verteks pada aplikasi (game, film, iklan), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aplikasi (game yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aplikasi (game, film, iklan) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam mekanisme di balik aplikasi (game, film, iklan). Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam aplikasi (game, film, iklan)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Perbandingan dengan pendekatan lain dalam aplikasi (game, film, iklan)" sebagai bekal masuk; tanpa bekal itu, aplikasi (game, film, iklan) kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal mekanisme di balik aplikasi (game, film, iklan) untuk dipakai pada bab berikutnya, "Besaran dan hubungan kunci pada aplikasi (game, film, iklan)". Kedudukan subbab ini pada cabang Grafika, Antarmuka, dan Multimedia ditopang oleh pakem dua belas prinsip animasi membuat gerak meyakinkan; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aplikasi (game, film, iklan) sebagai bahan mentahnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 11: Besaran dan hubungan kunci pada aplikasi (game, film, iklan)</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Character Animation: Walk Cycle dan Facial" (Bidang Ilmu Komputer, cabang Grafika, Antarmuka, dan Multimedia, kelompok Animasi 3D). Isi bab bergerak melalui mekanisme aplikasi (game, film, iklan) langkah demi langkah; Salah tafsir yang lazim mengenai aplikasi (game, film, iklan); Pertanyaan terbuka terkait aplikasi (game, film, iklan); Sejarah singkat pemahaman tentang aplikasi (game, film, iklan). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan besaran dan hubungan kunci pada aplikasi (game, film, iklan) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Mekanisme aplikasi (game, film, iklan) langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (game, film, iklan) secara tepat dalam rangkaian besaran dan hubungan kunci pada aplikasi (game, film, iklan). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil aplikasi (game dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme aplikasi (game dalam besaran dan hubungan kunci pada aplikasi (game, film, iklan)</li>
    <li>Pokok film pada subbab ini</li>
    <li>Pokok iklan) langkah demi langkah pada subbab ini</li>
    <li>Kerangka: dua belas prinsip animasi membuat gerak meyakinkan; kerangka kerja terkait: tweening menginterpolasi gerak antar keyframe</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aplikasi (game, film, iklan) sebagaimana dirumuskan pakem kelompok Animasi 3D: tweening menginterpolasi gerak antar keyframe. Pembaca dikenalkan pada kosakata pokoknya — aplikasi (game; film; iklan) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di besaran dan hubungan kunci pada aplikasi (game, film, iklan), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aplikasi (game, film, iklan) diringkas oleh pakem kelompok berikut: graph editor menyetel kurva interpolasi antar bingkai. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aplikasi (game, film, iklan) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aplikasi (game dari awal sampai akhir: rumusan soal, penerapan pakem pemetaan UV menentukan letak tekstur pada model pada aplikasi (game, film, iklan), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aplikasi (game yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aplikasi (game, film, iklan) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam besaran dan hubungan kunci pada aplikasi (game, film, iklan). Ruang subbab berikutnya ("Salah tafsir yang lazim mengenai aplikasi (game, film, iklan)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, aplikasi (game, film, iklan) meletakkan bekal bagi seluruh rangkaian besaran dan hubungan kunci pada aplikasi (game, film, iklan). Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai aplikasi (game, film, iklan)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Grafika, Antarmuka, dan Multimedia ditopang oleh pakem skinning mengikat mesh ke rig lewat bobot verteks; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aplikasi (game, film, iklan) sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada aplikasi (game, film, iklan) rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam besaran dan hubungan kunci pada aplikasi (game, film, iklan). Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem graph editor menyetel kurva interpolasi antar bingkai, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>B. Salah tafsir yang lazim mengenai aplikasi (game, film, iklan)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (game, film, iklan) secara tepat dalam rangkaian besaran dan hubungan kunci pada aplikasi (game, film, iklan). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok aplikasi (game tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai aplikasi (game dalam besaran dan hubungan kunci pada aplikasi (game, film, iklan)</li>
    <li>Pokok film pada subbab ini</li>
    <li>Pokok iklan) pada subbab ini</li>
    <li>Kerangka: skinning mengikat mesh ke rig lewat bobot verteks; kerangka kerja terkait: tweening menginterpolasi gerak antar keyframe</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi (game, film, iklan) dipahami mengikuti pakem kelompok Animasi 3D — graph editor menyetel kurva interpolasi antar bingkai. Unsur istilah yang menyusunnya (aplikasi (game; film; iklan)) diurai lebih dulu, sebab kekeliruan pada besaran dan hubungan kunci pada aplikasi (game, film, iklan) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi (game, film, iklan) bertumpu pada pakem kelompok ini: dua belas prinsip animasi membuat gerak meyakinkan. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi (game, film, iklan) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi besaran dan hubungan kunci pada aplikasi (game, film, iklan) diambil kasus yang memuat aplikasi (game, lalu aplikasi (game, film, iklan) dikerjakan mengikuti pakem motion capture merekam gerak aktor nyata sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi (game dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi (game, film, iklan) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini besaran dan hubungan kunci pada aplikasi (game, film, iklan) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Mekanisme aplikasi (game, film, iklan) langkah demi langkah") dan subbab berikutnya ("Pertanyaan terbuka terkait aplikasi (game, film, iklan)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme aplikasi (game, film, iklan) langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, aplikasi (game, film, iklan) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait aplikasi (game, film, iklan)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Grafika, Antarmuka, dan Multimedia, subbab ini menempati simpul yang menghubungkan besaran dan hubungan kunci pada aplikasi (game, film, iklan) dengan pakem pemetaan UV menentukan letak tekstur pada model; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada aplikasi (game, film, iklan), kekeliruan khas pembaca adalah tertukar antara aplikasi (game dan film, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>C. Pertanyaan terbuka terkait aplikasi (game, film, iklan)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (game, film, iklan) secara tepat dalam rangkaian besaran dan hubungan kunci pada aplikasi (game, film, iklan). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok aplikasi (game tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait aplikasi (game dalam besaran dan hubungan kunci pada aplikasi (game, film, iklan)</li>
    <li>Pokok film pada subbab ini</li>
    <li>Pokok iklan) pada subbab ini</li>
    <li>Kerangka: motion capture merekam gerak aktor nyata; dimensi hitung terkait: graph editor menyetel kurva interpolasi antar bingkai</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi (game, film, iklan) dipahami mengikuti pakem kelompok Animasi 3D — motion capture merekam gerak aktor nyata. Unsur istilah yang menyusunnya (aplikasi (game; film; iklan)) diurai lebih dulu, sebab kekeliruan pada besaran dan hubungan kunci pada aplikasi (game, film, iklan) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi (game, film, iklan) bertumpu pada pakem kelompok ini: skinning mengikat mesh ke rig lewat bobot verteks. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi (game, film, iklan) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi besaran dan hubungan kunci pada aplikasi (game, film, iklan) diambil kasus yang memuat aplikasi (game, lalu aplikasi (game, film, iklan) dikerjakan mengikuti pakem tweening menginterpolasi gerak antar keyframe sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi (game dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi (game, film, iklan) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam besaran dan hubungan kunci pada aplikasi (game, film, iklan). Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai aplikasi (game, film, iklan)") dan subbab berikutnya ("Sejarah singkat pemahaman tentang aplikasi (game, film, iklan)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai aplikasi (game, film, iklan)" sebagai bekal masuk; tanpa bekal itu, aplikasi (game, film, iklan) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang aplikasi (game, film, iklan)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Grafika, Antarmuka, dan Multimedia, subbab ini menempati simpul yang menghubungkan besaran dan hubungan kunci pada aplikasi (game, film, iklan) dengan pakem pemetaan UV menentukan letak tekstur pada model; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>D. Sejarah singkat pemahaman tentang aplikasi (game, film, iklan)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (game, film, iklan) secara tepat dalam rangkaian besaran dan hubungan kunci pada aplikasi (game, film, iklan). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil aplikasi (game dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang aplikasi (game dalam besaran dan hubungan kunci pada aplikasi (game, film, iklan)</li>
    <li>Pokok film pada subbab ini</li>
    <li>Pokok iklan) pada subbab ini</li>
    <li>Kerangka: motion capture merekam gerak aktor nyata; kerangka kerja terkait: pemetaan UV menentukan letak tekstur pada model</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi (game, film, iklan) dipahami mengikuti pakem kelompok Animasi 3D — pemetaan UV menentukan letak tekstur pada model. Pembaca dikenalkan pada kosakata pokoknya — aplikasi (game; film; iklan) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di besaran dan hubungan kunci pada aplikasi (game, film, iklan), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi (game, film, iklan) bertumpu pada pakem kelompok ini: dua belas prinsip animasi membuat gerak meyakinkan. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi (game, film, iklan) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi besaran dan hubungan kunci pada aplikasi (game, film, iklan) diambil kasus yang memuat aplikasi (game, lalu aplikasi (game, film, iklan) dikerjakan mengikuti pakem skinning mengikat mesh ke rig lewat bobot verteks sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi (game dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi (game, film, iklan) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam besaran dan hubungan kunci pada aplikasi (game, film, iklan). Ruang subbab sebelumnya ("Pertanyaan terbuka terkait aplikasi (game, film, iklan)") dan subbab berikutnya ("Sintesis sementara mengenai aplikasi (game, film, iklan)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait aplikasi (game, film, iklan)" sebagai bekal masuk; tanpa bekal itu, aplikasi (game, film, iklan) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai aplikasi (game, film, iklan)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Grafika, Antarmuka, dan Multimedia, subbab ini menempati simpul yang menghubungkan besaran dan hubungan kunci pada aplikasi (game, film, iklan) dengan pakem graph editor menyetel kurva interpolasi antar bingkai; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>E. Sintesis sementara mengenai aplikasi (game, film, iklan)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (game, film, iklan) secara tepat dalam rangkaian besaran dan hubungan kunci pada aplikasi (game, film, iklan). Pada akhir subbab, pembaca sanggup membedakan aplikasi (game dari film dan memilih pendekatan yang tepat untuk masing-masing di dalam besaran dan hubungan kunci pada aplikasi (game, film, iklan).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai aplikasi (game dalam besaran dan hubungan kunci pada aplikasi (game, film, iklan)</li>
    <li>Pokok film pada subbab ini</li>
    <li>Pokok iklan) pada subbab ini</li>
    <li>Kerangka: skinning mengikat mesh ke rig lewat bobot verteks; dimensi hitung terkait: pemetaan UV menentukan letak tekstur pada model</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi (game, film, iklan), dibaca persis dalam pakem kelompok Animasi 3D: motion capture merekam gerak aktor nyata. Istilah penyusunnya — aplikasi (game; film; iklan) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam besaran dan hubungan kunci pada aplikasi (game, film, iklan). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: pemetaan UV menentukan letak tekstur pada model. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi (game, film, iklan).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi (game, film, iklan), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang besaran dan hubungan kunci pada aplikasi (game, film, iklan) yang memuat aplikasi (game: diketahui dan ditanyakan ditulis lebih dulu, pakem tweening menginterpolasi gerak antar keyframe diterapkan pada aplikasi (game, film, iklan) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi (game diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi (game, film, iklan), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini besaran dan hubungan kunci pada aplikasi (game, film, iklan) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang aplikasi (game, film, iklan)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang aplikasi (game, film, iklan)" sebagai bekal masuk; tanpa bekal itu, aplikasi (game, film, iklan) kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal besaran dan hubungan kunci pada aplikasi (game, film, iklan) untuk dipakai pada bab berikutnya, "Keterkaitan aplikasi (game, film, iklan) dengan bahasan lain di buku ini". Pada peta cabang Grafika, Antarmuka, dan Multimedia, pokok ini bertumpu pada pakem graph editor menyetel kurva interpolasi antar bingkai dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 12: Keterkaitan aplikasi (game, film, iklan) dengan bahasan lain di buku ini</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Character Animation: Walk Cycle dan Facial" (Bidang Ilmu Komputer, cabang Grafika, Antarmuka, dan Multimedia, kelompok Animasi 3D). Isi bab bergerak melalui besaran penentu dan hubungan dasar aplikasi (game, film, iklan); Bukti, data, dan contoh pendukung aplikasi (game, film, iklan); Penerapan aplikasi (game, film, iklan) pada kasus nyata; Sejarah singkat pemahaman tentang aplikasi (game, film, iklan). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan keterkaitan aplikasi (game, film, iklan) dengan bahasan lain di buku ini sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar aplikasi (game, film, iklan)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (game, film, iklan) secara tepat dalam rangkaian keterkaitan aplikasi (game, film, iklan) dengan bahasan lain di buku ini. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai aplikasi (game — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam keterkaitan aplikasi (game, film, iklan) dengan bahasan lain di buku ini</li>
    <li>Pokok hubungan dasar aplikasi (game pada subbab ini</li>
    <li>Pokok film pada subbab ini</li>
    <li>Kerangka: skinning mengikat mesh ke rig lewat bobot verteks; dimensi hitung terkait: dua belas prinsip animasi membuat gerak meyakinkan</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aplikasi (game, film, iklan) sebagaimana dirumuskan pakem kelompok Animasi 3D: skinning mengikat mesh ke rig lewat bobot verteks. Unsur istilah yang menyusunnya (aplikasi (game; film; iklan)) diurai lebih dulu, sebab kekeliruan pada keterkaitan aplikasi (game, film, iklan) dengan bahasan lain di buku ini umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aplikasi (game, film, iklan) diringkas oleh pakem kelompok berikut: dua belas prinsip animasi membuat gerak meyakinkan. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aplikasi (game, film, iklan) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aplikasi (game dari awal sampai akhir: rumusan soal, penerapan pakem motion capture merekam gerak aktor nyata pada aplikasi (game, film, iklan), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aplikasi (game yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aplikasi (game, film, iklan) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam keterkaitan aplikasi (game, film, iklan) dengan bahasan lain di buku ini. Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung aplikasi (game, film, iklan)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, aplikasi (game, film, iklan) meletakkan bekal bagi seluruh rangkaian keterkaitan aplikasi (game, film, iklan) dengan bahasan lain di buku ini. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung aplikasi (game, film, iklan)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Grafika, Antarmuka, dan Multimedia ditopang oleh pakem tweening menginterpolasi gerak antar keyframe; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aplikasi (game, film, iklan) sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada aplikasi (game, film, iklan) rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam keterkaitan aplikasi (game, film, iklan) dengan bahasan lain di buku ini. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem dua belas prinsip animasi membuat gerak meyakinkan, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung aplikasi (game, film, iklan)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (game, film, iklan) secara tepat dalam rangkaian keterkaitan aplikasi (game, film, iklan) dengan bahasan lain di buku ini. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai aplikasi (game — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam keterkaitan aplikasi (game, film, iklan) dengan bahasan lain di buku ini</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung aplikasi (game pada subbab ini</li>
    <li>Kerangka: dua belas prinsip animasi membuat gerak meyakinkan; dimensi hitung terkait: graph editor menyetel kurva interpolasi antar bingkai</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aplikasi (game, film, iklan) sebagaimana dirumuskan pakem kelompok Animasi 3D: tweening menginterpolasi gerak antar keyframe. Pembaca dikenalkan pada kosakata pokoknya — aplikasi (game; film; iklan) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di keterkaitan aplikasi (game, film, iklan) dengan bahasan lain di buku ini, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aplikasi (game, film, iklan) diringkas oleh pakem kelompok berikut: graph editor menyetel kurva interpolasi antar bingkai. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aplikasi (game, film, iklan) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aplikasi (game dari awal sampai akhir: rumusan soal, penerapan pakem motion capture merekam gerak aktor nyata pada aplikasi (game, film, iklan), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aplikasi (game yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aplikasi (game, film, iklan) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini keterkaitan aplikasi (game, film, iklan) dengan bahasan lain di buku ini dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar aplikasi (game, film, iklan)") dan subbab berikutnya ("Penerapan aplikasi (game, film, iklan) pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar aplikasi (game, film, iklan)" sebagai bekal masuk; tanpa bekal itu, aplikasi (game, film, iklan) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan aplikasi (game, film, iklan) pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Grafika, Antarmuka, dan Multimedia ditopang oleh pakem dua belas prinsip animasi membuat gerak meyakinkan; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aplikasi (game, film, iklan) sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>C. Penerapan aplikasi (game, film, iklan) pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (game, film, iklan) secara tepat dalam rangkaian keterkaitan aplikasi (game, film, iklan) dengan bahasan lain di buku ini. Pada akhir subbab, pembaca sanggup membedakan aplikasi (game dari film dan memilih pendekatan yang tepat untuk masing-masing di dalam keterkaitan aplikasi (game, film, iklan) dengan bahasan lain di buku ini.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan aplikasi (game dalam keterkaitan aplikasi (game, film, iklan) dengan bahasan lain di buku ini</li>
    <li>Pokok film pada subbab ini</li>
    <li>Pokok iklan) pada kasus nyata pada subbab ini</li>
    <li>Kerangka: skinning mengikat mesh ke rig lewat bobot verteks; dimensi hitung terkait: pemetaan UV menentukan letak tekstur pada model</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi (game, film, iklan), dibaca persis dalam pakem kelompok Animasi 3D: tweening menginterpolasi gerak antar keyframe. Pembaca dikenalkan pada kosakata pokoknya — aplikasi (game; film; iklan) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di keterkaitan aplikasi (game, film, iklan) dengan bahasan lain di buku ini, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: dua belas prinsip animasi membuat gerak meyakinkan. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi (game, film, iklan).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi (game, film, iklan), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang keterkaitan aplikasi (game, film, iklan) dengan bahasan lain di buku ini yang memuat aplikasi (game: diketahui dan ditanyakan ditulis lebih dulu, pakem skinning mengikat mesh ke rig lewat bobot verteks diterapkan pada aplikasi (game, film, iklan) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi (game diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi (game, film, iklan), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam keterkaitan aplikasi (game, film, iklan) dengan bahasan lain di buku ini. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung aplikasi (game, film, iklan)") dan subbab berikutnya ("Sejarah singkat pemahaman tentang aplikasi (game, film, iklan)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung aplikasi (game, film, iklan)" sebagai bekal masuk; tanpa bekal itu, aplikasi (game, film, iklan) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang aplikasi (game, film, iklan)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Grafika, Antarmuka, dan Multimedia, pokok ini bertumpu pada pakem motion capture merekam gerak aktor nyata dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada aplikasi (game, film, iklan) ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (dua belas prinsip animasi membuat gerak meyakinkan); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>D. Sejarah singkat pemahaman tentang aplikasi (game, film, iklan)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (game, film, iklan) secara tepat dalam rangkaian keterkaitan aplikasi (game, film, iklan) dengan bahasan lain di buku ini. Pada akhir subbab, pembaca sanggup membedakan aplikasi (game dari film dan memilih pendekatan yang tepat untuk masing-masing di dalam keterkaitan aplikasi (game, film, iklan) dengan bahasan lain di buku ini.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang aplikasi (game dalam keterkaitan aplikasi (game, film, iklan) dengan bahasan lain di buku ini</li>
    <li>Pokok film pada subbab ini</li>
    <li>Pokok iklan) pada subbab ini</li>
    <li>Kerangka: motion capture merekam gerak aktor nyata; kerangka kerja terkait: graph editor menyetel kurva interpolasi antar bingkai</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi (game, film, iklan), dibaca persis dalam pakem kelompok Animasi 3D: tweening menginterpolasi gerak antar keyframe. Pembaca dikenalkan pada kosakata pokoknya — aplikasi (game; film; iklan) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di keterkaitan aplikasi (game, film, iklan) dengan bahasan lain di buku ini, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: graph editor menyetel kurva interpolasi antar bingkai. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi (game, film, iklan).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi (game, film, iklan), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang keterkaitan aplikasi (game, film, iklan) dengan bahasan lain di buku ini yang memuat aplikasi (game: diketahui dan ditanyakan ditulis lebih dulu, pakem dua belas prinsip animasi membuat gerak meyakinkan diterapkan pada aplikasi (game, film, iklan) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi (game diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi (game, film, iklan), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini keterkaitan aplikasi (game, film, iklan) dengan bahasan lain di buku ini dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Penerapan aplikasi (game, film, iklan) pada kasus nyata") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan aplikasi (game, film, iklan)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan aplikasi (game, film, iklan) pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, aplikasi (game, film, iklan) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan aplikasi (game, film, iklan)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Grafika, Antarmuka, dan Multimedia, pokok ini bertumpu pada pakem skinning mengikat mesh ke rig lewat bobot verteks dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>E. Teknik pengukuran yang terkait dengan aplikasi (game, film, iklan)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (game, film, iklan) secara tepat dalam rangkaian keterkaitan aplikasi (game, film, iklan) dengan bahasan lain di buku ini. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil aplikasi (game dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan aplikasi (game dalam keterkaitan aplikasi (game, film, iklan) dengan bahasan lain di buku ini</li>
    <li>Pokok film pada subbab ini</li>
    <li>Pokok iklan) pada subbab ini</li>
    <li>Kerangka: skinning mengikat mesh ke rig lewat bobot verteks; dimensi hitung terkait: motion capture merekam gerak aktor nyata</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi (game, film, iklan), dibaca persis dalam pakem kelompok Animasi 3D: skinning mengikat mesh ke rig lewat bobot verteks. Pembaca dikenalkan pada kosakata pokoknya — aplikasi (game; film; iklan) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di keterkaitan aplikasi (game, film, iklan) dengan bahasan lain di buku ini, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: tweening menginterpolasi gerak antar keyframe. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi (game, film, iklan).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi (game, film, iklan), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang keterkaitan aplikasi (game, film, iklan) dengan bahasan lain di buku ini yang memuat aplikasi (game: diketahui dan ditanyakan ditulis lebih dulu, pakem pemetaan UV menentukan letak tekstur pada model diterapkan pada aplikasi (game, film, iklan) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi (game diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi (game, film, iklan), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam keterkaitan aplikasi (game, film, iklan) dengan bahasan lain di buku ini. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang aplikasi (game, film, iklan)") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam aplikasi (game, film, iklan)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang aplikasi (game, film, iklan)" sebagai bekal masuk; tanpa bekal itu, aplikasi (game, film, iklan) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam aplikasi (game, film, iklan)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Grafika, Antarmuka, dan Multimedia, pokok ini bertumpu pada pakem dua belas prinsip animasi membuat gerak meyakinkan dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada aplikasi (game, film, iklan) ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (tweening menginterpolasi gerak antar keyframe); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>F. Perbandingan dengan pendekatan lain dalam aplikasi (game, film, iklan)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (game, film, iklan) secara tepat dalam rangkaian keterkaitan aplikasi (game, film, iklan) dengan bahasan lain di buku ini. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai aplikasi (game — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam aplikasi (game dalam keterkaitan aplikasi (game, film, iklan) dengan bahasan lain di buku ini</li>
    <li>Pokok film pada subbab ini</li>
    <li>Pokok iklan) pada subbab ini</li>
    <li>Kerangka: graph editor menyetel kurva interpolasi antar bingkai; dimensi hitung terkait: motion capture merekam gerak aktor nyata</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi (game, film, iklan), dibaca persis dalam pakem kelompok Animasi 3D: dua belas prinsip animasi membuat gerak meyakinkan. Istilah penyusunnya — aplikasi (game; film; iklan) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam keterkaitan aplikasi (game, film, iklan) dengan bahasan lain di buku ini. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: skinning mengikat mesh ke rig lewat bobot verteks. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi (game, film, iklan).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi (game, film, iklan), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang keterkaitan aplikasi (game, film, iklan) dengan bahasan lain di buku ini yang memuat aplikasi (game: diketahui dan ditanyakan ditulis lebih dulu, pakem pemetaan UV menentukan letak tekstur pada model diterapkan pada aplikasi (game, film, iklan) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi (game diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi (game, film, iklan), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini keterkaitan aplikasi (game, film, iklan) dengan bahasan lain di buku ini dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan aplikasi (game, film, iklan)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan aplikasi (game, film, iklan)" sebagai bekal masuk; tanpa bekal itu, aplikasi (game, film, iklan) kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal keterkaitan aplikasi (game, film, iklan) dengan bahasan lain di buku ini untuk dipakai pada bab berikutnya, "Besaran dan hubungan kunci pada karakter animasi (walk/run cycle, idle, facial animation". Pada peta cabang Grafika, Antarmuka, dan Multimedia, pokok ini bertumpu pada pakem tweening menginterpolasi gerak antar keyframe dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 13: Besaran dan hubungan kunci pada karakter animasi (walk/run cycle, idle, facial animation</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Character Animation: Walk Cycle dan Facial" (Bidang Ilmu Komputer, cabang Grafika, Antarmuka, dan Multimedia, kelompok Animasi 3D). Isi bab bergerak melalui mekanisme karakter animasi (walk/run cycle, idle, facial animation langkah demi langkah; Bukti, data, dan contoh pendukung karakter animasi (walk/run cycle, idle, facial animation; Batas keabsahan dan kegagalan model karakter animasi (walk/run cycle, idle, facial animation; Salah tafsir yang lazim mengenai karakter animasi (walk/run cycle, idle, facial animation. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan besaran dan hubungan kunci pada karakter animasi (walk/run cycle, idle, facial animation sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Mekanisme karakter animasi (walk/run cycle, idle, facial animation langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan karakter animasi (walk/run cycle, idle, facial animation secara tepat dalam rangkaian besaran dan hubungan kunci pada karakter animasi (walk/run cycle, idle, facial animation. Pada akhir subbab, pembaca sanggup membedakan karakter animasi (walk/run cycle dari idle dan memilih pendekatan yang tepat untuk masing-masing di dalam besaran dan hubungan kunci pada karakter animasi (walk/run cycle, idle, facial animation.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme karakter animasi (walk/run cycle dalam besaran dan hubungan kunci pada karakter animasi (walk/run cycle, idle, facial animation</li>
    <li>Pokok idle pada subbab ini</li>
    <li>Pokok facial animation langkah demi langkah pada subbab ini</li>
    <li>Kerangka: graph editor menyetel kurva interpolasi antar bingkai; kerangka kerja terkait: motion capture merekam gerak aktor nyata</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: karakter animasi (walk/run cycle, idle, facial animation dipahami mengikuti pakem kelompok Animasi 3D — dua belas prinsip animasi membuat gerak meyakinkan. Unsur istilah yang menyusunnya (karakter animasi (walk/run cycle; idle; facial animation) diurai lebih dulu, sebab kekeliruan pada besaran dan hubungan kunci pada karakter animasi (walk/run cycle, idle, facial animation umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada karakter animasi (walk/run cycle, idle, facial animation bertumpu pada pakem kelompok ini: motion capture merekam gerak aktor nyata. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal karakter animasi (walk/run cycle, idle, facial animation dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi besaran dan hubungan kunci pada karakter animasi (walk/run cycle, idle, facial animation diambil kasus yang memuat karakter animasi (walk/run cycle, lalu karakter animasi (walk/run cycle, idle, facial animation dikerjakan mengikuti pakem tweening menginterpolasi gerak antar keyframe sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data karakter animasi (walk/run cycle dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga karakter animasi (walk/run cycle, idle, facial animation harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam besaran dan hubungan kunci pada karakter animasi (walk/run cycle, idle, facial animation. Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung karakter animasi (walk/run cycle, idle, facial animation") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, karakter animasi (walk/run cycle, idle, facial animation meletakkan bekal bagi seluruh rangkaian besaran dan hubungan kunci pada karakter animasi (walk/run cycle, idle, facial animation. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung karakter animasi (walk/run cycle, idle, facial animation", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Grafika, Antarmuka, dan Multimedia, subbab ini menempati simpul yang menghubungkan besaran dan hubungan kunci pada karakter animasi (walk/run cycle, idle, facial animation dengan pakem skinning mengikat mesh ke rig lewat bobot verteks; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada karakter animasi (walk/run cycle, idle, facial animation, kekeliruan khas pembaca adalah tertukar antara karakter animasi (walk/run cycle dan idle, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung karakter animasi (walk/run cycle, idle, facial animation</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan karakter animasi (walk/run cycle, idle, facial animation secara tepat dalam rangkaian besaran dan hubungan kunci pada karakter animasi (walk/run cycle, idle, facial animation. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok karakter animasi (walk/run cycle tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam besaran dan hubungan kunci pada karakter animasi (walk/run cycle, idle, facial animation</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung karakter animasi (walk/run cycle pada subbab ini</li>
    <li>Kerangka: dua belas prinsip animasi membuat gerak meyakinkan; dimensi hitung terkait: skinning mengikat mesh ke rig lewat bobot verteks</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah karakter animasi (walk/run cycle, idle, facial animation, dibaca persis dalam pakem kelompok Animasi 3D: dua belas prinsip animasi membuat gerak meyakinkan. Unsur istilah yang menyusunnya (karakter animasi (walk/run cycle; idle; facial animation) diurai lebih dulu, sebab kekeliruan pada besaran dan hubungan kunci pada karakter animasi (walk/run cycle, idle, facial animation umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: tweening menginterpolasi gerak antar keyframe. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks karakter animasi (walk/run cycle, idle, facial animation.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada karakter animasi (walk/run cycle, idle, facial animation, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang besaran dan hubungan kunci pada karakter animasi (walk/run cycle, idle, facial animation yang memuat karakter animasi (walk/run cycle: diketahui dan ditanyakan ditulis lebih dulu, pakem graph editor menyetel kurva interpolasi antar bingkai diterapkan pada karakter animasi (walk/run cycle, idle, facial animation baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada karakter animasi (walk/run cycle diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada karakter animasi (walk/run cycle, idle, facial animation, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam besaran dan hubungan kunci pada karakter animasi (walk/run cycle, idle, facial animation. Ruang subbab sebelumnya ("Mekanisme karakter animasi (walk/run cycle, idle, facial animation langkah demi langkah") dan subbab berikutnya ("Batas keabsahan dan kegagalan model karakter animasi (walk/run cycle, idle, facial animation") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme karakter animasi (walk/run cycle, idle, facial animation langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, karakter animasi (walk/run cycle, idle, facial animation kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model karakter animasi (walk/run cycle, idle, facial animation", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Grafika, Antarmuka, dan Multimedia, pokok ini bertumpu pada pakem motion capture merekam gerak aktor nyata dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>C. Batas keabsahan dan kegagalan model karakter animasi (walk/run cycle, idle, facial animation</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan karakter animasi (walk/run cycle, idle, facial animation secara tepat dalam rangkaian besaran dan hubungan kunci pada karakter animasi (walk/run cycle, idle, facial animation. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok karakter animasi (walk/run cycle tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam besaran dan hubungan kunci pada karakter animasi (walk/run cycle, idle, facial animation</li>
    <li>Pokok kegagalan model karakter animasi (walk/run cycle pada subbab ini</li>
    <li>Pokok idle pada subbab ini</li>
    <li>Kerangka: dua belas prinsip animasi membuat gerak meyakinkan; kerangka kerja terkait: tweening menginterpolasi gerak antar keyframe</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah karakter animasi (walk/run cycle, idle, facial animation, dibaca persis dalam pakem kelompok Animasi 3D: dua belas prinsip animasi membuat gerak meyakinkan. Unsur istilah yang menyusunnya (karakter animasi (walk/run cycle; idle; facial animation) diurai lebih dulu, sebab kekeliruan pada besaran dan hubungan kunci pada karakter animasi (walk/run cycle, idle, facial animation umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: skinning mengikat mesh ke rig lewat bobot verteks. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks karakter animasi (walk/run cycle, idle, facial animation.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada karakter animasi (walk/run cycle, idle, facial animation, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang besaran dan hubungan kunci pada karakter animasi (walk/run cycle, idle, facial animation yang memuat karakter animasi (walk/run cycle: diketahui dan ditanyakan ditulis lebih dulu, pakem pemetaan UV menentukan letak tekstur pada model diterapkan pada karakter animasi (walk/run cycle, idle, facial animation baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada karakter animasi (walk/run cycle diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada karakter animasi (walk/run cycle, idle, facial animation, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam besaran dan hubungan kunci pada karakter animasi (walk/run cycle, idle, facial animation. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung karakter animasi (walk/run cycle, idle, facial animation") dan subbab berikutnya ("Salah tafsir yang lazim mengenai karakter animasi (walk/run cycle, idle, facial animation") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung karakter animasi (walk/run cycle, idle, facial animation" sebagai bekal masuk; tanpa bekal itu, karakter animasi (walk/run cycle, idle, facial animation kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai karakter animasi (walk/run cycle, idle, facial animation", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Grafika, Antarmuka, dan Multimedia, pokok ini bertumpu pada pakem motion capture merekam gerak aktor nyata dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>D. Salah tafsir yang lazim mengenai karakter animasi (walk/run cycle, idle, facial animation</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan karakter animasi (walk/run cycle, idle, facial animation secara tepat dalam rangkaian besaran dan hubungan kunci pada karakter animasi (walk/run cycle, idle, facial animation. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil karakter animasi (walk/run cycle dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai karakter animasi (walk/run cycle dalam besaran dan hubungan kunci pada karakter animasi (walk/run cycle, idle, facial animation</li>
    <li>Pokok idle pada subbab ini</li>
    <li>Pokok facial animation pada subbab ini</li>
    <li>Kerangka: dua belas prinsip animasi membuat gerak meyakinkan; dimensi hitung terkait: skinning mengikat mesh ke rig lewat bobot verteks</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti karakter animasi (walk/run cycle, idle, facial animation sebagaimana dirumuskan pakem kelompok Animasi 3D: dua belas prinsip animasi membuat gerak meyakinkan. Unsur istilah yang menyusunnya (karakter animasi (walk/run cycle; idle; facial animation) diurai lebih dulu, sebab kekeliruan pada besaran dan hubungan kunci pada karakter animasi (walk/run cycle, idle, facial animation umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur karakter animasi (walk/run cycle, idle, facial animation diringkas oleh pakem kelompok berikut: motion capture merekam gerak aktor nyata. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi karakter animasi (walk/run cycle, idle, facial animation pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus karakter animasi (walk/run cycle dari awal sampai akhir: rumusan soal, penerapan pakem skinning mengikat mesh ke rig lewat bobot verteks pada karakter animasi (walk/run cycle, idle, facial animation, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data karakter animasi (walk/run cycle yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang karakter animasi (walk/run cycle, idle, facial animation dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam besaran dan hubungan kunci pada karakter animasi (walk/run cycle, idle, facial animation. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model karakter animasi (walk/run cycle, idle, facial animation") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan karakter animasi (walk/run cycle, idle, facial animation") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model karakter animasi (walk/run cycle, idle, facial animation" sebagai bekal masuk; tanpa bekal itu, karakter animasi (walk/run cycle, idle, facial animation kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan karakter animasi (walk/run cycle, idle, facial animation", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Grafika, Antarmuka, dan Multimedia ditopang oleh pakem pemetaan UV menentukan letak tekstur pada model; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil karakter animasi (walk/run cycle, idle, facial animation sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada karakter animasi (walk/run cycle, idle, facial animation rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam besaran dan hubungan kunci pada karakter animasi (walk/run cycle, idle, facial animation. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem motion capture merekam gerak aktor nyata, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>E. Teknik pengukuran yang terkait dengan karakter animasi (walk/run cycle, idle, facial animation</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan karakter animasi (walk/run cycle, idle, facial animation secara tepat dalam rangkaian besaran dan hubungan kunci pada karakter animasi (walk/run cycle, idle, facial animation. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil karakter animasi (walk/run cycle dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan karakter animasi (walk/run cycle dalam besaran dan hubungan kunci pada karakter animasi (walk/run cycle, idle, facial animation</li>
    <li>Pokok idle pada subbab ini</li>
    <li>Pokok facial animation pada subbab ini</li>
    <li>Kerangka: graph editor menyetel kurva interpolasi antar bingkai; kerangka kerja terkait: tweening menginterpolasi gerak antar keyframe</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah karakter animasi (walk/run cycle, idle, facial animation, dibaca persis dalam pakem kelompok Animasi 3D: dua belas prinsip animasi membuat gerak meyakinkan. Unsur istilah yang menyusunnya (karakter animasi (walk/run cycle; idle; facial animation) diurai lebih dulu, sebab kekeliruan pada besaran dan hubungan kunci pada karakter animasi (walk/run cycle, idle, facial animation umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: graph editor menyetel kurva interpolasi antar bingkai. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks karakter animasi (walk/run cycle, idle, facial animation.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada karakter animasi (walk/run cycle, idle, facial animation, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang besaran dan hubungan kunci pada karakter animasi (walk/run cycle, idle, facial animation yang memuat karakter animasi (walk/run cycle: diketahui dan ditanyakan ditulis lebih dulu, pakem motion capture merekam gerak aktor nyata diterapkan pada karakter animasi (walk/run cycle, idle, facial animation baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada karakter animasi (walk/run cycle diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada karakter animasi (walk/run cycle, idle, facial animation, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini besaran dan hubungan kunci pada karakter animasi (walk/run cycle, idle, facial animation dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai karakter animasi (walk/run cycle, idle, facial animation") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam karakter animasi (walk/run cycle, idle, facial animation") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai karakter animasi (walk/run cycle, idle, facial animation" sebagai bekal masuk; tanpa bekal itu, karakter animasi (walk/run cycle, idle, facial animation kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam karakter animasi (walk/run cycle, idle, facial animation", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Grafika, Antarmuka, dan Multimedia, pokok ini bertumpu pada pakem tweening menginterpolasi gerak antar keyframe dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada karakter animasi (walk/run cycle, idle, facial animation ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (graph editor menyetel kurva interpolasi antar bingkai); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>F. Perbandingan dengan pendekatan lain dalam karakter animasi (walk/run cycle, idle, facial animation</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan karakter animasi (walk/run cycle, idle, facial animation secara tepat dalam rangkaian besaran dan hubungan kunci pada karakter animasi (walk/run cycle, idle, facial animation. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil karakter animasi (walk/run cycle dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam karakter animasi (walk/run cycle dalam besaran dan hubungan kunci pada karakter animasi (walk/run cycle, idle, facial animation</li>
    <li>Pokok idle pada subbab ini</li>
    <li>Pokok facial animation pada subbab ini</li>
    <li>Kerangka: pemetaan UV menentukan letak tekstur pada model; dimensi hitung terkait: tweening menginterpolasi gerak antar keyframe</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: karakter animasi (walk/run cycle, idle, facial animation dipahami mengikuti pakem kelompok Animasi 3D — dua belas prinsip animasi membuat gerak meyakinkan. Istilah penyusunnya — karakter animasi (walk/run cycle; idle; facial animation — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam besaran dan hubungan kunci pada karakter animasi (walk/run cycle, idle, facial animation. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada karakter animasi (walk/run cycle, idle, facial animation bertumpu pada pakem kelompok ini: motion capture merekam gerak aktor nyata. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal karakter animasi (walk/run cycle, idle, facial animation dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi besaran dan hubungan kunci pada karakter animasi (walk/run cycle, idle, facial animation diambil kasus yang memuat karakter animasi (walk/run cycle, lalu karakter animasi (walk/run cycle, idle, facial animation dikerjakan mengikuti pakem pemetaan UV menentukan letak tekstur pada model sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data karakter animasi (walk/run cycle dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga karakter animasi (walk/run cycle, idle, facial animation harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam besaran dan hubungan kunci pada karakter animasi (walk/run cycle, idle, facial animation. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan karakter animasi (walk/run cycle, idle, facial animation") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan karakter animasi (walk/run cycle, idle, facial animation" sebagai bekal masuk; tanpa bekal itu, karakter animasi (walk/run cycle, idle, facial animation kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal besaran dan hubungan kunci pada karakter animasi (walk/run cycle, idle, facial animation untuk dipakai pada bab berikutnya, "Studi kasus: aplikasi (game, film, iklan) pada sistem nyata". Dalam susunan cabang Grafika, Antarmuka, dan Multimedia, subbab ini menempati simpul yang menghubungkan besaran dan hubungan kunci pada karakter animasi (walk/run cycle, idle, facial animation dengan pakem tweening menginterpolasi gerak antar keyframe; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 14: Studi kasus: aplikasi (game, film, iklan) pada sistem nyata</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Character Animation: Walk Cycle dan Facial" (Bidang Ilmu Komputer, cabang Grafika, Antarmuka, dan Multimedia, kelompok Animasi 3D). Isi bab bergerak melalui pengertian aplikasi (game, film, iklan) dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar aplikasi (game, film, iklan); Bukti, data, dan contoh pendukung aplikasi (game, film, iklan); Penerapan aplikasi (game, film, iklan) pada kasus nyata. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan studi kasus: aplikasi (game, film, iklan) pada sistem nyata sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian aplikasi (game, film, iklan) dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (game, film, iklan) secara tepat dalam rangkaian studi kasus: aplikasi (game, film, iklan) pada sistem nyata. Pada akhir subbab, pembaca sanggup membedakan aplikasi (game dari film dan memilih pendekatan yang tepat untuk masing-masing di dalam studi kasus: aplikasi (game, film, iklan) pada sistem nyata.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian aplikasi (game dalam studi kasus: aplikasi (game, film, iklan) pada sistem nyata</li>
    <li>Pokok film pada subbab ini</li>
    <li>Pokok iklan) pada subbab ini</li>
    <li>Kerangka: graph editor menyetel kurva interpolasi antar bingkai; kerangka kerja terkait: motion capture merekam gerak aktor nyata</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi (game, film, iklan) dipahami mengikuti pakem kelompok Animasi 3D — motion capture merekam gerak aktor nyata. Pembaca dikenalkan pada kosakata pokoknya — aplikasi (game; film; iklan) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di studi kasus: aplikasi (game, film, iklan) pada sistem nyata, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi (game, film, iklan) bertumpu pada pakem kelompok ini: skinning mengikat mesh ke rig lewat bobot verteks. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi (game, film, iklan) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi studi kasus: aplikasi (game, film, iklan) pada sistem nyata diambil kasus yang memuat aplikasi (game, lalu aplikasi (game, film, iklan) dikerjakan mengikuti pakem tweening menginterpolasi gerak antar keyframe sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi (game dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi (game, film, iklan) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam studi kasus: aplikasi (game, film, iklan) pada sistem nyata. Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar aplikasi (game, film, iklan)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, aplikasi (game, film, iklan) meletakkan bekal bagi seluruh rangkaian studi kasus: aplikasi (game, film, iklan) pada sistem nyata. Ke depan, hasilnya diteruskan ke "Besaran penentu dan hubungan dasar aplikasi (game, film, iklan)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Grafika, Antarmuka, dan Multimedia, subbab ini menempati simpul yang menghubungkan studi kasus: aplikasi (game, film, iklan) pada sistem nyata dengan pakem dua belas prinsip animasi membuat gerak meyakinkan; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar aplikasi (game, film, iklan)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (game, film, iklan) secara tepat dalam rangkaian studi kasus: aplikasi (game, film, iklan) pada sistem nyata. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai aplikasi (game — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam studi kasus: aplikasi (game, film, iklan) pada sistem nyata</li>
    <li>Pokok hubungan dasar aplikasi (game pada subbab ini</li>
    <li>Pokok film pada subbab ini</li>
    <li>Kerangka: skinning mengikat mesh ke rig lewat bobot verteks; kerangka kerja terkait: pemetaan UV menentukan letak tekstur pada model</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi (game, film, iklan) dipahami mengikuti pakem kelompok Animasi 3D — motion capture merekam gerak aktor nyata. Pembaca dikenalkan pada kosakata pokoknya — aplikasi (game; film; iklan) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di studi kasus: aplikasi (game, film, iklan) pada sistem nyata, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi (game, film, iklan) bertumpu pada pakem kelompok ini: pemetaan UV menentukan letak tekstur pada model. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi (game, film, iklan) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi studi kasus: aplikasi (game, film, iklan) pada sistem nyata diambil kasus yang memuat aplikasi (game, lalu aplikasi (game, film, iklan) dikerjakan mengikuti pakem graph editor menyetel kurva interpolasi antar bingkai sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi (game dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi (game, film, iklan) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini studi kasus: aplikasi (game, film, iklan) pada sistem nyata dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pengertian aplikasi (game, film, iklan) dan kedudukannya dalam bab ini") dan subbab berikutnya ("Bukti, data, dan contoh pendukung aplikasi (game, film, iklan)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian aplikasi (game, film, iklan) dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, aplikasi (game, film, iklan) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung aplikasi (game, film, iklan)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Grafika, Antarmuka, dan Multimedia, subbab ini menempati simpul yang menghubungkan studi kasus: aplikasi (game, film, iklan) pada sistem nyata dengan pakem tweening menginterpolasi gerak antar keyframe; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada aplikasi (game, film, iklan), kekeliruan khas pembaca adalah tertukar antara aplikasi (game dan film, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>C. Bukti, data, dan contoh pendukung aplikasi (game, film, iklan)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (game, film, iklan) secara tepat dalam rangkaian studi kasus: aplikasi (game, film, iklan) pada sistem nyata. Pada akhir subbab, pembaca sanggup membedakan aplikasi (game dari film dan memilih pendekatan yang tepat untuk masing-masing di dalam studi kasus: aplikasi (game, film, iklan) pada sistem nyata.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam studi kasus: aplikasi (game, film, iklan) pada sistem nyata</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung aplikasi (game pada subbab ini</li>
    <li>Kerangka: motion capture merekam gerak aktor nyata; dimensi hitung terkait: graph editor menyetel kurva interpolasi antar bingkai</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi (game, film, iklan) dipahami mengikuti pakem kelompok Animasi 3D — motion capture merekam gerak aktor nyata. Pembaca dikenalkan pada kosakata pokoknya — aplikasi (game; film; iklan) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di studi kasus: aplikasi (game, film, iklan) pada sistem nyata, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi (game, film, iklan) bertumpu pada pakem kelompok ini: pemetaan UV menentukan letak tekstur pada model. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi (game, film, iklan) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi studi kasus: aplikasi (game, film, iklan) pada sistem nyata diambil kasus yang memuat aplikasi (game, lalu aplikasi (game, film, iklan) dikerjakan mengikuti pakem dua belas prinsip animasi membuat gerak meyakinkan sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi (game dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi (game, film, iklan) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam studi kasus: aplikasi (game, film, iklan) pada sistem nyata. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar aplikasi (game, film, iklan)") dan subbab berikutnya ("Penerapan aplikasi (game, film, iklan) pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar aplikasi (game, film, iklan)" sebagai bekal masuk; tanpa bekal itu, aplikasi (game, film, iklan) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan aplikasi (game, film, iklan) pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Grafika, Antarmuka, dan Multimedia, subbab ini menempati simpul yang menghubungkan studi kasus: aplikasi (game, film, iklan) pada sistem nyata dengan pakem graph editor menyetel kurva interpolasi antar bingkai; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>D. Penerapan aplikasi (game, film, iklan) pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (game, film, iklan) secara tepat dalam rangkaian studi kasus: aplikasi (game, film, iklan) pada sistem nyata. Pada akhir subbab, pembaca sanggup membedakan aplikasi (game dari film dan memilih pendekatan yang tepat untuk masing-masing di dalam studi kasus: aplikasi (game, film, iklan) pada sistem nyata.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan aplikasi (game dalam studi kasus: aplikasi (game, film, iklan) pada sistem nyata</li>
    <li>Pokok film pada subbab ini</li>
    <li>Pokok iklan) pada kasus nyata pada subbab ini</li>
    <li>Kerangka: motion capture merekam gerak aktor nyata; kerangka kerja terkait: pemetaan UV menentukan letak tekstur pada model</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi (game, film, iklan), dibaca persis dalam pakem kelompok Animasi 3D: motion capture merekam gerak aktor nyata. Unsur istilah yang menyusunnya (aplikasi (game; film; iklan)) diurai lebih dulu, sebab kekeliruan pada studi kasus: aplikasi (game, film, iklan) pada sistem nyata umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: pemetaan UV menentukan letak tekstur pada model. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi (game, film, iklan).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi (game, film, iklan), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang studi kasus: aplikasi (game, film, iklan) pada sistem nyata yang memuat aplikasi (game: diketahui dan ditanyakan ditulis lebih dulu, pakem dua belas prinsip animasi membuat gerak meyakinkan diterapkan pada aplikasi (game, film, iklan) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi (game diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi (game, film, iklan), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini studi kasus: aplikasi (game, film, iklan) pada sistem nyata dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung aplikasi (game, film, iklan)") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan aplikasi (game, film, iklan)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung aplikasi (game, film, iklan)" sebagai bekal masuk; tanpa bekal itu, aplikasi (game, film, iklan) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan aplikasi (game, film, iklan)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Grafika, Antarmuka, dan Multimedia, pokok ini bertumpu pada pakem skinning mengikat mesh ke rig lewat bobot verteks dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada aplikasi (game, film, iklan) ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (pemetaan UV menentukan letak tekstur pada model); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>E. Teknik pengukuran yang terkait dengan aplikasi (game, film, iklan)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (game, film, iklan) secara tepat dalam rangkaian studi kasus: aplikasi (game, film, iklan) pada sistem nyata. Pada akhir subbab, pembaca sanggup membedakan aplikasi (game dari film dan memilih pendekatan yang tepat untuk masing-masing di dalam studi kasus: aplikasi (game, film, iklan) pada sistem nyata.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan aplikasi (game dalam studi kasus: aplikasi (game, film, iklan) pada sistem nyata</li>
    <li>Pokok film pada subbab ini</li>
    <li>Pokok iklan) pada subbab ini</li>
    <li>Kerangka: motion capture merekam gerak aktor nyata; dimensi hitung terkait: pemetaan UV menentukan letak tekstur pada model</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aplikasi (game, film, iklan) sebagaimana dirumuskan pakem kelompok Animasi 3D: motion capture merekam gerak aktor nyata. Istilah penyusunnya — aplikasi (game; film; iklan) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam studi kasus: aplikasi (game, film, iklan) pada sistem nyata. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aplikasi (game, film, iklan) diringkas oleh pakem kelompok berikut: skinning mengikat mesh ke rig lewat bobot verteks. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aplikasi (game, film, iklan) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aplikasi (game dari awal sampai akhir: rumusan soal, penerapan pakem dua belas prinsip animasi membuat gerak meyakinkan pada aplikasi (game, film, iklan), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aplikasi (game yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aplikasi (game, film, iklan) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam studi kasus: aplikasi (game, film, iklan) pada sistem nyata. Ruang subbab sebelumnya ("Penerapan aplikasi (game, film, iklan) pada kasus nyata") dan subbab berikutnya ("Sintesis sementara mengenai aplikasi (game, film, iklan)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan aplikasi (game, film, iklan) pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, aplikasi (game, film, iklan) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai aplikasi (game, film, iklan)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Grafika, Antarmuka, dan Multimedia ditopang oleh pakem graph editor menyetel kurva interpolasi antar bingkai; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aplikasi (game, film, iklan) sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada aplikasi (game, film, iklan) rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam studi kasus: aplikasi (game, film, iklan) pada sistem nyata. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem skinning mengikat mesh ke rig lewat bobot verteks, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>F. Sintesis sementara mengenai aplikasi (game, film, iklan)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (game, film, iklan) secara tepat dalam rangkaian studi kasus: aplikasi (game, film, iklan) pada sistem nyata. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok aplikasi (game tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai aplikasi (game dalam studi kasus: aplikasi (game, film, iklan) pada sistem nyata</li>
    <li>Pokok film pada subbab ini</li>
    <li>Pokok iklan) pada subbab ini</li>
    <li>Kerangka: dua belas prinsip animasi membuat gerak meyakinkan; dimensi hitung terkait: skinning mengikat mesh ke rig lewat bobot verteks</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi (game, film, iklan), dibaca persis dalam pakem kelompok Animasi 3D: motion capture merekam gerak aktor nyata. Pembaca dikenalkan pada kosakata pokoknya — aplikasi (game; film; iklan) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di studi kasus: aplikasi (game, film, iklan) pada sistem nyata, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: tweening menginterpolasi gerak antar keyframe. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi (game, film, iklan).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi (game, film, iklan), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang studi kasus: aplikasi (game, film, iklan) pada sistem nyata yang memuat aplikasi (game: diketahui dan ditanyakan ditulis lebih dulu, pakem graph editor menyetel kurva interpolasi antar bingkai diterapkan pada aplikasi (game, film, iklan) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi (game diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi (game, film, iklan), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam studi kasus: aplikasi (game, film, iklan) pada sistem nyata. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan aplikasi (game, film, iklan)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan aplikasi (game, film, iklan)" sebagai bekal masuk; tanpa bekal itu, aplikasi (game, film, iklan) kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal studi kasus: aplikasi (game, film, iklan) pada sistem nyata untuk dipakai pada bab berikutnya, "Pertanyaan terbuka seputar aplikasi industri (Blender, Maya)". Pada peta cabang Grafika, Antarmuka, dan Multimedia, pokok ini bertumpu pada pakem skinning mengikat mesh ke rig lewat bobot verteks dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 15: Pertanyaan terbuka seputar aplikasi industri (Blender, Maya)</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Character Animation: Walk Cycle dan Facial" (Bidang Ilmu Komputer, cabang Grafika, Antarmuka, dan Multimedia, kelompok Animasi 3D). Isi bab bergerak melalui mekanisme aplikasi industri (Blender, Maya) langkah demi langkah; Bukti, data, dan contoh pendukung aplikasi industri (Blender, Maya); Penerapan aplikasi industri (Blender, Maya) pada kasus nyata; Batas keabsahan dan kegagalan model aplikasi industri (Blender, Maya). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan pertanyaan terbuka seputar aplikasi industri (Blender, Maya) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Mekanisme aplikasi industri (Blender, Maya) langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi industri (Blender, Maya) secara tepat dalam rangkaian pertanyaan terbuka seputar aplikasi industri (Blender, Maya). Pada akhir subbab, pembaca sanggup membedakan aplikasi industri (Blender dari maya) dan memilih pendekatan yang tepat untuk masing-masing di dalam pertanyaan terbuka seputar aplikasi industri (Blender, Maya).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme aplikasi industri (Blender dalam pertanyaan terbuka seputar aplikasi industri (Blender, Maya)</li>
    <li>Pokok maya) langkah demi langkah pada subbab ini</li>
    <li>Kerangka: dua belas prinsip animasi membuat gerak meyakinkan; kerangka kerja terkait: tweening menginterpolasi gerak antar keyframe</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aplikasi industri (Blender, Maya) sebagaimana dirumuskan pakem kelompok Animasi 3D: dua belas prinsip animasi membuat gerak meyakinkan. Istilah penyusunnya — aplikasi industri (Blender; maya) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam pertanyaan terbuka seputar aplikasi industri (Blender, Maya). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aplikasi industri (Blender, Maya) diringkas oleh pakem kelompok berikut: pemetaan UV menentukan letak tekstur pada model. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aplikasi industri (Blender, Maya) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aplikasi industri (Blender dari awal sampai akhir: rumusan soal, penerapan pakem motion capture merekam gerak aktor nyata pada aplikasi industri (Blender, Maya), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aplikasi industri (Blender yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aplikasi industri (Blender, Maya) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pertanyaan terbuka seputar aplikasi industri (Blender, Maya). Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung aplikasi industri (Blender, Maya)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, aplikasi industri (Blender, Maya) meletakkan bekal bagi seluruh rangkaian pertanyaan terbuka seputar aplikasi industri (Blender, Maya). Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung aplikasi industri (Blender, Maya)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Grafika, Antarmuka, dan Multimedia ditopang oleh pakem graph editor menyetel kurva interpolasi antar bingkai; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aplikasi industri (Blender, Maya) sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada aplikasi industri (Blender, Maya) rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam pertanyaan terbuka seputar aplikasi industri (Blender, Maya). Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem pemetaan UV menentukan letak tekstur pada model, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung aplikasi industri (Blender, Maya)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi industri (Blender, Maya) secara tepat dalam rangkaian pertanyaan terbuka seputar aplikasi industri (Blender, Maya). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai aplikasi industri (Blender — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam pertanyaan terbuka seputar aplikasi industri (Blender, Maya)</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung aplikasi industri (Blender pada subbab ini</li>
    <li>Kerangka: dua belas prinsip animasi membuat gerak meyakinkan; dimensi hitung terkait: motion capture merekam gerak aktor nyata</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aplikasi industri (Blender, Maya) sebagaimana dirumuskan pakem kelompok Animasi 3D: skinning mengikat mesh ke rig lewat bobot verteks. Unsur istilah yang menyusunnya (aplikasi industri (Blender; maya)) diurai lebih dulu, sebab kekeliruan pada pertanyaan terbuka seputar aplikasi industri (Blender, Maya) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aplikasi industri (Blender, Maya) diringkas oleh pakem kelompok berikut: motion capture merekam gerak aktor nyata. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aplikasi industri (Blender, Maya) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aplikasi industri (Blender dari awal sampai akhir: rumusan soal, penerapan pakem dua belas prinsip animasi membuat gerak meyakinkan pada aplikasi industri (Blender, Maya), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aplikasi industri (Blender yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aplikasi industri (Blender, Maya) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pertanyaan terbuka seputar aplikasi industri (Blender, Maya). Ruang subbab sebelumnya ("Mekanisme aplikasi industri (Blender, Maya) langkah demi langkah") dan subbab berikutnya ("Penerapan aplikasi industri (Blender, Maya) pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme aplikasi industri (Blender, Maya) langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, aplikasi industri (Blender, Maya) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan aplikasi industri (Blender, Maya) pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Grafika, Antarmuka, dan Multimedia ditopang oleh pakem pemetaan UV menentukan letak tekstur pada model; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aplikasi industri (Blender, Maya) sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>C. Penerapan aplikasi industri (Blender, Maya) pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi industri (Blender, Maya) secara tepat dalam rangkaian pertanyaan terbuka seputar aplikasi industri (Blender, Maya). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok aplikasi industri (Blender tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan aplikasi industri (Blender dalam pertanyaan terbuka seputar aplikasi industri (Blender, Maya)</li>
    <li>Pokok maya) pada kasus nyata pada subbab ini</li>
    <li>Kerangka: motion capture merekam gerak aktor nyata; dimensi hitung terkait: skinning mengikat mesh ke rig lewat bobot verteks</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi industri (Blender, Maya), dibaca persis dalam pakem kelompok Animasi 3D: skinning mengikat mesh ke rig lewat bobot verteks. Unsur istilah yang menyusunnya (aplikasi industri (Blender; maya)) diurai lebih dulu, sebab kekeliruan pada pertanyaan terbuka seputar aplikasi industri (Blender, Maya) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: dua belas prinsip animasi membuat gerak meyakinkan. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi industri (Blender, Maya).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi industri (Blender, Maya), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang pertanyaan terbuka seputar aplikasi industri (Blender, Maya) yang memuat aplikasi industri (Blender: diketahui dan ditanyakan ditulis lebih dulu, pakem pemetaan UV menentukan letak tekstur pada model diterapkan pada aplikasi industri (Blender, Maya) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi industri (Blender diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi industri (Blender, Maya), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pertanyaan terbuka seputar aplikasi industri (Blender, Maya). Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung aplikasi industri (Blender, Maya)") dan subbab berikutnya ("Batas keabsahan dan kegagalan model aplikasi industri (Blender, Maya)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung aplikasi industri (Blender, Maya)" sebagai bekal masuk; tanpa bekal itu, aplikasi industri (Blender, Maya) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model aplikasi industri (Blender, Maya)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Grafika, Antarmuka, dan Multimedia, pokok ini bertumpu pada pakem graph editor menyetel kurva interpolasi antar bingkai dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada aplikasi industri (Blender, Maya) ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (dua belas prinsip animasi membuat gerak meyakinkan); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>D. Batas keabsahan dan kegagalan model aplikasi industri (Blender, Maya)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi industri (Blender, Maya) secara tepat dalam rangkaian pertanyaan terbuka seputar aplikasi industri (Blender, Maya). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai aplikasi industri (Blender — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam pertanyaan terbuka seputar aplikasi industri (Blender, Maya)</li>
    <li>Pokok kegagalan model aplikasi industri (Blender pada subbab ini</li>
    <li>Pokok maya) pada subbab ini</li>
    <li>Kerangka: motion capture merekam gerak aktor nyata; kerangka kerja terkait: pemetaan UV menentukan letak tekstur pada model</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi industri (Blender, Maya) dipahami mengikuti pakem kelompok Animasi 3D — motion capture merekam gerak aktor nyata. Pembaca dikenalkan pada kosakata pokoknya — aplikasi industri (Blender; maya) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di pertanyaan terbuka seputar aplikasi industri (Blender, Maya), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi industri (Blender, Maya) bertumpu pada pakem kelompok ini: dua belas prinsip animasi membuat gerak meyakinkan. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi industri (Blender, Maya) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi pertanyaan terbuka seputar aplikasi industri (Blender, Maya) diambil kasus yang memuat aplikasi industri (Blender, lalu aplikasi industri (Blender, Maya) dikerjakan mengikuti pakem pemetaan UV menentukan letak tekstur pada model sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi industri (Blender dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi industri (Blender, Maya) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pertanyaan terbuka seputar aplikasi industri (Blender, Maya). Ruang subbab sebelumnya ("Penerapan aplikasi industri (Blender, Maya) pada kasus nyata") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan aplikasi industri (Blender, Maya)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan aplikasi industri (Blender, Maya) pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, aplikasi industri (Blender, Maya) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan aplikasi industri (Blender, Maya)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Grafika, Antarmuka, dan Multimedia, subbab ini menempati simpul yang menghubungkan pertanyaan terbuka seputar aplikasi industri (Blender, Maya) dengan pakem graph editor menyetel kurva interpolasi antar bingkai; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>E. Teknik pengukuran yang terkait dengan aplikasi industri (Blender, Maya)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi industri (Blender, Maya) secara tepat dalam rangkaian pertanyaan terbuka seputar aplikasi industri (Blender, Maya). Pada akhir subbab, pembaca sanggup membedakan aplikasi industri (Blender dari maya) dan memilih pendekatan yang tepat untuk masing-masing di dalam pertanyaan terbuka seputar aplikasi industri (Blender, Maya).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan aplikasi industri (Blender dalam pertanyaan terbuka seputar aplikasi industri (Blender, Maya)</li>
    <li>Pokok maya) pada subbab ini</li>
    <li>Kerangka: dua belas prinsip animasi membuat gerak meyakinkan; kerangka kerja terkait: tweening menginterpolasi gerak antar keyframe</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi industri (Blender, Maya) dipahami mengikuti pakem kelompok Animasi 3D — motion capture merekam gerak aktor nyata. Unsur istilah yang menyusunnya (aplikasi industri (Blender; maya)) diurai lebih dulu, sebab kekeliruan pada pertanyaan terbuka seputar aplikasi industri (Blender, Maya) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi industri (Blender, Maya) bertumpu pada pakem kelompok ini: graph editor menyetel kurva interpolasi antar bingkai. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi industri (Blender, Maya) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi pertanyaan terbuka seputar aplikasi industri (Blender, Maya) diambil kasus yang memuat aplikasi industri (Blender, lalu aplikasi industri (Blender, Maya) dikerjakan mengikuti pakem tweening menginterpolasi gerak antar keyframe sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi industri (Blender dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi industri (Blender, Maya) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini pertanyaan terbuka seputar aplikasi industri (Blender, Maya) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model aplikasi industri (Blender, Maya)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model aplikasi industri (Blender, Maya)" sebagai bekal masuk; tanpa bekal itu, aplikasi industri (Blender, Maya) kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal pertanyaan terbuka seputar aplikasi industri (Blender, Maya) untuk dipakai pada bab berikutnya, "Besaran dan hubungan kunci pada aplikasi industri (Blender, Maya)". Dalam susunan cabang Grafika, Antarmuka, dan Multimedia, subbab ini menempati simpul yang menghubungkan pertanyaan terbuka seputar aplikasi industri (Blender, Maya) dengan pakem pemetaan UV menentukan letak tekstur pada model; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada aplikasi industri (Blender, Maya), kekeliruan khas pembaca adalah tertukar antara aplikasi industri (Blender dan maya), serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 16: Besaran dan hubungan kunci pada aplikasi industri (Blender, Maya)</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Character Animation: Walk Cycle dan Facial" (Bidang Ilmu Komputer, cabang Grafika, Antarmuka, dan Multimedia, kelompok Animasi 3D). Isi bab bergerak melalui besaran penentu dan hubungan dasar aplikasi industri (Blender, Maya); Bukti, data, dan contoh pendukung aplikasi industri (Blender, Maya); Penerapan aplikasi industri (Blender, Maya) pada kasus nyata; Salah tafsir yang lazim mengenai aplikasi industri (Blender, Maya). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan besaran dan hubungan kunci pada aplikasi industri (Blender, Maya) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar aplikasi industri (Blender, Maya)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi industri (Blender, Maya) secara tepat dalam rangkaian besaran dan hubungan kunci pada aplikasi industri (Blender, Maya). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil aplikasi industri (Blender dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam besaran dan hubungan kunci pada aplikasi industri (Blender, Maya)</li>
    <li>Pokok hubungan dasar aplikasi industri (Blender pada subbab ini</li>
    <li>Pokok maya) pada subbab ini</li>
    <li>Kerangka: skinning mengikat mesh ke rig lewat bobot verteks; dimensi hitung terkait: tweening menginterpolasi gerak antar keyframe</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi industri (Blender, Maya) dipahami mengikuti pakem kelompok Animasi 3D — dua belas prinsip animasi membuat gerak meyakinkan. Pembaca dikenalkan pada kosakata pokoknya — aplikasi industri (Blender; maya) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di besaran dan hubungan kunci pada aplikasi industri (Blender, Maya), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi industri (Blender, Maya) bertumpu pada pakem kelompok ini: tweening menginterpolasi gerak antar keyframe. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi industri (Blender, Maya) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi besaran dan hubungan kunci pada aplikasi industri (Blender, Maya) diambil kasus yang memuat aplikasi industri (Blender, lalu aplikasi industri (Blender, Maya) dikerjakan mengikuti pakem graph editor menyetel kurva interpolasi antar bingkai sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi industri (Blender dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi industri (Blender, Maya) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini besaran dan hubungan kunci pada aplikasi industri (Blender, Maya) dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung aplikasi industri (Blender, Maya)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, aplikasi industri (Blender, Maya) meletakkan bekal bagi seluruh rangkaian besaran dan hubungan kunci pada aplikasi industri (Blender, Maya). Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung aplikasi industri (Blender, Maya)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Grafika, Antarmuka, dan Multimedia, subbab ini menempati simpul yang menghubungkan besaran dan hubungan kunci pada aplikasi industri (Blender, Maya) dengan pakem motion capture merekam gerak aktor nyata; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada aplikasi industri (Blender, Maya), kekeliruan khas pembaca adalah tertukar antara aplikasi industri (Blender dan maya), serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung aplikasi industri (Blender, Maya)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi industri (Blender, Maya) secara tepat dalam rangkaian besaran dan hubungan kunci pada aplikasi industri (Blender, Maya). Pada akhir subbab, pembaca sanggup membedakan aplikasi industri (Blender dari maya) dan memilih pendekatan yang tepat untuk masing-masing di dalam besaran dan hubungan kunci pada aplikasi industri (Blender, Maya).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam besaran dan hubungan kunci pada aplikasi industri (Blender, Maya)</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung aplikasi industri (Blender pada subbab ini</li>
    <li>Kerangka: dua belas prinsip animasi membuat gerak meyakinkan; dimensi hitung terkait: tweening menginterpolasi gerak antar keyframe</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi industri (Blender, Maya) dipahami mengikuti pakem kelompok Animasi 3D — skinning mengikat mesh ke rig lewat bobot verteks. Pembaca dikenalkan pada kosakata pokoknya — aplikasi industri (Blender; maya) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di besaran dan hubungan kunci pada aplikasi industri (Blender, Maya), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi industri (Blender, Maya) bertumpu pada pakem kelompok ini: motion capture merekam gerak aktor nyata. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi industri (Blender, Maya) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi besaran dan hubungan kunci pada aplikasi industri (Blender, Maya) diambil kasus yang memuat aplikasi industri (Blender, lalu aplikasi industri (Blender, Maya) dikerjakan mengikuti pakem pemetaan UV menentukan letak tekstur pada model sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi industri (Blender dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi industri (Blender, Maya) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam besaran dan hubungan kunci pada aplikasi industri (Blender, Maya). Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar aplikasi industri (Blender, Maya)") dan subbab berikutnya ("Penerapan aplikasi industri (Blender, Maya) pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar aplikasi industri (Blender, Maya)" sebagai bekal masuk; tanpa bekal itu, aplikasi industri (Blender, Maya) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan aplikasi industri (Blender, Maya) pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Grafika, Antarmuka, dan Multimedia, subbab ini menempati simpul yang menghubungkan besaran dan hubungan kunci pada aplikasi industri (Blender, Maya) dengan pakem graph editor menyetel kurva interpolasi antar bingkai; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>C. Penerapan aplikasi industri (Blender, Maya) pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi industri (Blender, Maya) secara tepat dalam rangkaian besaran dan hubungan kunci pada aplikasi industri (Blender, Maya). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil aplikasi industri (Blender dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan aplikasi industri (Blender dalam besaran dan hubungan kunci pada aplikasi industri (Blender, Maya)</li>
    <li>Pokok maya) pada kasus nyata pada subbab ini</li>
    <li>Kerangka: pemetaan UV menentukan letak tekstur pada model; kerangka kerja terkait: graph editor menyetel kurva interpolasi antar bingkai</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi industri (Blender, Maya) dipahami mengikuti pakem kelompok Animasi 3D — graph editor menyetel kurva interpolasi antar bingkai. Unsur istilah yang menyusunnya (aplikasi industri (Blender; maya)) diurai lebih dulu, sebab kekeliruan pada besaran dan hubungan kunci pada aplikasi industri (Blender, Maya) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi industri (Blender, Maya) bertumpu pada pakem kelompok ini: skinning mengikat mesh ke rig lewat bobot verteks. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi industri (Blender, Maya) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi besaran dan hubungan kunci pada aplikasi industri (Blender, Maya) diambil kasus yang memuat aplikasi industri (Blender, lalu aplikasi industri (Blender, Maya) dikerjakan mengikuti pakem pemetaan UV menentukan letak tekstur pada model sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi industri (Blender dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi industri (Blender, Maya) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini besaran dan hubungan kunci pada aplikasi industri (Blender, Maya) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung aplikasi industri (Blender, Maya)") dan subbab berikutnya ("Salah tafsir yang lazim mengenai aplikasi industri (Blender, Maya)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung aplikasi industri (Blender, Maya)" sebagai bekal masuk; tanpa bekal itu, aplikasi industri (Blender, Maya) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai aplikasi industri (Blender, Maya)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Grafika, Antarmuka, dan Multimedia, subbab ini menempati simpul yang menghubungkan besaran dan hubungan kunci pada aplikasi industri (Blender, Maya) dengan pakem dua belas prinsip animasi membuat gerak meyakinkan; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada aplikasi industri (Blender, Maya), kekeliruan khas pembaca adalah tertukar antara aplikasi industri (Blender dan maya), serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>D. Salah tafsir yang lazim mengenai aplikasi industri (Blender, Maya)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi industri (Blender, Maya) secara tepat dalam rangkaian besaran dan hubungan kunci pada aplikasi industri (Blender, Maya). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai aplikasi industri (Blender — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai aplikasi industri (Blender dalam besaran dan hubungan kunci pada aplikasi industri (Blender, Maya)</li>
    <li>Pokok maya) pada subbab ini</li>
    <li>Kerangka: tweening menginterpolasi gerak antar keyframe; kerangka kerja terkait: graph editor menyetel kurva interpolasi antar bingkai</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aplikasi industri (Blender, Maya) sebagaimana dirumuskan pakem kelompok Animasi 3D: graph editor menyetel kurva interpolasi antar bingkai. Unsur istilah yang menyusunnya (aplikasi industri (Blender; maya)) diurai lebih dulu, sebab kekeliruan pada besaran dan hubungan kunci pada aplikasi industri (Blender, Maya) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aplikasi industri (Blender, Maya) diringkas oleh pakem kelompok berikut: dua belas prinsip animasi membuat gerak meyakinkan. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aplikasi industri (Blender, Maya) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aplikasi industri (Blender dari awal sampai akhir: rumusan soal, penerapan pakem pemetaan UV menentukan letak tekstur pada model pada aplikasi industri (Blender, Maya), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aplikasi industri (Blender yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aplikasi industri (Blender, Maya) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam besaran dan hubungan kunci pada aplikasi industri (Blender, Maya). Ruang subbab sebelumnya ("Penerapan aplikasi industri (Blender, Maya) pada kasus nyata") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan aplikasi industri (Blender, Maya)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan aplikasi industri (Blender, Maya) pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, aplikasi industri (Blender, Maya) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan aplikasi industri (Blender, Maya)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Grafika, Antarmuka, dan Multimedia ditopang oleh pakem motion capture merekam gerak aktor nyata; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aplikasi industri (Blender, Maya) sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada aplikasi industri (Blender, Maya) rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam besaran dan hubungan kunci pada aplikasi industri (Blender, Maya). Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem dua belas prinsip animasi membuat gerak meyakinkan, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>E. Teknik pengukuran yang terkait dengan aplikasi industri (Blender, Maya)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi industri (Blender, Maya) secara tepat dalam rangkaian besaran dan hubungan kunci pada aplikasi industri (Blender, Maya). Pada akhir subbab, pembaca sanggup membedakan aplikasi industri (Blender dari maya) dan memilih pendekatan yang tepat untuk masing-masing di dalam besaran dan hubungan kunci pada aplikasi industri (Blender, Maya).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan aplikasi industri (Blender dalam besaran dan hubungan kunci pada aplikasi industri (Blender, Maya)</li>
    <li>Pokok maya) pada subbab ini</li>
    <li>Kerangka: pemetaan UV menentukan letak tekstur pada model; kerangka kerja terkait: motion capture merekam gerak aktor nyata</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi industri (Blender, Maya) dipahami mengikuti pakem kelompok Animasi 3D — tweening menginterpolasi gerak antar keyframe. Istilah penyusunnya — aplikasi industri (Blender; maya) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam besaran dan hubungan kunci pada aplikasi industri (Blender, Maya). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi industri (Blender, Maya) bertumpu pada pakem kelompok ini: pemetaan UV menentukan letak tekstur pada model. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi industri (Blender, Maya) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi besaran dan hubungan kunci pada aplikasi industri (Blender, Maya) diambil kasus yang memuat aplikasi industri (Blender, lalu aplikasi industri (Blender, Maya) dikerjakan mengikuti pakem dua belas prinsip animasi membuat gerak meyakinkan sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi industri (Blender dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi industri (Blender, Maya) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam besaran dan hubungan kunci pada aplikasi industri (Blender, Maya). Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai aplikasi industri (Blender, Maya)") dan subbab berikutnya ("Sintesis sementara mengenai aplikasi industri (Blender, Maya)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai aplikasi industri (Blender, Maya)" sebagai bekal masuk; tanpa bekal itu, aplikasi industri (Blender, Maya) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai aplikasi industri (Blender, Maya)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Grafika, Antarmuka, dan Multimedia, subbab ini menempati simpul yang menghubungkan besaran dan hubungan kunci pada aplikasi industri (Blender, Maya) dengan pakem skinning mengikat mesh ke rig lewat bobot verteks; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada aplikasi industri (Blender, Maya), kekeliruan khas pembaca adalah tertukar antara aplikasi industri (Blender dan maya), serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>F. Sintesis sementara mengenai aplikasi industri (Blender, Maya)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi industri (Blender, Maya) secara tepat dalam rangkaian besaran dan hubungan kunci pada aplikasi industri (Blender, Maya). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok aplikasi industri (Blender tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai aplikasi industri (Blender dalam besaran dan hubungan kunci pada aplikasi industri (Blender, Maya)</li>
    <li>Pokok maya) pada subbab ini</li>
    <li>Kerangka: graph editor menyetel kurva interpolasi antar bingkai; dimensi hitung terkait: tweening menginterpolasi gerak antar keyframe</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi industri (Blender, Maya), dibaca persis dalam pakem kelompok Animasi 3D: graph editor menyetel kurva interpolasi antar bingkai. Istilah penyusunnya — aplikasi industri (Blender; maya) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam besaran dan hubungan kunci pada aplikasi industri (Blender, Maya). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: tweening menginterpolasi gerak antar keyframe. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi industri (Blender, Maya).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi industri (Blender, Maya), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang besaran dan hubungan kunci pada aplikasi industri (Blender, Maya) yang memuat aplikasi industri (Blender: diketahui dan ditanyakan ditulis lebih dulu, pakem motion capture merekam gerak aktor nyata diterapkan pada aplikasi industri (Blender, Maya) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi industri (Blender diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi industri (Blender, Maya), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini besaran dan hubungan kunci pada aplikasi industri (Blender, Maya) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan aplikasi industri (Blender, Maya)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan aplikasi industri (Blender, Maya)" sebagai bekal masuk; tanpa bekal itu, aplikasi industri (Blender, Maya) kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal besaran dan hubungan kunci pada aplikasi industri (Blender, Maya) untuk dipakai pada bab berikutnya, "Bukti dan data mengenai aplikasi industri (Blender, Maya)". Pada peta cabang Grafika, Antarmuka, dan Multimedia, pokok ini bertumpu pada pakem skinning mengikat mesh ke rig lewat bobot verteks dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 17: Bukti dan data mengenai aplikasi industri (Blender, Maya)</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Character Animation: Walk Cycle dan Facial" (Bidang Ilmu Komputer, cabang Grafika, Antarmuka, dan Multimedia, kelompok Animasi 3D). Isi bab bergerak melalui pengertian aplikasi industri (Blender, Maya) dan kedudukannya dalam bab ini; Mekanisme aplikasi industri (Blender, Maya) langkah demi langkah; Bukti, data, dan contoh pendukung aplikasi industri (Blender, Maya); Penerapan aplikasi industri (Blender, Maya) pada kasus nyata. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan bukti dan data mengenai aplikasi industri (Blender, Maya) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian aplikasi industri (Blender, Maya) dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi industri (Blender, Maya) secara tepat dalam rangkaian bukti dan data mengenai aplikasi industri (Blender, Maya). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai aplikasi industri (Blender — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian aplikasi industri (Blender dalam bukti dan data mengenai aplikasi industri (Blender, Maya)</li>
    <li>Pokok maya) pada subbab ini</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: tweening menginterpolasi gerak antar keyframe; dimensi hitung terkait: dua belas prinsip animasi membuat gerak meyakinkan</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi industri (Blender, Maya), dibaca persis dalam pakem kelompok Animasi 3D: skinning mengikat mesh ke rig lewat bobot verteks. Pembaca dikenalkan pada kosakata pokoknya — aplikasi industri (Blender; maya) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di bukti dan data mengenai aplikasi industri (Blender, Maya), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: graph editor menyetel kurva interpolasi antar bingkai. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi industri (Blender, Maya).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi industri (Blender, Maya), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang bukti dan data mengenai aplikasi industri (Blender, Maya) yang memuat aplikasi industri (Blender: diketahui dan ditanyakan ditulis lebih dulu, pakem motion capture merekam gerak aktor nyata diterapkan pada aplikasi industri (Blender, Maya) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi industri (Blender diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi industri (Blender, Maya), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini bukti dan data mengenai aplikasi industri (Blender, Maya) dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Mekanisme aplikasi industri (Blender, Maya) langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, aplikasi industri (Blender, Maya) meletakkan bekal bagi seluruh rangkaian bukti dan data mengenai aplikasi industri (Blender, Maya). Ke depan, hasilnya diteruskan ke "Mekanisme aplikasi industri (Blender, Maya) langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Grafika, Antarmuka, dan Multimedia, pokok ini bertumpu pada pakem tweening menginterpolasi gerak antar keyframe dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>B. Mekanisme aplikasi industri (Blender, Maya) langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi industri (Blender, Maya) secara tepat dalam rangkaian bukti dan data mengenai aplikasi industri (Blender, Maya). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok aplikasi industri (Blender tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme aplikasi industri (Blender dalam bukti dan data mengenai aplikasi industri (Blender, Maya)</li>
    <li>Pokok maya) langkah demi langkah pada subbab ini</li>
    <li>Kerangka: pemetaan UV menentukan letak tekstur pada model; dimensi hitung terkait: tweening menginterpolasi gerak antar keyframe</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aplikasi industri (Blender, Maya) sebagaimana dirumuskan pakem kelompok Animasi 3D: graph editor menyetel kurva interpolasi antar bingkai. Unsur istilah yang menyusunnya (aplikasi industri (Blender; maya)) diurai lebih dulu, sebab kekeliruan pada bukti dan data mengenai aplikasi industri (Blender, Maya) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aplikasi industri (Blender, Maya) diringkas oleh pakem kelompok berikut: motion capture merekam gerak aktor nyata. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aplikasi industri (Blender, Maya) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aplikasi industri (Blender dari awal sampai akhir: rumusan soal, penerapan pakem pemetaan UV menentukan letak tekstur pada model pada aplikasi industri (Blender, Maya), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aplikasi industri (Blender yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aplikasi industri (Blender, Maya) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam bukti dan data mengenai aplikasi industri (Blender, Maya). Ruang subbab sebelumnya ("Pengertian aplikasi industri (Blender, Maya) dan kedudukannya dalam bab ini") dan subbab berikutnya ("Bukti, data, dan contoh pendukung aplikasi industri (Blender, Maya)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian aplikasi industri (Blender, Maya) dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, aplikasi industri (Blender, Maya) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung aplikasi industri (Blender, Maya)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Grafika, Antarmuka, dan Multimedia ditopang oleh pakem tweening menginterpolasi gerak antar keyframe; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aplikasi industri (Blender, Maya) sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada aplikasi industri (Blender, Maya) rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam bukti dan data mengenai aplikasi industri (Blender, Maya). Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem motion capture merekam gerak aktor nyata, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>C. Bukti, data, dan contoh pendukung aplikasi industri (Blender, Maya)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi industri (Blender, Maya) secara tepat dalam rangkaian bukti dan data mengenai aplikasi industri (Blender, Maya). Pada akhir subbab, pembaca sanggup membedakan aplikasi industri (Blender dari maya) dan memilih pendekatan yang tepat untuk masing-masing di dalam bukti dan data mengenai aplikasi industri (Blender, Maya).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam bukti dan data mengenai aplikasi industri (Blender, Maya)</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung aplikasi industri (Blender pada subbab ini</li>
    <li>Kerangka: tweening menginterpolasi gerak antar keyframe; dimensi hitung terkait: pemetaan UV menentukan letak tekstur pada model</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi industri (Blender, Maya) dipahami mengikuti pakem kelompok Animasi 3D — motion capture merekam gerak aktor nyata. Pembaca dikenalkan pada kosakata pokoknya — aplikasi industri (Blender; maya) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di bukti dan data mengenai aplikasi industri (Blender, Maya), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi industri (Blender, Maya) bertumpu pada pakem kelompok ini: tweening menginterpolasi gerak antar keyframe. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi industri (Blender, Maya) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi bukti dan data mengenai aplikasi industri (Blender, Maya) diambil kasus yang memuat aplikasi industri (Blender, lalu aplikasi industri (Blender, Maya) dikerjakan mengikuti pakem dua belas prinsip animasi membuat gerak meyakinkan sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi industri (Blender dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi industri (Blender, Maya) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini bukti dan data mengenai aplikasi industri (Blender, Maya) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Mekanisme aplikasi industri (Blender, Maya) langkah demi langkah") dan subbab berikutnya ("Penerapan aplikasi industri (Blender, Maya) pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme aplikasi industri (Blender, Maya) langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, aplikasi industri (Blender, Maya) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan aplikasi industri (Blender, Maya) pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Grafika, Antarmuka, dan Multimedia, subbab ini menempati simpul yang menghubungkan bukti dan data mengenai aplikasi industri (Blender, Maya) dengan pakem skinning mengikat mesh ke rig lewat bobot verteks; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>D. Penerapan aplikasi industri (Blender, Maya) pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi industri (Blender, Maya) secara tepat dalam rangkaian bukti dan data mengenai aplikasi industri (Blender, Maya). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok aplikasi industri (Blender tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan aplikasi industri (Blender dalam bukti dan data mengenai aplikasi industri (Blender, Maya)</li>
    <li>Pokok maya) pada kasus nyata pada subbab ini</li>
    <li>Kerangka: tweening menginterpolasi gerak antar keyframe; kerangka kerja terkait: skinning mengikat mesh ke rig lewat bobot verteks</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi industri (Blender, Maya), dibaca persis dalam pakem kelompok Animasi 3D: motion capture merekam gerak aktor nyata. Pembaca dikenalkan pada kosakata pokoknya — aplikasi industri (Blender; maya) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di bukti dan data mengenai aplikasi industri (Blender, Maya), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: pemetaan UV menentukan letak tekstur pada model. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi industri (Blender, Maya).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi industri (Blender, Maya), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang bukti dan data mengenai aplikasi industri (Blender, Maya) yang memuat aplikasi industri (Blender: diketahui dan ditanyakan ditulis lebih dulu, pakem dua belas prinsip animasi membuat gerak meyakinkan diterapkan pada aplikasi industri (Blender, Maya) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi industri (Blender diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi industri (Blender, Maya), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini bukti dan data mengenai aplikasi industri (Blender, Maya) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung aplikasi industri (Blender, Maya)") dan subbab berikutnya ("Batas keabsahan dan kegagalan model aplikasi industri (Blender, Maya)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung aplikasi industri (Blender, Maya)" sebagai bekal masuk; tanpa bekal itu, aplikasi industri (Blender, Maya) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model aplikasi industri (Blender, Maya)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Grafika, Antarmuka, dan Multimedia, pokok ini bertumpu pada pakem skinning mengikat mesh ke rig lewat bobot verteks dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada aplikasi industri (Blender, Maya) ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (pemetaan UV menentukan letak tekstur pada model); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>E. Batas keabsahan dan kegagalan model aplikasi industri (Blender, Maya)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi industri (Blender, Maya) secara tepat dalam rangkaian bukti dan data mengenai aplikasi industri (Blender, Maya). Pada akhir subbab, pembaca sanggup membedakan aplikasi industri (Blender dari maya) dan memilih pendekatan yang tepat untuk masing-masing di dalam bukti dan data mengenai aplikasi industri (Blender, Maya).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam bukti dan data mengenai aplikasi industri (Blender, Maya)</li>
    <li>Pokok kegagalan model aplikasi industri (Blender pada subbab ini</li>
    <li>Pokok maya) pada subbab ini</li>
    <li>Kerangka: pemetaan UV menentukan letak tekstur pada model; kerangka kerja terkait: graph editor menyetel kurva interpolasi antar bingkai</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi industri (Blender, Maya) dipahami mengikuti pakem kelompok Animasi 3D — tweening menginterpolasi gerak antar keyframe. Unsur istilah yang menyusunnya (aplikasi industri (Blender; maya)) diurai lebih dulu, sebab kekeliruan pada bukti dan data mengenai aplikasi industri (Blender, Maya) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi industri (Blender, Maya) bertumpu pada pakem kelompok ini: dua belas prinsip animasi membuat gerak meyakinkan. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi industri (Blender, Maya) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi bukti dan data mengenai aplikasi industri (Blender, Maya) diambil kasus yang memuat aplikasi industri (Blender, lalu aplikasi industri (Blender, Maya) dikerjakan mengikuti pakem pemetaan UV menentukan letak tekstur pada model sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi industri (Blender dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi industri (Blender, Maya) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam bukti dan data mengenai aplikasi industri (Blender, Maya). Ruang subbab sebelumnya ("Penerapan aplikasi industri (Blender, Maya) pada kasus nyata") dan subbab berikutnya ("Pertanyaan terbuka terkait aplikasi industri (Blender, Maya)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan aplikasi industri (Blender, Maya) pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, aplikasi industri (Blender, Maya) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait aplikasi industri (Blender, Maya)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Grafika, Antarmuka, dan Multimedia, subbab ini menempati simpul yang menghubungkan bukti dan data mengenai aplikasi industri (Blender, Maya) dengan pakem graph editor menyetel kurva interpolasi antar bingkai; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>F. Pertanyaan terbuka terkait aplikasi industri (Blender, Maya)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi industri (Blender, Maya) secara tepat dalam rangkaian bukti dan data mengenai aplikasi industri (Blender, Maya). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil aplikasi industri (Blender dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait aplikasi industri (Blender dalam bukti dan data mengenai aplikasi industri (Blender, Maya)</li>
    <li>Pokok maya) pada subbab ini</li>
    <li>Kerangka: dua belas prinsip animasi membuat gerak meyakinkan; dimensi hitung terkait: tweening menginterpolasi gerak antar keyframe</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aplikasi industri (Blender, Maya) sebagaimana dirumuskan pakem kelompok Animasi 3D: dua belas prinsip animasi membuat gerak meyakinkan. Pembaca dikenalkan pada kosakata pokoknya — aplikasi industri (Blender; maya) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di bukti dan data mengenai aplikasi industri (Blender, Maya), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aplikasi industri (Blender, Maya) diringkas oleh pakem kelompok berikut: skinning mengikat mesh ke rig lewat bobot verteks. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aplikasi industri (Blender, Maya) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aplikasi industri (Blender dari awal sampai akhir: rumusan soal, penerapan pakem graph editor menyetel kurva interpolasi antar bingkai pada aplikasi industri (Blender, Maya), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aplikasi industri (Blender yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aplikasi industri (Blender, Maya) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini bukti dan data mengenai aplikasi industri (Blender, Maya) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model aplikasi industri (Blender, Maya)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model aplikasi industri (Blender, Maya)" sebagai bekal masuk; tanpa bekal itu, aplikasi industri (Blender, Maya) kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal bukti dan data mengenai aplikasi industri (Blender, Maya) untuk dipakai pada bab berikutnya, "Bukti dan data mengenai aplikasi (game, film, iklan)". Kedudukan subbab ini pada cabang Grafika, Antarmuka, dan Multimedia ditopang oleh pakem pemetaan UV menentukan letak tekstur pada model; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aplikasi industri (Blender, Maya) sebagai bahan mentahnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 18: Bukti dan data mengenai aplikasi (game, film, iklan)</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Character Animation: Walk Cycle dan Facial" (Bidang Ilmu Komputer, cabang Grafika, Antarmuka, dan Multimedia, kelompok Animasi 3D). Isi bab bergerak melalui pengertian aplikasi (game, film, iklan) dan kedudukannya dalam bab ini; Bukti, data, dan contoh pendukung aplikasi (game, film, iklan); Salah tafsir yang lazim mengenai aplikasi (game, film, iklan); Sejarah singkat pemahaman tentang aplikasi (game, film, iklan). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan bukti dan data mengenai aplikasi (game, film, iklan) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian aplikasi (game, film, iklan) dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (game, film, iklan) secara tepat dalam rangkaian bukti dan data mengenai aplikasi (game, film, iklan). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok aplikasi (game tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian aplikasi (game dalam bukti dan data mengenai aplikasi (game, film, iklan)</li>
    <li>Pokok film pada subbab ini</li>
    <li>Pokok iklan) pada subbab ini</li>
    <li>Kerangka: dua belas prinsip animasi membuat gerak meyakinkan; kerangka kerja terkait: tweening menginterpolasi gerak antar keyframe</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi (game, film, iklan), dibaca persis dalam pakem kelompok Animasi 3D: dua belas prinsip animasi membuat gerak meyakinkan. Istilah penyusunnya — aplikasi (game; film; iklan) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam bukti dan data mengenai aplikasi (game, film, iklan). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: skinning mengikat mesh ke rig lewat bobot verteks. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi (game, film, iklan).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi (game, film, iklan), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang bukti dan data mengenai aplikasi (game, film, iklan) yang memuat aplikasi (game: diketahui dan ditanyakan ditulis lebih dulu, pakem pemetaan UV menentukan letak tekstur pada model diterapkan pada aplikasi (game, film, iklan) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi (game diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi (game, film, iklan), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam bukti dan data mengenai aplikasi (game, film, iklan). Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung aplikasi (game, film, iklan)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, aplikasi (game, film, iklan) meletakkan bekal bagi seluruh rangkaian bukti dan data mengenai aplikasi (game, film, iklan). Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung aplikasi (game, film, iklan)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Grafika, Antarmuka, dan Multimedia, pokok ini bertumpu pada pakem graph editor menyetel kurva interpolasi antar bingkai dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung aplikasi (game, film, iklan)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (game, film, iklan) secara tepat dalam rangkaian bukti dan data mengenai aplikasi (game, film, iklan). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai aplikasi (game — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam bukti dan data mengenai aplikasi (game, film, iklan)</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung aplikasi (game pada subbab ini</li>
    <li>Kerangka: motion capture merekam gerak aktor nyata; kerangka kerja terkait: graph editor menyetel kurva interpolasi antar bingkai</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi (game, film, iklan), dibaca persis dalam pakem kelompok Animasi 3D: pemetaan UV menentukan letak tekstur pada model. Pembaca dikenalkan pada kosakata pokoknya — aplikasi (game; film; iklan) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di bukti dan data mengenai aplikasi (game, film, iklan), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: graph editor menyetel kurva interpolasi antar bingkai. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi (game, film, iklan).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi (game, film, iklan), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang bukti dan data mengenai aplikasi (game, film, iklan) yang memuat aplikasi (game: diketahui dan ditanyakan ditulis lebih dulu, pakem dua belas prinsip animasi membuat gerak meyakinkan diterapkan pada aplikasi (game, film, iklan) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi (game diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi (game, film, iklan), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini bukti dan data mengenai aplikasi (game, film, iklan) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pengertian aplikasi (game, film, iklan) dan kedudukannya dalam bab ini") dan subbab berikutnya ("Salah tafsir yang lazim mengenai aplikasi (game, film, iklan)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian aplikasi (game, film, iklan) dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, aplikasi (game, film, iklan) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai aplikasi (game, film, iklan)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Grafika, Antarmuka, dan Multimedia, pokok ini bertumpu pada pakem tweening menginterpolasi gerak antar keyframe dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>C. Salah tafsir yang lazim mengenai aplikasi (game, film, iklan)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (game, film, iklan) secara tepat dalam rangkaian bukti dan data mengenai aplikasi (game, film, iklan). Pada akhir subbab, pembaca sanggup membedakan aplikasi (game dari film dan memilih pendekatan yang tepat untuk masing-masing di dalam bukti dan data mengenai aplikasi (game, film, iklan).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai aplikasi (game dalam bukti dan data mengenai aplikasi (game, film, iklan)</li>
    <li>Pokok film pada subbab ini</li>
    <li>Pokok iklan) pada subbab ini</li>
    <li>Kerangka: dua belas prinsip animasi membuat gerak meyakinkan; kerangka kerja terkait: skinning mengikat mesh ke rig lewat bobot verteks</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi (game, film, iklan) dipahami mengikuti pakem kelompok Animasi 3D — pemetaan UV menentukan letak tekstur pada model. Unsur istilah yang menyusunnya (aplikasi (game; film; iklan)) diurai lebih dulu, sebab kekeliruan pada bukti dan data mengenai aplikasi (game, film, iklan) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi (game, film, iklan) bertumpu pada pakem kelompok ini: dua belas prinsip animasi membuat gerak meyakinkan. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi (game, film, iklan) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi bukti dan data mengenai aplikasi (game, film, iklan) diambil kasus yang memuat aplikasi (game, lalu aplikasi (game, film, iklan) dikerjakan mengikuti pakem skinning mengikat mesh ke rig lewat bobot verteks sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi (game dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi (game, film, iklan) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini bukti dan data mengenai aplikasi (game, film, iklan) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung aplikasi (game, film, iklan)") dan subbab berikutnya ("Sejarah singkat pemahaman tentang aplikasi (game, film, iklan)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung aplikasi (game, film, iklan)" sebagai bekal masuk; tanpa bekal itu, aplikasi (game, film, iklan) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang aplikasi (game, film, iklan)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Grafika, Antarmuka, dan Multimedia, subbab ini menempati simpul yang menghubungkan bukti dan data mengenai aplikasi (game, film, iklan) dengan pakem graph editor menyetel kurva interpolasi antar bingkai; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada aplikasi (game, film, iklan), kekeliruan khas pembaca adalah tertukar antara aplikasi (game dan film, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>D. Sejarah singkat pemahaman tentang aplikasi (game, film, iklan)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (game, film, iklan) secara tepat dalam rangkaian bukti dan data mengenai aplikasi (game, film, iklan). Pada akhir subbab, pembaca sanggup membedakan aplikasi (game dari film dan memilih pendekatan yang tepat untuk masing-masing di dalam bukti dan data mengenai aplikasi (game, film, iklan).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang aplikasi (game dalam bukti dan data mengenai aplikasi (game, film, iklan)</li>
    <li>Pokok film pada subbab ini</li>
    <li>Pokok iklan) pada subbab ini</li>
    <li>Kerangka: graph editor menyetel kurva interpolasi antar bingkai; dimensi hitung terkait: motion capture merekam gerak aktor nyata</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aplikasi (game, film, iklan) sebagaimana dirumuskan pakem kelompok Animasi 3D: motion capture merekam gerak aktor nyata. Pembaca dikenalkan pada kosakata pokoknya — aplikasi (game; film; iklan) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di bukti dan data mengenai aplikasi (game, film, iklan), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aplikasi (game, film, iklan) diringkas oleh pakem kelompok berikut: skinning mengikat mesh ke rig lewat bobot verteks. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aplikasi (game, film, iklan) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aplikasi (game dari awal sampai akhir: rumusan soal, penerapan pakem pemetaan UV menentukan letak tekstur pada model pada aplikasi (game, film, iklan), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aplikasi (game yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aplikasi (game, film, iklan) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam bukti dan data mengenai aplikasi (game, film, iklan). Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai aplikasi (game, film, iklan)") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan aplikasi (game, film, iklan)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai aplikasi (game, film, iklan)" sebagai bekal masuk; tanpa bekal itu, aplikasi (game, film, iklan) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan aplikasi (game, film, iklan)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Grafika, Antarmuka, dan Multimedia ditopang oleh pakem tweening menginterpolasi gerak antar keyframe; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aplikasi (game, film, iklan) sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>E. Teknik pengukuran yang terkait dengan aplikasi (game, film, iklan)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (game, film, iklan) secara tepat dalam rangkaian bukti dan data mengenai aplikasi (game, film, iklan). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai aplikasi (game — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan aplikasi (game dalam bukti dan data mengenai aplikasi (game, film, iklan)</li>
    <li>Pokok film pada subbab ini</li>
    <li>Pokok iklan) pada subbab ini</li>
    <li>Kerangka: pemetaan UV menentukan letak tekstur pada model; kerangka kerja terkait: skinning mengikat mesh ke rig lewat bobot verteks</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi (game, film, iklan) dipahami mengikuti pakem kelompok Animasi 3D — dua belas prinsip animasi membuat gerak meyakinkan. Unsur istilah yang menyusunnya (aplikasi (game; film; iklan)) diurai lebih dulu, sebab kekeliruan pada bukti dan data mengenai aplikasi (game, film, iklan) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi (game, film, iklan) bertumpu pada pakem kelompok ini: skinning mengikat mesh ke rig lewat bobot verteks. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi (game, film, iklan) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi bukti dan data mengenai aplikasi (game, film, iklan) diambil kasus yang memuat aplikasi (game, lalu aplikasi (game, film, iklan) dikerjakan mengikuti pakem tweening menginterpolasi gerak antar keyframe sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi (game dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi (game, film, iklan) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam bukti dan data mengenai aplikasi (game, film, iklan). Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang aplikasi (game, film, iklan)") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam aplikasi (game, film, iklan)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang aplikasi (game, film, iklan)" sebagai bekal masuk; tanpa bekal itu, aplikasi (game, film, iklan) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam aplikasi (game, film, iklan)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Grafika, Antarmuka, dan Multimedia, subbab ini menempati simpul yang menghubungkan bukti dan data mengenai aplikasi (game, film, iklan) dengan pakem motion capture merekam gerak aktor nyata; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada aplikasi (game, film, iklan), kekeliruan khas pembaca adalah tertukar antara aplikasi (game dan film, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>F. Perbandingan dengan pendekatan lain dalam aplikasi (game, film, iklan)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (game, film, iklan) secara tepat dalam rangkaian bukti dan data mengenai aplikasi (game, film, iklan). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai aplikasi (game — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam aplikasi (game dalam bukti dan data mengenai aplikasi (game, film, iklan)</li>
    <li>Pokok film pada subbab ini</li>
    <li>Pokok iklan) pada subbab ini</li>
    <li>Kerangka: motion capture merekam gerak aktor nyata; kerangka kerja terkait: graph editor menyetel kurva interpolasi antar bingkai</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi (game, film, iklan), dibaca persis dalam pakem kelompok Animasi 3D: tweening menginterpolasi gerak antar keyframe. Istilah penyusunnya — aplikasi (game; film; iklan) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam bukti dan data mengenai aplikasi (game, film, iklan). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: motion capture merekam gerak aktor nyata. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi (game, film, iklan).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi (game, film, iklan), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang bukti dan data mengenai aplikasi (game, film, iklan) yang memuat aplikasi (game: diketahui dan ditanyakan ditulis lebih dulu, pakem pemetaan UV menentukan letak tekstur pada model diterapkan pada aplikasi (game, film, iklan) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi (game diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi (game, film, iklan), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam bukti dan data mengenai aplikasi (game, film, iklan). Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan aplikasi (game, film, iklan)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan aplikasi (game, film, iklan)" sebagai bekal masuk; tanpa bekal itu, aplikasi (game, film, iklan) kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal bukti dan data mengenai aplikasi (game, film, iklan) untuk dipakai pada bab berikutnya, "Sintesis dan pertanyaan terbuka: character Animation: Walk Cycle dan Facial". Pada peta cabang Grafika, Antarmuka, dan Multimedia, pokok ini bertumpu pada pakem graph editor menyetel kurva interpolasi antar bingkai dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 19: Sintesis dan pertanyaan terbuka: character Animation: Walk Cycle dan Facial</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Character Animation: Walk Cycle dan Facial" (Bidang Ilmu Komputer, cabang Grafika, Antarmuka, dan Multimedia, kelompok Animasi 3D). Isi bab bergerak melalui besaran penentu dan hubungan dasar sintesis dan pertanyaan terbuka buku ini; Mekanisme sintesis dan pertanyaan terbuka buku ini langkah demi langkah; Batas keabsahan dan kegagalan model sintesis dan pertanyaan terbuka buku ini; Salah tafsir yang lazim mengenai sintesis dan pertanyaan terbuka buku ini. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan sintesis dan pertanyaan terbuka: character Animation: Walk Cycle dan Facial sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar sintesis dan pertanyaan terbuka buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: character Animation: Walk Cycle dan Facial. Pada akhir subbab, pembaca sanggup membedakan sintesis dari pertanyaan terbuka buku ini dan memilih pendekatan yang tepat untuk masing-masing di dalam sintesis dan pertanyaan terbuka: character Animation: Walk Cycle dan Facial.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam sintesis dan pertanyaan terbuka: character Animation: Walk Cycle dan Facial</li>
    <li>Pokok hubungan dasar sintesis pada subbab ini</li>
    <li>Pokok pertanyaan terbuka buku ini pada subbab ini</li>
    <li>Kerangka: tweening menginterpolasi gerak antar keyframe; dimensi hitung terkait: graph editor menyetel kurva interpolasi antar bingkai</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti sintesis dan pertanyaan terbuka buku ini sebagaimana dirumuskan pakem kelompok Animasi 3D: tweening menginterpolasi gerak antar keyframe. Pembaca dikenalkan pada kosakata pokoknya — sintesis; pertanyaan terbuka buku ini — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di sintesis dan pertanyaan terbuka: character Animation: Walk Cycle dan Facial, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur sintesis dan pertanyaan terbuka buku ini diringkas oleh pakem kelompok berikut: pemetaan UV menentukan letak tekstur pada model. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi sintesis dan pertanyaan terbuka buku ini pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus sintesis dari awal sampai akhir: rumusan soal, penerapan pakem skinning mengikat mesh ke rig lewat bobot verteks pada sintesis dan pertanyaan terbuka buku ini, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data sintesis yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang sintesis dan pertanyaan terbuka buku ini dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam sintesis dan pertanyaan terbuka: character Animation: Walk Cycle dan Facial. Ruang subbab berikutnya ("Mekanisme sintesis dan pertanyaan terbuka buku ini langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, sintesis dan pertanyaan terbuka buku ini meletakkan bekal bagi seluruh rangkaian sintesis dan pertanyaan terbuka: character Animation: Walk Cycle dan Facial. Ke depan, hasilnya diteruskan ke "Mekanisme sintesis dan pertanyaan terbuka buku ini langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Grafika, Antarmuka, dan Multimedia ditopang oleh pakem dua belas prinsip animasi membuat gerak meyakinkan; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil sintesis dan pertanyaan terbuka buku ini sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada sintesis dan pertanyaan terbuka buku ini rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam sintesis dan pertanyaan terbuka: character Animation: Walk Cycle dan Facial. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem pemetaan UV menentukan letak tekstur pada model, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>B. Mekanisme sintesis dan pertanyaan terbuka buku ini langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: character Animation: Walk Cycle dan Facial. Pada akhir subbab, pembaca sanggup membedakan sintesis dari pertanyaan terbuka buku ini dan memilih pendekatan yang tepat untuk masing-masing di dalam sintesis dan pertanyaan terbuka: character Animation: Walk Cycle dan Facial.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme sintesis dalam sintesis dan pertanyaan terbuka: character Animation: Walk Cycle dan Facial</li>
    <li>Pokok pertanyaan terbuka buku ini langkah demi langkah pada subbab ini</li>
    <li>Kerangka: graph editor menyetel kurva interpolasi antar bingkai; dimensi hitung terkait: tweening menginterpolasi gerak antar keyframe</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah sintesis dan pertanyaan terbuka buku ini, dibaca persis dalam pakem kelompok Animasi 3D: graph editor menyetel kurva interpolasi antar bingkai. Istilah penyusunnya — sintesis; pertanyaan terbuka buku ini — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam sintesis dan pertanyaan terbuka: character Animation: Walk Cycle dan Facial. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: pemetaan UV menentukan letak tekstur pada model. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks sintesis dan pertanyaan terbuka buku ini.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada sintesis dan pertanyaan terbuka buku ini, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang sintesis dan pertanyaan terbuka: character Animation: Walk Cycle dan Facial yang memuat sintesis: diketahui dan ditanyakan ditulis lebih dulu, pakem motion capture merekam gerak aktor nyata diterapkan pada sintesis dan pertanyaan terbuka buku ini baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada sintesis diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada sintesis dan pertanyaan terbuka buku ini, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini sintesis dan pertanyaan terbuka: character Animation: Walk Cycle dan Facial dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar sintesis dan pertanyaan terbuka buku ini") dan subbab berikutnya ("Batas keabsahan dan kegagalan model sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar sintesis dan pertanyaan terbuka buku ini" sebagai bekal masuk; tanpa bekal itu, sintesis dan pertanyaan terbuka buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model sintesis dan pertanyaan terbuka buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Grafika, Antarmuka, dan Multimedia, pokok ini bertumpu pada pakem skinning mengikat mesh ke rig lewat bobot verteks dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada sintesis dan pertanyaan terbuka buku ini ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (pemetaan UV menentukan letak tekstur pada model); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>C. Batas keabsahan dan kegagalan model sintesis dan pertanyaan terbuka buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: character Animation: Walk Cycle dan Facial. Pada akhir subbab, pembaca sanggup membedakan sintesis dari pertanyaan terbuka buku ini dan memilih pendekatan yang tepat untuk masing-masing di dalam sintesis dan pertanyaan terbuka: character Animation: Walk Cycle dan Facial.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam sintesis dan pertanyaan terbuka: character Animation: Walk Cycle dan Facial</li>
    <li>Pokok kegagalan model sintesis pada subbab ini</li>
    <li>Pokok pertanyaan terbuka buku ini pada subbab ini</li>
    <li>Kerangka: pemetaan UV menentukan letak tekstur pada model; kerangka kerja terkait: skinning mengikat mesh ke rig lewat bobot verteks</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: sintesis dan pertanyaan terbuka buku ini dipahami mengikuti pakem kelompok Animasi 3D — tweening menginterpolasi gerak antar keyframe. Unsur istilah yang menyusunnya (sintesis; pertanyaan terbuka buku ini) diurai lebih dulu, sebab kekeliruan pada sintesis dan pertanyaan terbuka: character Animation: Walk Cycle dan Facial umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada sintesis dan pertanyaan terbuka buku ini bertumpu pada pakem kelompok ini: skinning mengikat mesh ke rig lewat bobot verteks. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal sintesis dan pertanyaan terbuka buku ini dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi sintesis dan pertanyaan terbuka: character Animation: Walk Cycle dan Facial diambil kasus yang memuat sintesis, lalu sintesis dan pertanyaan terbuka buku ini dikerjakan mengikuti pakem dua belas prinsip animasi membuat gerak meyakinkan sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data sintesis dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga sintesis dan pertanyaan terbuka buku ini harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam sintesis dan pertanyaan terbuka: character Animation: Walk Cycle dan Facial. Ruang subbab sebelumnya ("Mekanisme sintesis dan pertanyaan terbuka buku ini langkah demi langkah") dan subbab berikutnya ("Salah tafsir yang lazim mengenai sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme sintesis dan pertanyaan terbuka buku ini langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, sintesis dan pertanyaan terbuka buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai sintesis dan pertanyaan terbuka buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Grafika, Antarmuka, dan Multimedia, subbab ini menempati simpul yang menghubungkan sintesis dan pertanyaan terbuka: character Animation: Walk Cycle dan Facial dengan pakem graph editor menyetel kurva interpolasi antar bingkai; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>D. Salah tafsir yang lazim mengenai sintesis dan pertanyaan terbuka buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: character Animation: Walk Cycle dan Facial. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil sintesis dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai sintesis dalam sintesis dan pertanyaan terbuka: character Animation: Walk Cycle dan Facial</li>
    <li>Pokok pertanyaan terbuka buku ini pada subbab ini</li>
    <li>Kerangka: skinning mengikat mesh ke rig lewat bobot verteks; kerangka kerja terkait: dua belas prinsip animasi membuat gerak meyakinkan</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah sintesis dan pertanyaan terbuka buku ini, dibaca persis dalam pakem kelompok Animasi 3D: skinning mengikat mesh ke rig lewat bobot verteks. Unsur istilah yang menyusunnya (sintesis; pertanyaan terbuka buku ini) diurai lebih dulu, sebab kekeliruan pada sintesis dan pertanyaan terbuka: character Animation: Walk Cycle dan Facial umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: graph editor menyetel kurva interpolasi antar bingkai. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks sintesis dan pertanyaan terbuka buku ini.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada sintesis dan pertanyaan terbuka buku ini, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang sintesis dan pertanyaan terbuka: character Animation: Walk Cycle dan Facial yang memuat sintesis: diketahui dan ditanyakan ditulis lebih dulu, pakem dua belas prinsip animasi membuat gerak meyakinkan diterapkan pada sintesis dan pertanyaan terbuka buku ini baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada sintesis diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada sintesis dan pertanyaan terbuka buku ini, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam sintesis dan pertanyaan terbuka: character Animation: Walk Cycle dan Facial. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model sintesis dan pertanyaan terbuka buku ini") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model sintesis dan pertanyaan terbuka buku ini" sebagai bekal masuk; tanpa bekal itu, sintesis dan pertanyaan terbuka buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan sintesis dan pertanyaan terbuka buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Grafika, Antarmuka, dan Multimedia, pokok ini bertumpu pada pakem pemetaan UV menentukan letak tekstur pada model dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada sintesis dan pertanyaan terbuka buku ini ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (graph editor menyetel kurva interpolasi antar bingkai); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>E. Teknik pengukuran yang terkait dengan sintesis dan pertanyaan terbuka buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: character Animation: Walk Cycle dan Facial. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai sintesis — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan sintesis dalam sintesis dan pertanyaan terbuka: character Animation: Walk Cycle dan Facial</li>
    <li>Pokok pertanyaan terbuka buku ini pada subbab ini</li>
    <li>Kerangka: pemetaan UV menentukan letak tekstur pada model; kerangka kerja terkait: dua belas prinsip animasi membuat gerak meyakinkan</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti sintesis dan pertanyaan terbuka buku ini sebagaimana dirumuskan pakem kelompok Animasi 3D: skinning mengikat mesh ke rig lewat bobot verteks. Pembaca dikenalkan pada kosakata pokoknya — sintesis; pertanyaan terbuka buku ini — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di sintesis dan pertanyaan terbuka: character Animation: Walk Cycle dan Facial, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur sintesis dan pertanyaan terbuka buku ini diringkas oleh pakem kelompok berikut: tweening menginterpolasi gerak antar keyframe. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi sintesis dan pertanyaan terbuka buku ini pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus sintesis dari awal sampai akhir: rumusan soal, penerapan pakem pemetaan UV menentukan letak tekstur pada model pada sintesis dan pertanyaan terbuka buku ini, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data sintesis yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang sintesis dan pertanyaan terbuka buku ini dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam sintesis dan pertanyaan terbuka: character Animation: Walk Cycle dan Facial. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai sintesis dan pertanyaan terbuka buku ini") dan subbab berikutnya ("Sintesis sementara mengenai sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai sintesis dan pertanyaan terbuka buku ini" sebagai bekal masuk; tanpa bekal itu, sintesis dan pertanyaan terbuka buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai sintesis dan pertanyaan terbuka buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Grafika, Antarmuka, dan Multimedia ditopang oleh pakem dua belas prinsip animasi membuat gerak meyakinkan; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil sintesis dan pertanyaan terbuka buku ini sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada sintesis dan pertanyaan terbuka buku ini rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam sintesis dan pertanyaan terbuka: character Animation: Walk Cycle dan Facial. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem tweening menginterpolasi gerak antar keyframe, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>F. Sintesis sementara mengenai sintesis dan pertanyaan terbuka buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: character Animation: Walk Cycle dan Facial. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil sintesis dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai sintesis dalam sintesis dan pertanyaan terbuka: character Animation: Walk Cycle dan Facial</li>
    <li>Pokok pertanyaan terbuka buku ini pada subbab ini</li>
    <li>Kerangka: tweening menginterpolasi gerak antar keyframe; kerangka kerja terkait: dua belas prinsip animasi membuat gerak meyakinkan</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti sintesis dan pertanyaan terbuka buku ini sebagaimana dirumuskan pakem kelompok Animasi 3D: pemetaan UV menentukan letak tekstur pada model. Pembaca dikenalkan pada kosakata pokoknya — sintesis; pertanyaan terbuka buku ini — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di sintesis dan pertanyaan terbuka: character Animation: Walk Cycle dan Facial, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur sintesis dan pertanyaan terbuka buku ini diringkas oleh pakem kelompok berikut: motion capture merekam gerak aktor nyata. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi sintesis dan pertanyaan terbuka buku ini pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus sintesis dari awal sampai akhir: rumusan soal, penerapan pakem graph editor menyetel kurva interpolasi antar bingkai pada sintesis dan pertanyaan terbuka buku ini, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data sintesis yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang sintesis dan pertanyaan terbuka buku ini dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam sintesis dan pertanyaan terbuka: character Animation: Walk Cycle dan Facial. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan sintesis dan pertanyaan terbuka buku ini" sebagai bekal masuk; tanpa bekal itu, sintesis dan pertanyaan terbuka buku ini kehilangan titik berangkatnya. Sebagai subbab penutup, pokok ini menjadi bekal akhir buku dan jembatan ke buku lain dalam kelompok Animasi 3D. Kedudukan subbab ini pada cabang Grafika, Antarmuka, dan Multimedia ditopang oleh pakem skinning mengikat mesh ke rig lewat bobot verteks; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil sintesis dan pertanyaan terbuka buku ini sebagai bahan mentahnya.</p>

  </details>

</details>
