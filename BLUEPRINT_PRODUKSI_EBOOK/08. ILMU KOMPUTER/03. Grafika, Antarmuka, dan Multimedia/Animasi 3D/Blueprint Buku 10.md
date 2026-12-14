<h1>Motion Capture: Mocap dan Retargeting</h1>

<h2>Daftar Bab Buku 10</h2>

<p><strong>Batas Cakupan:</strong> Motion capture (optical, inertial, video-based; retargeting; cleanup); aplikasi (film, game); aplikasi industri (Jakarta studio). TIDAK membahas animasi manual (dibahas di Buku 07)</p>

<details>
<summary><h2>Bab 1: Peta dan kedudukan bahasan: motion Capture: Mocap dan Retargeting</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Motion Capture: Mocap dan Retargeting" (Bidang Ilmu Komputer, cabang Grafika, Antarmuka, dan Multimedia, kelompok Animasi 3D). Isi bab bergerak melalui pengertian peta dan kedudukan bahasan buku ini dan kedudukannya dalam bab ini; Mekanisme peta dan kedudukan bahasan buku ini langkah demi langkah; Bukti, data, dan contoh pendukung peta dan kedudukan bahasan buku ini; Penerapan peta dan kedudukan bahasan buku ini pada kasus nyata. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan peta dan kedudukan bahasan: motion Capture: Mocap dan Retargeting sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian peta dan kedudukan bahasan buku ini dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: motion Capture: Mocap dan Retargeting. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil peta dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian peta dalam peta dan kedudukan bahasan: motion Capture: Mocap dan Retargeting</li>
    <li>Pokok kedudukan bahasan buku ini pada subbab ini</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: dua belas prinsip animasi membuat gerak meyakinkan; kerangka kerja terkait: pemetaan UV menentukan letak tekstur pada model</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti peta dan kedudukan bahasan buku ini sebagaimana dirumuskan pakem kelompok Animasi 3D: motion capture merekam gerak aktor nyata. Unsur istilah yang menyusunnya (peta; kedudukan bahasan buku ini) diurai lebih dulu, sebab kekeliruan pada peta dan kedudukan bahasan: motion Capture: Mocap dan Retargeting umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur peta dan kedudukan bahasan buku ini diringkas oleh pakem kelompok berikut: graph editor menyetel kurva interpolasi antar bingkai. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi peta dan kedudukan bahasan buku ini pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus peta dari awal sampai akhir: rumusan soal, penerapan pakem tweening menginterpolasi gerak antar keyframe pada peta dan kedudukan bahasan buku ini, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data peta yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang peta dan kedudukan bahasan buku ini dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam peta dan kedudukan bahasan: motion Capture: Mocap dan Retargeting. Ruang subbab berikutnya ("Mekanisme peta dan kedudukan bahasan buku ini langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, peta dan kedudukan bahasan buku ini meletakkan bekal bagi seluruh rangkaian peta dan kedudukan bahasan: motion Capture: Mocap dan Retargeting. Ke depan, hasilnya diteruskan ke "Mekanisme peta dan kedudukan bahasan buku ini langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Grafika, Antarmuka, dan Multimedia ditopang oleh pakem dua belas prinsip animasi membuat gerak meyakinkan; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil peta dan kedudukan bahasan buku ini sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>B. Mekanisme peta dan kedudukan bahasan buku ini langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: motion Capture: Mocap dan Retargeting. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai peta — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme peta dalam peta dan kedudukan bahasan: motion Capture: Mocap dan Retargeting</li>
    <li>Pokok kedudukan bahasan buku ini langkah demi langkah pada subbab ini</li>
    <li>Kerangka: dua belas prinsip animasi membuat gerak meyakinkan; dimensi hitung terkait: tweening menginterpolasi gerak antar keyframe</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: peta dan kedudukan bahasan buku ini dipahami mengikuti pakem kelompok Animasi 3D — motion capture merekam gerak aktor nyata. Pembaca dikenalkan pada kosakata pokoknya — peta; kedudukan bahasan buku ini — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di peta dan kedudukan bahasan: motion Capture: Mocap dan Retargeting, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada peta dan kedudukan bahasan buku ini bertumpu pada pakem kelompok ini: pemetaan UV menentukan letak tekstur pada model. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal peta dan kedudukan bahasan buku ini dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi peta dan kedudukan bahasan: motion Capture: Mocap dan Retargeting diambil kasus yang memuat peta, lalu peta dan kedudukan bahasan buku ini dikerjakan mengikuti pakem skinning mengikat mesh ke rig lewat bobot verteks sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data peta dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga peta dan kedudukan bahasan buku ini harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam peta dan kedudukan bahasan: motion Capture: Mocap dan Retargeting. Ruang subbab sebelumnya ("Pengertian peta dan kedudukan bahasan buku ini dan kedudukannya dalam bab ini") dan subbab berikutnya ("Bukti, data, dan contoh pendukung peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian peta dan kedudukan bahasan buku ini dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, peta dan kedudukan bahasan buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung peta dan kedudukan bahasan buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Grafika, Antarmuka, dan Multimedia, subbab ini menempati simpul yang menghubungkan peta dan kedudukan bahasan: motion Capture: Mocap dan Retargeting dengan pakem graph editor menyetel kurva interpolasi antar bingkai; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada peta dan kedudukan bahasan buku ini, kekeliruan khas pembaca adalah tertukar antara peta dan kedudukan bahasan buku ini, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>C. Bukti, data, dan contoh pendukung peta dan kedudukan bahasan buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: motion Capture: Mocap dan Retargeting. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai peta — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam peta dan kedudukan bahasan: motion Capture: Mocap dan Retargeting</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung peta pada subbab ini</li>
    <li>Kerangka: dua belas prinsip animasi membuat gerak meyakinkan; kerangka kerja terkait: graph editor menyetel kurva interpolasi antar bingkai</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah peta dan kedudukan bahasan buku ini, dibaca persis dalam pakem kelompok Animasi 3D: motion capture merekam gerak aktor nyata. Istilah penyusunnya — peta; kedudukan bahasan buku ini — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam peta dan kedudukan bahasan: motion Capture: Mocap dan Retargeting. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: tweening menginterpolasi gerak antar keyframe. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks peta dan kedudukan bahasan buku ini.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada peta dan kedudukan bahasan buku ini, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang peta dan kedudukan bahasan: motion Capture: Mocap dan Retargeting yang memuat peta: diketahui dan ditanyakan ditulis lebih dulu, pakem graph editor menyetel kurva interpolasi antar bingkai diterapkan pada peta dan kedudukan bahasan buku ini baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada peta diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada peta dan kedudukan bahasan buku ini, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam peta dan kedudukan bahasan: motion Capture: Mocap dan Retargeting. Ruang subbab sebelumnya ("Mekanisme peta dan kedudukan bahasan buku ini langkah demi langkah") dan subbab berikutnya ("Penerapan peta dan kedudukan bahasan buku ini pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme peta dan kedudukan bahasan buku ini langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, peta dan kedudukan bahasan buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan peta dan kedudukan bahasan buku ini pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Grafika, Antarmuka, dan Multimedia, pokok ini bertumpu pada pakem skinning mengikat mesh ke rig lewat bobot verteks dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>D. Penerapan peta dan kedudukan bahasan buku ini pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: motion Capture: Mocap dan Retargeting. Pada akhir subbab, pembaca sanggup membedakan peta dari kedudukan bahasan buku ini dan memilih pendekatan yang tepat untuk masing-masing di dalam peta dan kedudukan bahasan: motion Capture: Mocap dan Retargeting.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan peta dalam peta dan kedudukan bahasan: motion Capture: Mocap dan Retargeting</li>
    <li>Pokok kedudukan bahasan buku ini pada kasus nyata pada subbab ini</li>
    <li>Kerangka: motion capture merekam gerak aktor nyata; kerangka kerja terkait: dua belas prinsip animasi membuat gerak meyakinkan</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti peta dan kedudukan bahasan buku ini sebagaimana dirumuskan pakem kelompok Animasi 3D: motion capture merekam gerak aktor nyata. Pembaca dikenalkan pada kosakata pokoknya — peta; kedudukan bahasan buku ini — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di peta dan kedudukan bahasan: motion Capture: Mocap dan Retargeting, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur peta dan kedudukan bahasan buku ini diringkas oleh pakem kelompok berikut: tweening menginterpolasi gerak antar keyframe. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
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
  <p>Di sini peta dan kedudukan bahasan: motion Capture: Mocap dan Retargeting dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung peta dan kedudukan bahasan buku ini") dan subbab berikutnya ("Pertanyaan terbuka terkait peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung peta dan kedudukan bahasan buku ini" sebagai bekal masuk; tanpa bekal itu, peta dan kedudukan bahasan buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait peta dan kedudukan bahasan buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Grafika, Antarmuka, dan Multimedia ditopang oleh pakem pemetaan UV menentukan letak tekstur pada model; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil peta dan kedudukan bahasan buku ini sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada peta dan kedudukan bahasan buku ini rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam peta dan kedudukan bahasan: motion Capture: Mocap dan Retargeting. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem tweening menginterpolasi gerak antar keyframe, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>E. Pertanyaan terbuka terkait peta dan kedudukan bahasan buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: motion Capture: Mocap dan Retargeting. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok peta tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait peta dalam peta dan kedudukan bahasan: motion Capture: Mocap dan Retargeting</li>
    <li>Pokok kedudukan bahasan buku ini pada subbab ini</li>
    <li>Kerangka: graph editor menyetel kurva interpolasi antar bingkai; kerangka kerja terkait: tweening menginterpolasi gerak antar keyframe</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah peta dan kedudukan bahasan buku ini, dibaca persis dalam pakem kelompok Animasi 3D: motion capture merekam gerak aktor nyata. Pembaca dikenalkan pada kosakata pokoknya — peta; kedudukan bahasan buku ini — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di peta dan kedudukan bahasan: motion Capture: Mocap dan Retargeting, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: dua belas prinsip animasi membuat gerak meyakinkan. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks peta dan kedudukan bahasan buku ini.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada peta dan kedudukan bahasan buku ini, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang peta dan kedudukan bahasan: motion Capture: Mocap dan Retargeting yang memuat peta: diketahui dan ditanyakan ditulis lebih dulu, pakem graph editor menyetel kurva interpolasi antar bingkai diterapkan pada peta dan kedudukan bahasan buku ini baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada peta diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada peta dan kedudukan bahasan buku ini, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam peta dan kedudukan bahasan: motion Capture: Mocap dan Retargeting. Ruang subbab sebelumnya ("Penerapan peta dan kedudukan bahasan buku ini pada kasus nyata") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan peta dan kedudukan bahasan buku ini pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, peta dan kedudukan bahasan buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan peta dan kedudukan bahasan buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Grafika, Antarmuka, dan Multimedia, pokok ini bertumpu pada pakem skinning mengikat mesh ke rig lewat bobot verteks dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>F. Teknik pengukuran yang terkait dengan peta dan kedudukan bahasan buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: motion Capture: Mocap dan Retargeting. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil peta dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan peta dalam peta dan kedudukan bahasan: motion Capture: Mocap dan Retargeting</li>
    <li>Pokok kedudukan bahasan buku ini pada subbab ini</li>
    <li>Kerangka: tweening menginterpolasi gerak antar keyframe; kerangka kerja terkait: motion capture merekam gerak aktor nyata</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah peta dan kedudukan bahasan buku ini, dibaca persis dalam pakem kelompok Animasi 3D: motion capture merekam gerak aktor nyata. Unsur istilah yang menyusunnya (peta; kedudukan bahasan buku ini) diurai lebih dulu, sebab kekeliruan pada peta dan kedudukan bahasan: motion Capture: Mocap dan Retargeting umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: tweening menginterpolasi gerak antar keyframe. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks peta dan kedudukan bahasan buku ini.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada peta dan kedudukan bahasan buku ini, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang peta dan kedudukan bahasan: motion Capture: Mocap dan Retargeting yang memuat peta: diketahui dan ditanyakan ditulis lebih dulu, pakem pemetaan UV menentukan letak tekstur pada model diterapkan pada peta dan kedudukan bahasan buku ini baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada peta diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada peta dan kedudukan bahasan buku ini, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam peta dan kedudukan bahasan: motion Capture: Mocap dan Retargeting. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait peta dan kedudukan bahasan buku ini") dan subbab berikutnya ("Sintesis sementara mengenai peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait peta dan kedudukan bahasan buku ini" sebagai bekal masuk; tanpa bekal itu, peta dan kedudukan bahasan buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai peta dan kedudukan bahasan buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Grafika, Antarmuka, dan Multimedia, pokok ini bertumpu pada pakem dua belas prinsip animasi membuat gerak meyakinkan dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada peta dan kedudukan bahasan buku ini ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (tweening menginterpolasi gerak antar keyframe); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>G. Sintesis sementara mengenai peta dan kedudukan bahasan buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: motion Capture: Mocap dan Retargeting. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil peta dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai peta dalam peta dan kedudukan bahasan: motion Capture: Mocap dan Retargeting</li>
    <li>Pokok kedudukan bahasan buku ini pada subbab ini</li>
    <li>Kerangka: graph editor menyetel kurva interpolasi antar bingkai; kerangka kerja terkait: pemetaan UV menentukan letak tekstur pada model</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti peta dan kedudukan bahasan buku ini sebagaimana dirumuskan pakem kelompok Animasi 3D: motion capture merekam gerak aktor nyata. Pembaca dikenalkan pada kosakata pokoknya — peta; kedudukan bahasan buku ini — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di peta dan kedudukan bahasan: motion Capture: Mocap dan Retargeting, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur peta dan kedudukan bahasan buku ini diringkas oleh pakem kelompok berikut: pemetaan UV menentukan letak tekstur pada model. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi peta dan kedudukan bahasan buku ini pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus peta dari awal sampai akhir: rumusan soal, penerapan pakem graph editor menyetel kurva interpolasi antar bingkai pada peta dan kedudukan bahasan buku ini, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data peta yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang peta dan kedudukan bahasan buku ini dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam peta dan kedudukan bahasan: motion Capture: Mocap dan Retargeting. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan peta dan kedudukan bahasan buku ini" sebagai bekal masuk; tanpa bekal itu, peta dan kedudukan bahasan buku ini kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal peta dan kedudukan bahasan: motion Capture: Mocap dan Retargeting untuk dipakai pada bab berikutnya, "Batas keabsahan uraian tentang aplikasi industri (Jakarta studio)". Kedudukan subbab ini pada cabang Grafika, Antarmuka, dan Multimedia ditopang oleh pakem dua belas prinsip animasi membuat gerak meyakinkan; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil peta dan kedudukan bahasan buku ini sebagai bahan mentahnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 2: Batas keabsahan uraian tentang aplikasi industri (Jakarta studio)</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Motion Capture: Mocap dan Retargeting" (Bidang Ilmu Komputer, cabang Grafika, Antarmuka, dan Multimedia, kelompok Animasi 3D). Isi bab bergerak melalui pengertian aplikasi industri (Jakarta studio) dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar aplikasi industri (Jakarta studio); Mekanisme aplikasi industri (Jakarta studio) langkah demi langkah; Pertanyaan terbuka terkait aplikasi industri (Jakarta studio). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan batas keabsahan uraian tentang aplikasi industri (Jakarta studio) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian aplikasi industri (Jakarta studio) dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi industri (Jakarta studio) secara tepat dalam rangkaian batas keabsahan uraian tentang aplikasi industri (Jakarta studio). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil aplikasi industri (Jakarta studio) dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian aplikasi industri (Jakarta studio) dalam batas keabsahan uraian tentang aplikasi industri (Jakarta studio)</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: dua belas prinsip animasi membuat gerak meyakinkan; kerangka kerja terkait: graph editor menyetel kurva interpolasi antar bingkai</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi industri (Jakarta studio), dibaca persis dalam pakem kelompok Animasi 3D: graph editor menyetel kurva interpolasi antar bingkai. Istilah penyusunnya — aplikasi industri (Jakarta studio) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam batas keabsahan uraian tentang aplikasi industri (Jakarta studio). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: motion capture merekam gerak aktor nyata. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi industri (Jakarta studio).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi industri (Jakarta studio), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang batas keabsahan uraian tentang aplikasi industri (Jakarta studio) yang memuat aplikasi industri (Jakarta studio): diketahui dan ditanyakan ditulis lebih dulu, pakem pemetaan UV menentukan letak tekstur pada model diterapkan pada aplikasi industri (Jakarta studio) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi industri (Jakarta studio) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi industri (Jakarta studio), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam batas keabsahan uraian tentang aplikasi industri (Jakarta studio). Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar aplikasi industri (Jakarta studio)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, aplikasi industri (Jakarta studio) meletakkan bekal bagi seluruh rangkaian batas keabsahan uraian tentang aplikasi industri (Jakarta studio). Ke depan, hasilnya diteruskan ke "Besaran penentu dan hubungan dasar aplikasi industri (Jakarta studio)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Grafika, Antarmuka, dan Multimedia, pokok ini bertumpu pada pakem tweening menginterpolasi gerak antar keyframe dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar aplikasi industri (Jakarta studio)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi industri (Jakarta studio) secara tepat dalam rangkaian batas keabsahan uraian tentang aplikasi industri (Jakarta studio). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok aplikasi industri (Jakarta studio) tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam batas keabsahan uraian tentang aplikasi industri (Jakarta studio)</li>
    <li>Pokok hubungan dasar aplikasi industri (Jakarta studio) pada subbab ini</li>
    <li>Kerangka: dua belas prinsip animasi membuat gerak meyakinkan; dimensi hitung terkait: pemetaan UV menentukan letak tekstur pada model</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aplikasi industri (Jakarta studio) sebagaimana dirumuskan pakem kelompok Animasi 3D: pemetaan UV menentukan letak tekstur pada model. Unsur istilah yang menyusunnya (aplikasi industri (Jakarta studio)) diurai lebih dulu, sebab kekeliruan pada batas keabsahan uraian tentang aplikasi industri (Jakarta studio) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aplikasi industri (Jakarta studio) diringkas oleh pakem kelompok berikut: tweening menginterpolasi gerak antar keyframe. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aplikasi industri (Jakarta studio) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aplikasi industri (Jakarta studio) dari awal sampai akhir: rumusan soal, penerapan pakem graph editor menyetel kurva interpolasi antar bingkai pada aplikasi industri (Jakarta studio), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aplikasi industri (Jakarta studio) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aplikasi industri (Jakarta studio) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam batas keabsahan uraian tentang aplikasi industri (Jakarta studio). Ruang subbab sebelumnya ("Pengertian aplikasi industri (Jakarta studio) dan kedudukannya dalam bab ini") dan subbab berikutnya ("Mekanisme aplikasi industri (Jakarta studio) langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian aplikasi industri (Jakarta studio) dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, aplikasi industri (Jakarta studio) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Mekanisme aplikasi industri (Jakarta studio) langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Grafika, Antarmuka, dan Multimedia ditopang oleh pakem motion capture merekam gerak aktor nyata; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aplikasi industri (Jakarta studio) sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada aplikasi industri (Jakarta studio) rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam batas keabsahan uraian tentang aplikasi industri (Jakarta studio). Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem tweening menginterpolasi gerak antar keyframe, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>C. Mekanisme aplikasi industri (Jakarta studio) langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi industri (Jakarta studio) secara tepat dalam rangkaian batas keabsahan uraian tentang aplikasi industri (Jakarta studio). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil aplikasi industri (Jakarta studio) dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme aplikasi industri (Jakarta studio) langkah demi langkah dalam batas keabsahan uraian tentang aplikasi industri (Jakarta studio)</li>
    <li>Kerangka: motion capture merekam gerak aktor nyata; dimensi hitung terkait: dua belas prinsip animasi membuat gerak meyakinkan</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi industri (Jakarta studio) dipahami mengikuti pakem kelompok Animasi 3D — dua belas prinsip animasi membuat gerak meyakinkan. Istilah penyusunnya — aplikasi industri (Jakarta studio) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam batas keabsahan uraian tentang aplikasi industri (Jakarta studio). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi industri (Jakarta studio) bertumpu pada pakem kelompok ini: motion capture merekam gerak aktor nyata. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi industri (Jakarta studio) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi batas keabsahan uraian tentang aplikasi industri (Jakarta studio) diambil kasus yang memuat aplikasi industri (Jakarta studio), lalu aplikasi industri (Jakarta studio) dikerjakan mengikuti pakem pemetaan UV menentukan letak tekstur pada model sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi industri (Jakarta studio) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi industri (Jakarta studio) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini batas keabsahan uraian tentang aplikasi industri (Jakarta studio) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar aplikasi industri (Jakarta studio)") dan subbab berikutnya ("Pertanyaan terbuka terkait aplikasi industri (Jakarta studio)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar aplikasi industri (Jakarta studio)" sebagai bekal masuk; tanpa bekal itu, aplikasi industri (Jakarta studio) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait aplikasi industri (Jakarta studio)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Grafika, Antarmuka, dan Multimedia, subbab ini menempati simpul yang menghubungkan batas keabsahan uraian tentang aplikasi industri (Jakarta studio) dengan pakem skinning mengikat mesh ke rig lewat bobot verteks; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada aplikasi industri (Jakarta studio), kekeliruan khas pembaca adalah tertukar antara aplikasi industri (Jakarta studio) dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>D. Pertanyaan terbuka terkait aplikasi industri (Jakarta studio)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi industri (Jakarta studio) secara tepat dalam rangkaian batas keabsahan uraian tentang aplikasi industri (Jakarta studio). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok aplikasi industri (Jakarta studio) tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait aplikasi industri (Jakarta studio) dalam batas keabsahan uraian tentang aplikasi industri (Jakarta studio)</li>
    <li>Kerangka: graph editor menyetel kurva interpolasi antar bingkai; dimensi hitung terkait: motion capture merekam gerak aktor nyata</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aplikasi industri (Jakarta studio) sebagaimana dirumuskan pakem kelompok Animasi 3D: skinning mengikat mesh ke rig lewat bobot verteks. Pembaca dikenalkan pada kosakata pokoknya — aplikasi industri (Jakarta studio) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di batas keabsahan uraian tentang aplikasi industri (Jakarta studio), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aplikasi industri (Jakarta studio) diringkas oleh pakem kelompok berikut: tweening menginterpolasi gerak antar keyframe. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aplikasi industri (Jakarta studio) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aplikasi industri (Jakarta studio) dari awal sampai akhir: rumusan soal, penerapan pakem graph editor menyetel kurva interpolasi antar bingkai pada aplikasi industri (Jakarta studio), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aplikasi industri (Jakarta studio) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aplikasi industri (Jakarta studio) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam batas keabsahan uraian tentang aplikasi industri (Jakarta studio). Ruang subbab sebelumnya ("Mekanisme aplikasi industri (Jakarta studio) langkah demi langkah") dan subbab berikutnya ("Sejarah singkat pemahaman tentang aplikasi industri (Jakarta studio)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme aplikasi industri (Jakarta studio) langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, aplikasi industri (Jakarta studio) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang aplikasi industri (Jakarta studio)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Grafika, Antarmuka, dan Multimedia ditopang oleh pakem motion capture merekam gerak aktor nyata; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aplikasi industri (Jakarta studio) sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>E. Sejarah singkat pemahaman tentang aplikasi industri (Jakarta studio)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi industri (Jakarta studio) secara tepat dalam rangkaian batas keabsahan uraian tentang aplikasi industri (Jakarta studio). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok aplikasi industri (Jakarta studio) tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang aplikasi industri (Jakarta studio) dalam batas keabsahan uraian tentang aplikasi industri (Jakarta studio)</li>
    <li>Kerangka: tweening menginterpolasi gerak antar keyframe; dimensi hitung terkait: graph editor menyetel kurva interpolasi antar bingkai</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi industri (Jakarta studio), dibaca persis dalam pakem kelompok Animasi 3D: tweening menginterpolasi gerak antar keyframe. Pembaca dikenalkan pada kosakata pokoknya — aplikasi industri (Jakarta studio) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di batas keabsahan uraian tentang aplikasi industri (Jakarta studio), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: pemetaan UV menentukan letak tekstur pada model. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi industri (Jakarta studio).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi industri (Jakarta studio), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang batas keabsahan uraian tentang aplikasi industri (Jakarta studio) yang memuat aplikasi industri (Jakarta studio): diketahui dan ditanyakan ditulis lebih dulu, pakem motion capture merekam gerak aktor nyata diterapkan pada aplikasi industri (Jakarta studio) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi industri (Jakarta studio) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi industri (Jakarta studio), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam batas keabsahan uraian tentang aplikasi industri (Jakarta studio). Ruang subbab sebelumnya ("Pertanyaan terbuka terkait aplikasi industri (Jakarta studio)") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan aplikasi industri (Jakarta studio)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait aplikasi industri (Jakarta studio)" sebagai bekal masuk; tanpa bekal itu, aplikasi industri (Jakarta studio) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan aplikasi industri (Jakarta studio)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Grafika, Antarmuka, dan Multimedia, pokok ini bertumpu pada pakem skinning mengikat mesh ke rig lewat bobot verteks dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>F. Teknik pengukuran yang terkait dengan aplikasi industri (Jakarta studio)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi industri (Jakarta studio) secara tepat dalam rangkaian batas keabsahan uraian tentang aplikasi industri (Jakarta studio). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok aplikasi industri (Jakarta studio) tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan aplikasi industri (Jakarta studio) dalam batas keabsahan uraian tentang aplikasi industri (Jakarta studio)</li>
    <li>Kerangka: pemetaan UV menentukan letak tekstur pada model; dimensi hitung terkait: tweening menginterpolasi gerak antar keyframe</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aplikasi industri (Jakarta studio) sebagaimana dirumuskan pakem kelompok Animasi 3D: skinning mengikat mesh ke rig lewat bobot verteks. Istilah penyusunnya — aplikasi industri (Jakarta studio) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam batas keabsahan uraian tentang aplikasi industri (Jakarta studio). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aplikasi industri (Jakarta studio) diringkas oleh pakem kelompok berikut: dua belas prinsip animasi membuat gerak meyakinkan. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aplikasi industri (Jakarta studio) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aplikasi industri (Jakarta studio) dari awal sampai akhir: rumusan soal, penerapan pakem tweening menginterpolasi gerak antar keyframe pada aplikasi industri (Jakarta studio), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aplikasi industri (Jakarta studio) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aplikasi industri (Jakarta studio) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam batas keabsahan uraian tentang aplikasi industri (Jakarta studio). Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang aplikasi industri (Jakarta studio)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang aplikasi industri (Jakarta studio)" sebagai bekal masuk; tanpa bekal itu, aplikasi industri (Jakarta studio) kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal batas keabsahan uraian tentang aplikasi industri (Jakarta studio) untuk dipakai pada bab berikutnya, "Studi kasus: cleanup) pada sistem nyata". Kedudukan subbab ini pada cabang Grafika, Antarmuka, dan Multimedia ditopang oleh pakem motion capture merekam gerak aktor nyata; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aplikasi industri (Jakarta studio) sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada aplikasi industri (Jakarta studio) rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam batas keabsahan uraian tentang aplikasi industri (Jakarta studio). Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem dua belas prinsip animasi membuat gerak meyakinkan, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

</details>

<details>
<summary><h2>Bab 3: Studi kasus: cleanup) pada sistem nyata</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Motion Capture: Mocap dan Retargeting" (Bidang Ilmu Komputer, cabang Grafika, Antarmuka, dan Multimedia, kelompok Animasi 3D). Isi bab bergerak melalui mekanisme cleanup) langkah demi langkah; Penerapan cleanup) pada kasus nyata; Batas keabsahan dan kegagalan model cleanup); Pertanyaan terbuka terkait cleanup). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan studi kasus: cleanup) pada sistem nyata sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Mekanisme cleanup) langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan cleanup) secara tepat dalam rangkaian studi kasus: cleanup) pada sistem nyata. Pada akhir subbab, pembaca sanggup membedakan cleanup) dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam studi kasus: cleanup) pada sistem nyata.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme cleanup) langkah demi langkah dalam studi kasus: cleanup) pada sistem nyata</li>
    <li>Kerangka: pemetaan UV menentukan letak tekstur pada model; kerangka kerja terkait: skinning mengikat mesh ke rig lewat bobot verteks</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: cleanup) dipahami mengikuti pakem kelompok Animasi 3D — motion capture merekam gerak aktor nyata. Istilah penyusunnya — cleanup) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam studi kasus: cleanup) pada sistem nyata. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada cleanup) bertumpu pada pakem kelompok ini: dua belas prinsip animasi membuat gerak meyakinkan. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal cleanup) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi studi kasus: cleanup) pada sistem nyata diambil kasus yang memuat cleanup), lalu cleanup) dikerjakan mengikuti pakem graph editor menyetel kurva interpolasi antar bingkai sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data cleanup) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga cleanup) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini studi kasus: cleanup) pada sistem nyata dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Penerapan cleanup) pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, cleanup) meletakkan bekal bagi seluruh rangkaian studi kasus: cleanup) pada sistem nyata. Ke depan, hasilnya diteruskan ke "Penerapan cleanup) pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Grafika, Antarmuka, dan Multimedia, subbab ini menempati simpul yang menghubungkan studi kasus: cleanup) pada sistem nyata dengan pakem pemetaan UV menentukan letak tekstur pada model; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada cleanup), kekeliruan khas pembaca adalah tertukar antara cleanup) dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>B. Penerapan cleanup) pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan cleanup) secara tepat dalam rangkaian studi kasus: cleanup) pada sistem nyata. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai cleanup) — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan cleanup) pada kasus nyata dalam studi kasus: cleanup) pada sistem nyata</li>
    <li>Kerangka: tweening menginterpolasi gerak antar keyframe; kerangka kerja terkait: dua belas prinsip animasi membuat gerak meyakinkan</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti cleanup) sebagaimana dirumuskan pakem kelompok Animasi 3D: motion capture merekam gerak aktor nyata. Pembaca dikenalkan pada kosakata pokoknya — cleanup) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di studi kasus: cleanup) pada sistem nyata, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur cleanup) diringkas oleh pakem kelompok berikut: skinning mengikat mesh ke rig lewat bobot verteks. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi cleanup) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus cleanup) dari awal sampai akhir: rumusan soal, penerapan pakem pemetaan UV menentukan letak tekstur pada model pada cleanup), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data cleanup) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang cleanup) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam studi kasus: cleanup) pada sistem nyata. Ruang subbab sebelumnya ("Mekanisme cleanup) langkah demi langkah") dan subbab berikutnya ("Batas keabsahan dan kegagalan model cleanup)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme cleanup) langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, cleanup) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model cleanup)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Grafika, Antarmuka, dan Multimedia ditopang oleh pakem tweening menginterpolasi gerak antar keyframe; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil cleanup) sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada cleanup) rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam studi kasus: cleanup) pada sistem nyata. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem skinning mengikat mesh ke rig lewat bobot verteks, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>C. Batas keabsahan dan kegagalan model cleanup)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan cleanup) secara tepat dalam rangkaian studi kasus: cleanup) pada sistem nyata. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai cleanup) — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam studi kasus: cleanup) pada sistem nyata</li>
    <li>Pokok kegagalan model cleanup) pada subbab ini</li>
    <li>Kerangka: pemetaan UV menentukan letak tekstur pada model; kerangka kerja terkait: graph editor menyetel kurva interpolasi antar bingkai</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: cleanup) dipahami mengikuti pakem kelompok Animasi 3D — motion capture merekam gerak aktor nyata. Pembaca dikenalkan pada kosakata pokoknya — cleanup) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di studi kasus: cleanup) pada sistem nyata, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada cleanup) bertumpu pada pakem kelompok ini: graph editor menyetel kurva interpolasi antar bingkai. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal cleanup) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi studi kasus: cleanup) pada sistem nyata diambil kasus yang memuat cleanup), lalu cleanup) dikerjakan mengikuti pakem tweening menginterpolasi gerak antar keyframe sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data cleanup) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga cleanup) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini studi kasus: cleanup) pada sistem nyata dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Penerapan cleanup) pada kasus nyata") dan subbab berikutnya ("Pertanyaan terbuka terkait cleanup)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan cleanup) pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, cleanup) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait cleanup)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Grafika, Antarmuka, dan Multimedia, subbab ini menempati simpul yang menghubungkan studi kasus: cleanup) pada sistem nyata dengan pakem pemetaan UV menentukan letak tekstur pada model; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>D. Pertanyaan terbuka terkait cleanup)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan cleanup) secara tepat dalam rangkaian studi kasus: cleanup) pada sistem nyata. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil cleanup) dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait cleanup) dalam studi kasus: cleanup) pada sistem nyata</li>
    <li>Kerangka: skinning mengikat mesh ke rig lewat bobot verteks; kerangka kerja terkait: pemetaan UV menentukan letak tekstur pada model</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah cleanup), dibaca persis dalam pakem kelompok Animasi 3D: motion capture merekam gerak aktor nyata. Istilah penyusunnya — cleanup) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam studi kasus: cleanup) pada sistem nyata. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: tweening menginterpolasi gerak antar keyframe. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks cleanup).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada cleanup), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang studi kasus: cleanup) pada sistem nyata yang memuat cleanup): diketahui dan ditanyakan ditulis lebih dulu, pakem dua belas prinsip animasi membuat gerak meyakinkan diterapkan pada cleanup) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada cleanup) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada cleanup), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam studi kasus: cleanup) pada sistem nyata. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model cleanup)") dan subbab berikutnya ("Sejarah singkat pemahaman tentang cleanup)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model cleanup)" sebagai bekal masuk; tanpa bekal itu, cleanup) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang cleanup)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Grafika, Antarmuka, dan Multimedia, pokok ini bertumpu pada pakem pemetaan UV menentukan letak tekstur pada model dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>E. Sejarah singkat pemahaman tentang cleanup)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan cleanup) secara tepat dalam rangkaian studi kasus: cleanup) pada sistem nyata. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai cleanup) — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang cleanup) dalam studi kasus: cleanup) pada sistem nyata</li>
    <li>Kerangka: dua belas prinsip animasi membuat gerak meyakinkan; kerangka kerja terkait: pemetaan UV menentukan letak tekstur pada model</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: cleanup) dipahami mengikuti pakem kelompok Animasi 3D — motion capture merekam gerak aktor nyata. Pembaca dikenalkan pada kosakata pokoknya — cleanup) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di studi kasus: cleanup) pada sistem nyata, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada cleanup) bertumpu pada pakem kelompok ini: pemetaan UV menentukan letak tekstur pada model. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal cleanup) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi studi kasus: cleanup) pada sistem nyata diambil kasus yang memuat cleanup), lalu cleanup) dikerjakan mengikuti pakem tweening menginterpolasi gerak antar keyframe sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data cleanup) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga cleanup) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini studi kasus: cleanup) pada sistem nyata dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait cleanup)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait cleanup)" sebagai bekal masuk; tanpa bekal itu, cleanup) kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal studi kasus: cleanup) pada sistem nyata untuk dipakai pada bab berikutnya, "Aplikasi (film, game)". Dalam susunan cabang Grafika, Antarmuka, dan Multimedia, subbab ini menempati simpul yang menghubungkan studi kasus: cleanup) pada sistem nyata dengan pakem dua belas prinsip animasi membuat gerak meyakinkan; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 4: Aplikasi (film, game)</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Motion Capture: Mocap dan Retargeting" (Bidang Ilmu Komputer, cabang Grafika, Antarmuka, dan Multimedia, kelompok Animasi 3D). Isi bab bergerak melalui mekanisme aplikasi (film, game) langkah demi langkah; Batas keabsahan dan kegagalan model aplikasi (film, game); Pertanyaan terbuka terkait aplikasi (film, game); Perbandingan dengan pendekatan lain dalam aplikasi (film, game). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan aplikasi (film, game) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Mekanisme aplikasi (film, game) langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (film, game) secara tepat dalam rangkaian aplikasi (film, game). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil aplikasi (film dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme aplikasi (film dalam aplikasi (film, game)</li>
    <li>Pokok game) langkah demi langkah pada subbab ini</li>
    <li>Kerangka: pemetaan UV menentukan letak tekstur pada model; kerangka kerja terkait: dua belas prinsip animasi membuat gerak meyakinkan</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aplikasi (film, game) sebagaimana dirumuskan pakem kelompok Animasi 3D: dua belas prinsip animasi membuat gerak meyakinkan. Unsur istilah yang menyusunnya (aplikasi (film; game)) diurai lebih dulu, sebab kekeliruan pada aplikasi (film, game) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aplikasi (film, game) diringkas oleh pakem kelompok berikut: tweening menginterpolasi gerak antar keyframe. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aplikasi (film, game) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aplikasi (film dari awal sampai akhir: rumusan soal, penerapan pakem motion capture merekam gerak aktor nyata pada aplikasi (film, game), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aplikasi (film yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aplikasi (film, game) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini aplikasi (film, game) dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Batas keabsahan dan kegagalan model aplikasi (film, game)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, aplikasi (film, game) meletakkan bekal bagi seluruh rangkaian aplikasi (film, game). Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model aplikasi (film, game)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Grafika, Antarmuka, dan Multimedia ditopang oleh pakem pemetaan UV menentukan letak tekstur pada model; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aplikasi (film, game) sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada aplikasi (film, game) rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam aplikasi (film, game). Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem tweening menginterpolasi gerak antar keyframe, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>B. Batas keabsahan dan kegagalan model aplikasi (film, game)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (film, game) secara tepat dalam rangkaian aplikasi (film, game). Pada akhir subbab, pembaca sanggup membedakan aplikasi (film dari game) dan memilih pendekatan yang tepat untuk masing-masing di dalam aplikasi (film, game).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam aplikasi (film, game)</li>
    <li>Pokok kegagalan model aplikasi (film pada subbab ini</li>
    <li>Pokok game) pada subbab ini</li>
    <li>Kerangka: dua belas prinsip animasi membuat gerak meyakinkan; dimensi hitung terkait: pemetaan UV menentukan letak tekstur pada model</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi (film, game), dibaca persis dalam pakem kelompok Animasi 3D: motion capture merekam gerak aktor nyata. Istilah penyusunnya — aplikasi (film; game) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam aplikasi (film, game). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: pemetaan UV menentukan letak tekstur pada model. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi (film, game).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi (film, game), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang aplikasi (film, game) yang memuat aplikasi (film: diketahui dan ditanyakan ditulis lebih dulu, pakem dua belas prinsip animasi membuat gerak meyakinkan diterapkan pada aplikasi (film, game) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi (film diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi (film, game), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam aplikasi (film, game). Ruang subbab sebelumnya ("Mekanisme aplikasi (film, game) langkah demi langkah") dan subbab berikutnya ("Pertanyaan terbuka terkait aplikasi (film, game)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme aplikasi (film, game) langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, aplikasi (film, game) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait aplikasi (film, game)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Grafika, Antarmuka, dan Multimedia, pokok ini bertumpu pada pakem tweening menginterpolasi gerak antar keyframe dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>C. Pertanyaan terbuka terkait aplikasi (film, game)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (film, game) secara tepat dalam rangkaian aplikasi (film, game). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil aplikasi (film dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait aplikasi (film dalam aplikasi (film, game)</li>
    <li>Pokok game) pada subbab ini</li>
    <li>Kerangka: motion capture merekam gerak aktor nyata; dimensi hitung terkait: graph editor menyetel kurva interpolasi antar bingkai</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi (film, game) dipahami mengikuti pakem kelompok Animasi 3D — skinning mengikat mesh ke rig lewat bobot verteks. Istilah penyusunnya — aplikasi (film; game) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam aplikasi (film, game). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi (film, game) bertumpu pada pakem kelompok ini: tweening menginterpolasi gerak antar keyframe. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi (film, game) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi aplikasi (film, game) diambil kasus yang memuat aplikasi (film, lalu aplikasi (film, game) dikerjakan mengikuti pakem graph editor menyetel kurva interpolasi antar bingkai sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi (film dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi (film, game) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam aplikasi (film, game). Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model aplikasi (film, game)") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam aplikasi (film, game)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model aplikasi (film, game)" sebagai bekal masuk; tanpa bekal itu, aplikasi (film, game) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam aplikasi (film, game)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Grafika, Antarmuka, dan Multimedia, subbab ini menempati simpul yang menghubungkan aplikasi (film, game) dengan pakem pemetaan UV menentukan letak tekstur pada model; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>D. Perbandingan dengan pendekatan lain dalam aplikasi (film, game)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (film, game) secara tepat dalam rangkaian aplikasi (film, game). Pada akhir subbab, pembaca sanggup membedakan aplikasi (film dari game) dan memilih pendekatan yang tepat untuk masing-masing di dalam aplikasi (film, game).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam aplikasi (film dalam aplikasi (film, game)</li>
    <li>Pokok game) pada subbab ini</li>
    <li>Kerangka: motion capture merekam gerak aktor nyata; kerangka kerja terkait: pemetaan UV menentukan letak tekstur pada model</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi (film, game), dibaca persis dalam pakem kelompok Animasi 3D: motion capture merekam gerak aktor nyata. Pembaca dikenalkan pada kosakata pokoknya — aplikasi (film; game) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di aplikasi (film, game), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: graph editor menyetel kurva interpolasi antar bingkai. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi (film, game).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi (film, game), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang aplikasi (film, game) yang memuat aplikasi (film: diketahui dan ditanyakan ditulis lebih dulu, pakem pemetaan UV menentukan letak tekstur pada model diterapkan pada aplikasi (film, game) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi (film diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi (film, game), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam aplikasi (film, game). Ruang subbab sebelumnya ("Pertanyaan terbuka terkait aplikasi (film, game)") dan subbab berikutnya ("Sintesis sementara mengenai aplikasi (film, game)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait aplikasi (film, game)" sebagai bekal masuk; tanpa bekal itu, aplikasi (film, game) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai aplikasi (film, game)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Grafika, Antarmuka, dan Multimedia, pokok ini bertumpu pada pakem dua belas prinsip animasi membuat gerak meyakinkan dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>E. Sintesis sementara mengenai aplikasi (film, game)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (film, game) secara tepat dalam rangkaian aplikasi (film, game). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil aplikasi (film dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai aplikasi (film dalam aplikasi (film, game)</li>
    <li>Pokok game) pada subbab ini</li>
    <li>Kerangka: dua belas prinsip animasi membuat gerak meyakinkan; kerangka kerja terkait: graph editor menyetel kurva interpolasi antar bingkai</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi (film, game), dibaca persis dalam pakem kelompok Animasi 3D: pemetaan UV menentukan letak tekstur pada model. Unsur istilah yang menyusunnya (aplikasi (film; game)) diurai lebih dulu, sebab kekeliruan pada aplikasi (film, game) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: tweening menginterpolasi gerak antar keyframe. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi (film, game).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi (film, game), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang aplikasi (film, game) yang memuat aplikasi (film: diketahui dan ditanyakan ditulis lebih dulu, pakem motion capture merekam gerak aktor nyata diterapkan pada aplikasi (film, game) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi (film diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi (film, game), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam aplikasi (film, game). Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam aplikasi (film, game)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Perbandingan dengan pendekatan lain dalam aplikasi (film, game)" sebagai bekal masuk; tanpa bekal itu, aplikasi (film, game) kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal aplikasi (film, game) untuk dipakai pada bab berikutnya, "Parameter penentu dan sensitivitasnya pada retargeting". Pada peta cabang Grafika, Antarmuka, dan Multimedia, pokok ini bertumpu pada pakem dua belas prinsip animasi membuat gerak meyakinkan dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 5: Parameter penentu dan sensitivitasnya pada retargeting</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Motion Capture: Mocap dan Retargeting" (Bidang Ilmu Komputer, cabang Grafika, Antarmuka, dan Multimedia, kelompok Animasi 3D). Isi bab bergerak melalui pengertian retargeting dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar retargeting; Pertanyaan terbuka terkait retargeting; Teknik pengukuran yang terkait dengan retargeting. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan parameter penentu dan sensitivitasnya pada retargeting sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian retargeting dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan retargeting secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada retargeting. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai retargeting — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian retargeting dalam parameter penentu dan sensitivitasnya pada retargeting</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: tweening menginterpolasi gerak antar keyframe; dimensi hitung terkait: motion capture merekam gerak aktor nyata</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti retargeting sebagaimana dirumuskan pakem kelompok Animasi 3D: motion capture merekam gerak aktor nyata. Unsur istilah yang menyusunnya (retargeting) diurai lebih dulu, sebab kekeliruan pada parameter penentu dan sensitivitasnya pada retargeting umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur retargeting diringkas oleh pakem kelompok berikut: dua belas prinsip animasi membuat gerak meyakinkan. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi retargeting pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus retargeting dari awal sampai akhir: rumusan soal, penerapan pakem tweening menginterpolasi gerak antar keyframe pada retargeting, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data retargeting yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang retargeting dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam parameter penentu dan sensitivitasnya pada retargeting. Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar retargeting") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, retargeting meletakkan bekal bagi seluruh rangkaian parameter penentu dan sensitivitasnya pada retargeting. Ke depan, hasilnya diteruskan ke "Besaran penentu dan hubungan dasar retargeting", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Grafika, Antarmuka, dan Multimedia ditopang oleh pakem pemetaan UV menentukan letak tekstur pada model; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil retargeting sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar retargeting</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan retargeting secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada retargeting. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil retargeting dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam parameter penentu dan sensitivitasnya pada retargeting</li>
    <li>Pokok hubungan dasar retargeting pada subbab ini</li>
    <li>Kerangka: dua belas prinsip animasi membuat gerak meyakinkan; dimensi hitung terkait: graph editor menyetel kurva interpolasi antar bingkai</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti retargeting sebagaimana dirumuskan pakem kelompok Animasi 3D: motion capture merekam gerak aktor nyata. Unsur istilah yang menyusunnya (retargeting) diurai lebih dulu, sebab kekeliruan pada parameter penentu dan sensitivitasnya pada retargeting umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur retargeting diringkas oleh pakem kelompok berikut: skinning mengikat mesh ke rig lewat bobot verteks. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi retargeting pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus retargeting dari awal sampai akhir: rumusan soal, penerapan pakem graph editor menyetel kurva interpolasi antar bingkai pada retargeting, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data retargeting yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang retargeting dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini parameter penentu dan sensitivitasnya pada retargeting dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pengertian retargeting dan kedudukannya dalam bab ini") dan subbab berikutnya ("Pertanyaan terbuka terkait retargeting") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian retargeting dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, retargeting kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait retargeting", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Grafika, Antarmuka, dan Multimedia ditopang oleh pakem tweening menginterpolasi gerak antar keyframe; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil retargeting sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada retargeting rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam parameter penentu dan sensitivitasnya pada retargeting. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem skinning mengikat mesh ke rig lewat bobot verteks, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>C. Pertanyaan terbuka terkait retargeting</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan retargeting secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada retargeting. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai retargeting — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait retargeting dalam parameter penentu dan sensitivitasnya pada retargeting</li>
    <li>Kerangka: dua belas prinsip animasi membuat gerak meyakinkan; kerangka kerja terkait: tweening menginterpolasi gerak antar keyframe</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti retargeting sebagaimana dirumuskan pakem kelompok Animasi 3D: tweening menginterpolasi gerak antar keyframe. Istilah penyusunnya — retargeting — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam parameter penentu dan sensitivitasnya pada retargeting. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur retargeting diringkas oleh pakem kelompok berikut: motion capture merekam gerak aktor nyata. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi retargeting pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus retargeting dari awal sampai akhir: rumusan soal, penerapan pakem graph editor menyetel kurva interpolasi antar bingkai pada retargeting, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data retargeting yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang retargeting dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam parameter penentu dan sensitivitasnya pada retargeting. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar retargeting") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan retargeting") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar retargeting" sebagai bekal masuk; tanpa bekal itu, retargeting kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan retargeting", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Grafika, Antarmuka, dan Multimedia ditopang oleh pakem skinning mengikat mesh ke rig lewat bobot verteks; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil retargeting sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>D. Teknik pengukuran yang terkait dengan retargeting</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan retargeting secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada retargeting. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok retargeting tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan retargeting dalam parameter penentu dan sensitivitasnya pada retargeting</li>
    <li>Kerangka: skinning mengikat mesh ke rig lewat bobot verteks; kerangka kerja terkait: graph editor menyetel kurva interpolasi antar bingkai</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: retargeting dipahami mengikuti pakem kelompok Animasi 3D — tweening menginterpolasi gerak antar keyframe. Pembaca dikenalkan pada kosakata pokoknya — retargeting — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di parameter penentu dan sensitivitasnya pada retargeting, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada retargeting bertumpu pada pakem kelompok ini: skinning mengikat mesh ke rig lewat bobot verteks. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal retargeting dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi parameter penentu dan sensitivitasnya pada retargeting diambil kasus yang memuat retargeting, lalu retargeting dikerjakan mengikuti pakem dua belas prinsip animasi membuat gerak meyakinkan sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data retargeting dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga retargeting harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam parameter penentu dan sensitivitasnya pada retargeting. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait retargeting") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam retargeting") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait retargeting" sebagai bekal masuk; tanpa bekal itu, retargeting kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam retargeting", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Grafika, Antarmuka, dan Multimedia, subbab ini menempati simpul yang menghubungkan parameter penentu dan sensitivitasnya pada retargeting dengan pakem pemetaan UV menentukan letak tekstur pada model; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada retargeting, kekeliruan khas pembaca adalah tertukar antara retargeting dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>E. Perbandingan dengan pendekatan lain dalam retargeting</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan retargeting secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada retargeting. Pada akhir subbab, pembaca sanggup membedakan retargeting dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam parameter penentu dan sensitivitasnya pada retargeting.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam retargeting dalam parameter penentu dan sensitivitasnya pada retargeting</li>
    <li>Kerangka: motion capture merekam gerak aktor nyata; dimensi hitung terkait: skinning mengikat mesh ke rig lewat bobot verteks</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: retargeting dipahami mengikuti pakem kelompok Animasi 3D — pemetaan UV menentukan letak tekstur pada model. Istilah penyusunnya — retargeting — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam parameter penentu dan sensitivitasnya pada retargeting. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada retargeting bertumpu pada pakem kelompok ini: tweening menginterpolasi gerak antar keyframe. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal retargeting dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi parameter penentu dan sensitivitasnya pada retargeting diambil kasus yang memuat retargeting, lalu retargeting dikerjakan mengikuti pakem skinning mengikat mesh ke rig lewat bobot verteks sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data retargeting dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga retargeting harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam parameter penentu dan sensitivitasnya pada retargeting. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan retargeting") dan subbab berikutnya ("Sintesis sementara mengenai retargeting") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan retargeting" sebagai bekal masuk; tanpa bekal itu, retargeting kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai retargeting", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Grafika, Antarmuka, dan Multimedia, subbab ini menempati simpul yang menghubungkan parameter penentu dan sensitivitasnya pada retargeting dengan pakem motion capture merekam gerak aktor nyata; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>F. Sintesis sementara mengenai retargeting</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan retargeting secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada retargeting. Pada akhir subbab, pembaca sanggup membedakan retargeting dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam parameter penentu dan sensitivitasnya pada retargeting.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai retargeting dalam parameter penentu dan sensitivitasnya pada retargeting</li>
    <li>Kerangka: motion capture merekam gerak aktor nyata; kerangka kerja terkait: graph editor menyetel kurva interpolasi antar bingkai</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti retargeting sebagaimana dirumuskan pakem kelompok Animasi 3D: tweening menginterpolasi gerak antar keyframe. Istilah penyusunnya — retargeting — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam parameter penentu dan sensitivitasnya pada retargeting. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur retargeting diringkas oleh pakem kelompok berikut: skinning mengikat mesh ke rig lewat bobot verteks. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi retargeting pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus retargeting dari awal sampai akhir: rumusan soal, penerapan pakem pemetaan UV menentukan letak tekstur pada model pada retargeting, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data retargeting yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang retargeting dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam parameter penentu dan sensitivitasnya pada retargeting. Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam retargeting") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Perbandingan dengan pendekatan lain dalam retargeting" sebagai bekal masuk; tanpa bekal itu, retargeting kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal parameter penentu dan sensitivitasnya pada retargeting untuk dipakai pada bab berikutnya, "Model teoretis untuk motion capture (optical, inertial, video-based". Kedudukan subbab ini pada cabang Grafika, Antarmuka, dan Multimedia ditopang oleh pakem graph editor menyetel kurva interpolasi antar bingkai; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil retargeting sebagai bahan mentahnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 6: Model teoretis untuk motion capture (optical, inertial, video-based</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Motion Capture: Mocap dan Retargeting" (Bidang Ilmu Komputer, cabang Grafika, Antarmuka, dan Multimedia, kelompok Animasi 3D). Isi bab bergerak melalui mekanisme motion capture (optical, inertial, video-based langkah demi langkah; Bukti, data, dan contoh pendukung motion capture (optical, inertial, video-based; Penerapan motion capture (optical, inertial, video-based pada kasus nyata; Batas keabsahan dan kegagalan model motion capture (optical, inertial, video-based. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan model teoretis untuk motion capture (optical, inertial, video-based sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Mekanisme motion capture (optical, inertial, video-based langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan motion capture (optical, inertial, video-based secara tepat dalam rangkaian model teoretis untuk motion capture (optical, inertial, video-based. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai motion capture (optical — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme motion capture (optical dalam model teoretis untuk motion capture (optical, inertial, video-based</li>
    <li>Pokok inertial pada subbab ini</li>
    <li>Pokok video-based langkah demi langkah pada subbab ini</li>
    <li>Kerangka: dua belas prinsip animasi membuat gerak meyakinkan; kerangka kerja terkait: graph editor menyetel kurva interpolasi antar bingkai</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: motion capture (optical, inertial, video-based dipahami mengikuti pakem kelompok Animasi 3D — motion capture merekam gerak aktor nyata. Pembaca dikenalkan pada kosakata pokoknya — motion capture (optical; inertial; video-based — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di model teoretis untuk motion capture (optical, inertial, video-based, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada motion capture (optical, inertial, video-based bertumpu pada pakem kelompok ini: pemetaan UV menentukan letak tekstur pada model. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal motion capture (optical, inertial, video-based dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi model teoretis untuk motion capture (optical, inertial, video-based diambil kasus yang memuat motion capture (optical, lalu motion capture (optical, inertial, video-based dikerjakan mengikuti pakem skinning mengikat mesh ke rig lewat bobot verteks sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data motion capture (optical dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga motion capture (optical, inertial, video-based harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini model teoretis untuk motion capture (optical, inertial, video-based dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung motion capture (optical, inertial, video-based") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, motion capture (optical, inertial, video-based meletakkan bekal bagi seluruh rangkaian model teoretis untuk motion capture (optical, inertial, video-based. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung motion capture (optical, inertial, video-based", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Grafika, Antarmuka, dan Multimedia, subbab ini menempati simpul yang menghubungkan model teoretis untuk motion capture (optical, inertial, video-based dengan pakem graph editor menyetel kurva interpolasi antar bingkai; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada motion capture (optical, inertial, video-based, kekeliruan khas pembaca adalah tertukar antara motion capture (optical dan inertial, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung motion capture (optical, inertial, video-based</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan motion capture (optical, inertial, video-based secara tepat dalam rangkaian model teoretis untuk motion capture (optical, inertial, video-based. Pada akhir subbab, pembaca sanggup membedakan motion capture (optical dari inertial dan memilih pendekatan yang tepat untuk masing-masing di dalam model teoretis untuk motion capture (optical, inertial, video-based.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam model teoretis untuk motion capture (optical, inertial, video-based</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung motion capture (optical pada subbab ini</li>
    <li>Kerangka: pemetaan UV menentukan letak tekstur pada model; dimensi hitung terkait: dua belas prinsip animasi membuat gerak meyakinkan</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti motion capture (optical, inertial, video-based sebagaimana dirumuskan pakem kelompok Animasi 3D: motion capture merekam gerak aktor nyata. Unsur istilah yang menyusunnya (motion capture (optical; inertial; video-based) diurai lebih dulu, sebab kekeliruan pada model teoretis untuk motion capture (optical, inertial, video-based umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur motion capture (optical, inertial, video-based diringkas oleh pakem kelompok berikut: pemetaan UV menentukan letak tekstur pada model. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi motion capture (optical, inertial, video-based pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus motion capture (optical dari awal sampai akhir: rumusan soal, penerapan pakem dua belas prinsip animasi membuat gerak meyakinkan pada motion capture (optical, inertial, video-based, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data motion capture (optical yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang motion capture (optical, inertial, video-based dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam model teoretis untuk motion capture (optical, inertial, video-based. Ruang subbab sebelumnya ("Mekanisme motion capture (optical, inertial, video-based langkah demi langkah") dan subbab berikutnya ("Penerapan motion capture (optical, inertial, video-based pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme motion capture (optical, inertial, video-based langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, motion capture (optical, inertial, video-based kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan motion capture (optical, inertial, video-based pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Grafika, Antarmuka, dan Multimedia ditopang oleh pakem graph editor menyetel kurva interpolasi antar bingkai; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil motion capture (optical, inertial, video-based sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>C. Penerapan motion capture (optical, inertial, video-based pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan motion capture (optical, inertial, video-based secara tepat dalam rangkaian model teoretis untuk motion capture (optical, inertial, video-based. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai motion capture (optical — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan motion capture (optical dalam model teoretis untuk motion capture (optical, inertial, video-based</li>
    <li>Pokok inertial pada subbab ini</li>
    <li>Pokok video-based pada kasus nyata pada subbab ini</li>
    <li>Kerangka: pemetaan UV menentukan letak tekstur pada model; kerangka kerja terkait: dua belas prinsip animasi membuat gerak meyakinkan</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti motion capture (optical, inertial, video-based sebagaimana dirumuskan pakem kelompok Animasi 3D: motion capture merekam gerak aktor nyata. Pembaca dikenalkan pada kosakata pokoknya — motion capture (optical; inertial; video-based — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di model teoretis untuk motion capture (optical, inertial, video-based, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur motion capture (optical, inertial, video-based diringkas oleh pakem kelompok berikut: pemetaan UV menentukan letak tekstur pada model. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi motion capture (optical, inertial, video-based pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus motion capture (optical dari awal sampai akhir: rumusan soal, penerapan pakem graph editor menyetel kurva interpolasi antar bingkai pada motion capture (optical, inertial, video-based, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data motion capture (optical yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang motion capture (optical, inertial, video-based dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam model teoretis untuk motion capture (optical, inertial, video-based. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung motion capture (optical, inertial, video-based") dan subbab berikutnya ("Batas keabsahan dan kegagalan model motion capture (optical, inertial, video-based") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung motion capture (optical, inertial, video-based" sebagai bekal masuk; tanpa bekal itu, motion capture (optical, inertial, video-based kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model motion capture (optical, inertial, video-based", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Grafika, Antarmuka, dan Multimedia ditopang oleh pakem tweening menginterpolasi gerak antar keyframe; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil motion capture (optical, inertial, video-based sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada motion capture (optical, inertial, video-based rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam model teoretis untuk motion capture (optical, inertial, video-based. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem pemetaan UV menentukan letak tekstur pada model, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>D. Batas keabsahan dan kegagalan model motion capture (optical, inertial, video-based</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan motion capture (optical, inertial, video-based secara tepat dalam rangkaian model teoretis untuk motion capture (optical, inertial, video-based. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok motion capture (optical tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam model teoretis untuk motion capture (optical, inertial, video-based</li>
    <li>Pokok kegagalan model motion capture (optical pada subbab ini</li>
    <li>Pokok inertial pada subbab ini</li>
    <li>Kerangka: dua belas prinsip animasi membuat gerak meyakinkan; dimensi hitung terkait: skinning mengikat mesh ke rig lewat bobot verteks</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti motion capture (optical, inertial, video-based sebagaimana dirumuskan pakem kelompok Animasi 3D: motion capture merekam gerak aktor nyata. Istilah penyusunnya — motion capture (optical; inertial; video-based — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam model teoretis untuk motion capture (optical, inertial, video-based. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur motion capture (optical, inertial, video-based diringkas oleh pakem kelompok berikut: pemetaan UV menentukan letak tekstur pada model. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi motion capture (optical, inertial, video-based pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus motion capture (optical dari awal sampai akhir: rumusan soal, penerapan pakem skinning mengikat mesh ke rig lewat bobot verteks pada motion capture (optical, inertial, video-based, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data motion capture (optical yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang motion capture (optical, inertial, video-based dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini model teoretis untuk motion capture (optical, inertial, video-based dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Penerapan motion capture (optical, inertial, video-based pada kasus nyata") dan subbab berikutnya ("Salah tafsir yang lazim mengenai motion capture (optical, inertial, video-based") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan motion capture (optical, inertial, video-based pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, motion capture (optical, inertial, video-based kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai motion capture (optical, inertial, video-based", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Grafika, Antarmuka, dan Multimedia ditopang oleh pakem tweening menginterpolasi gerak antar keyframe; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil motion capture (optical, inertial, video-based sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>E. Salah tafsir yang lazim mengenai motion capture (optical, inertial, video-based</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan motion capture (optical, inertial, video-based secara tepat dalam rangkaian model teoretis untuk motion capture (optical, inertial, video-based. Pada akhir subbab, pembaca sanggup membedakan motion capture (optical dari inertial dan memilih pendekatan yang tepat untuk masing-masing di dalam model teoretis untuk motion capture (optical, inertial, video-based.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai motion capture (optical dalam model teoretis untuk motion capture (optical, inertial, video-based</li>
    <li>Pokok inertial pada subbab ini</li>
    <li>Pokok video-based pada subbab ini</li>
    <li>Kerangka: graph editor menyetel kurva interpolasi antar bingkai; kerangka kerja terkait: motion capture merekam gerak aktor nyata</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah motion capture (optical, inertial, video-based, dibaca persis dalam pakem kelompok Animasi 3D: motion capture merekam gerak aktor nyata. Pembaca dikenalkan pada kosakata pokoknya — motion capture (optical; inertial; video-based — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di model teoretis untuk motion capture (optical, inertial, video-based, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: pemetaan UV menentukan letak tekstur pada model. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks motion capture (optical, inertial, video-based.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada motion capture (optical, inertial, video-based, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang model teoretis untuk motion capture (optical, inertial, video-based yang memuat motion capture (optical: diketahui dan ditanyakan ditulis lebih dulu, pakem tweening menginterpolasi gerak antar keyframe diterapkan pada motion capture (optical, inertial, video-based baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada motion capture (optical diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada motion capture (optical, inertial, video-based, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini model teoretis untuk motion capture (optical, inertial, video-based dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model motion capture (optical, inertial, video-based") dan subbab berikutnya ("Sejarah singkat pemahaman tentang motion capture (optical, inertial, video-based") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model motion capture (optical, inertial, video-based" sebagai bekal masuk; tanpa bekal itu, motion capture (optical, inertial, video-based kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang motion capture (optical, inertial, video-based", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Grafika, Antarmuka, dan Multimedia, pokok ini bertumpu pada pakem graph editor menyetel kurva interpolasi antar bingkai dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada motion capture (optical, inertial, video-based ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (pemetaan UV menentukan letak tekstur pada model); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>F. Sejarah singkat pemahaman tentang motion capture (optical, inertial, video-based</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan motion capture (optical, inertial, video-based secara tepat dalam rangkaian model teoretis untuk motion capture (optical, inertial, video-based. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai motion capture (optical — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang motion capture (optical dalam model teoretis untuk motion capture (optical, inertial, video-based</li>
    <li>Pokok inertial pada subbab ini</li>
    <li>Pokok video-based pada subbab ini</li>
    <li>Kerangka: motion capture merekam gerak aktor nyata; kerangka kerja terkait: pemetaan UV menentukan letak tekstur pada model</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah motion capture (optical, inertial, video-based, dibaca persis dalam pakem kelompok Animasi 3D: motion capture merekam gerak aktor nyata. Unsur istilah yang menyusunnya (motion capture (optical; inertial; video-based) diurai lebih dulu, sebab kekeliruan pada model teoretis untuk motion capture (optical, inertial, video-based umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: pemetaan UV menentukan letak tekstur pada model. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks motion capture (optical, inertial, video-based.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada motion capture (optical, inertial, video-based, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang model teoretis untuk motion capture (optical, inertial, video-based yang memuat motion capture (optical: diketahui dan ditanyakan ditulis lebih dulu, pakem tweening menginterpolasi gerak antar keyframe diterapkan pada motion capture (optical, inertial, video-based baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada motion capture (optical diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada motion capture (optical, inertial, video-based, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam model teoretis untuk motion capture (optical, inertial, video-based. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai motion capture (optical, inertial, video-based") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai motion capture (optical, inertial, video-based" sebagai bekal masuk; tanpa bekal itu, motion capture (optical, inertial, video-based kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal model teoretis untuk motion capture (optical, inertial, video-based untuk dipakai pada bab berikutnya, "Contoh penerapan gagasan motion capture (optical, inertial, video-based". Pada peta cabang Grafika, Antarmuka, dan Multimedia, pokok ini bertumpu pada pakem skinning mengikat mesh ke rig lewat bobot verteks dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 7: Contoh penerapan gagasan motion capture (optical, inertial, video-based</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Motion Capture: Mocap dan Retargeting" (Bidang Ilmu Komputer, cabang Grafika, Antarmuka, dan Multimedia, kelompok Animasi 3D). Isi bab bergerak melalui pengertian motion capture (optical, inertial, video-based dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar motion capture (optical, inertial, video-based; Penerapan motion capture (optical, inertial, video-based pada kasus nyata; Sejarah singkat pemahaman tentang motion capture (optical, inertial, video-based. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan contoh penerapan gagasan motion capture (optical, inertial, video-based sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian motion capture (optical, inertial, video-based dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan motion capture (optical, inertial, video-based secara tepat dalam rangkaian contoh penerapan gagasan motion capture (optical, inertial, video-based. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai motion capture (optical — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian motion capture (optical dalam contoh penerapan gagasan motion capture (optical, inertial, video-based</li>
    <li>Pokok inertial pada subbab ini</li>
    <li>Pokok video-based pada subbab ini</li>
    <li>Kerangka: motion capture merekam gerak aktor nyata; dimensi hitung terkait: pemetaan UV menentukan letak tekstur pada model</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: motion capture (optical, inertial, video-based dipahami mengikuti pakem kelompok Animasi 3D — motion capture merekam gerak aktor nyata. Istilah penyusunnya — motion capture (optical; inertial; video-based — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam contoh penerapan gagasan motion capture (optical, inertial, video-based. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada motion capture (optical, inertial, video-based bertumpu pada pakem kelompok ini: dua belas prinsip animasi membuat gerak meyakinkan. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal motion capture (optical, inertial, video-based dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi contoh penerapan gagasan motion capture (optical, inertial, video-based diambil kasus yang memuat motion capture (optical, lalu motion capture (optical, inertial, video-based dikerjakan mengikuti pakem pemetaan UV menentukan letak tekstur pada model sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data motion capture (optical dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga motion capture (optical, inertial, video-based harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini contoh penerapan gagasan motion capture (optical, inertial, video-based dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar motion capture (optical, inertial, video-based") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, motion capture (optical, inertial, video-based meletakkan bekal bagi seluruh rangkaian contoh penerapan gagasan motion capture (optical, inertial, video-based. Ke depan, hasilnya diteruskan ke "Besaran penentu dan hubungan dasar motion capture (optical, inertial, video-based", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Grafika, Antarmuka, dan Multimedia, subbab ini menempati simpul yang menghubungkan contoh penerapan gagasan motion capture (optical, inertial, video-based dengan pakem tweening menginterpolasi gerak antar keyframe; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar motion capture (optical, inertial, video-based</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan motion capture (optical, inertial, video-based secara tepat dalam rangkaian contoh penerapan gagasan motion capture (optical, inertial, video-based. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai motion capture (optical — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam contoh penerapan gagasan motion capture (optical, inertial, video-based</li>
    <li>Pokok hubungan dasar motion capture (optical pada subbab ini</li>
    <li>Pokok inertial pada subbab ini</li>
    <li>Kerangka: skinning mengikat mesh ke rig lewat bobot verteks; kerangka kerja terkait: tweening menginterpolasi gerak antar keyframe</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah motion capture (optical, inertial, video-based, dibaca persis dalam pakem kelompok Animasi 3D: motion capture merekam gerak aktor nyata. Unsur istilah yang menyusunnya (motion capture (optical; inertial; video-based) diurai lebih dulu, sebab kekeliruan pada contoh penerapan gagasan motion capture (optical, inertial, video-based umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: pemetaan UV menentukan letak tekstur pada model. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks motion capture (optical, inertial, video-based.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada motion capture (optical, inertial, video-based, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang contoh penerapan gagasan motion capture (optical, inertial, video-based yang memuat motion capture (optical: diketahui dan ditanyakan ditulis lebih dulu, pakem tweening menginterpolasi gerak antar keyframe diterapkan pada motion capture (optical, inertial, video-based baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada motion capture (optical diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada motion capture (optical, inertial, video-based, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini contoh penerapan gagasan motion capture (optical, inertial, video-based dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pengertian motion capture (optical, inertial, video-based dan kedudukannya dalam bab ini") dan subbab berikutnya ("Penerapan motion capture (optical, inertial, video-based pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian motion capture (optical, inertial, video-based dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, motion capture (optical, inertial, video-based kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan motion capture (optical, inertial, video-based pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Grafika, Antarmuka, dan Multimedia, pokok ini bertumpu pada pakem skinning mengikat mesh ke rig lewat bobot verteks dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada motion capture (optical, inertial, video-based ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (pemetaan UV menentukan letak tekstur pada model); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>C. Penerapan motion capture (optical, inertial, video-based pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan motion capture (optical, inertial, video-based secara tepat dalam rangkaian contoh penerapan gagasan motion capture (optical, inertial, video-based. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil motion capture (optical dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan motion capture (optical dalam contoh penerapan gagasan motion capture (optical, inertial, video-based</li>
    <li>Pokok inertial pada subbab ini</li>
    <li>Pokok video-based pada kasus nyata pada subbab ini</li>
    <li>Kerangka: pemetaan UV menentukan letak tekstur pada model; kerangka kerja terkait: skinning mengikat mesh ke rig lewat bobot verteks</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: motion capture (optical, inertial, video-based dipahami mengikuti pakem kelompok Animasi 3D — motion capture merekam gerak aktor nyata. Unsur istilah yang menyusunnya (motion capture (optical; inertial; video-based) diurai lebih dulu, sebab kekeliruan pada contoh penerapan gagasan motion capture (optical, inertial, video-based umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada motion capture (optical, inertial, video-based bertumpu pada pakem kelompok ini: pemetaan UV menentukan letak tekstur pada model. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal motion capture (optical, inertial, video-based dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi contoh penerapan gagasan motion capture (optical, inertial, video-based diambil kasus yang memuat motion capture (optical, lalu motion capture (optical, inertial, video-based dikerjakan mengikuti pakem skinning mengikat mesh ke rig lewat bobot verteks sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data motion capture (optical dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga motion capture (optical, inertial, video-based harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam contoh penerapan gagasan motion capture (optical, inertial, video-based. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar motion capture (optical, inertial, video-based") dan subbab berikutnya ("Sejarah singkat pemahaman tentang motion capture (optical, inertial, video-based") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar motion capture (optical, inertial, video-based" sebagai bekal masuk; tanpa bekal itu, motion capture (optical, inertial, video-based kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang motion capture (optical, inertial, video-based", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Grafika, Antarmuka, dan Multimedia, subbab ini menempati simpul yang menghubungkan contoh penerapan gagasan motion capture (optical, inertial, video-based dengan pakem dua belas prinsip animasi membuat gerak meyakinkan; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada motion capture (optical, inertial, video-based, kekeliruan khas pembaca adalah tertukar antara motion capture (optical dan inertial, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>D. Sejarah singkat pemahaman tentang motion capture (optical, inertial, video-based</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan motion capture (optical, inertial, video-based secara tepat dalam rangkaian contoh penerapan gagasan motion capture (optical, inertial, video-based. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai motion capture (optical — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang motion capture (optical dalam contoh penerapan gagasan motion capture (optical, inertial, video-based</li>
    <li>Pokok inertial pada subbab ini</li>
    <li>Pokok video-based pada subbab ini</li>
    <li>Kerangka: motion capture merekam gerak aktor nyata; kerangka kerja terkait: pemetaan UV menentukan letak tekstur pada model</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: motion capture (optical, inertial, video-based dipahami mengikuti pakem kelompok Animasi 3D — motion capture merekam gerak aktor nyata. Istilah penyusunnya — motion capture (optical; inertial; video-based — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam contoh penerapan gagasan motion capture (optical, inertial, video-based. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada motion capture (optical, inertial, video-based bertumpu pada pakem kelompok ini: pemetaan UV menentukan letak tekstur pada model. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal motion capture (optical, inertial, video-based dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi contoh penerapan gagasan motion capture (optical, inertial, video-based diambil kasus yang memuat motion capture (optical, lalu motion capture (optical, inertial, video-based dikerjakan mengikuti pakem dua belas prinsip animasi membuat gerak meyakinkan sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data motion capture (optical dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga motion capture (optical, inertial, video-based harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini contoh penerapan gagasan motion capture (optical, inertial, video-based dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Penerapan motion capture (optical, inertial, video-based pada kasus nyata") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam motion capture (optical, inertial, video-based") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan motion capture (optical, inertial, video-based pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, motion capture (optical, inertial, video-based kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam motion capture (optical, inertial, video-based", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Grafika, Antarmuka, dan Multimedia, subbab ini menempati simpul yang menghubungkan contoh penerapan gagasan motion capture (optical, inertial, video-based dengan pakem graph editor menyetel kurva interpolasi antar bingkai; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>E. Perbandingan dengan pendekatan lain dalam motion capture (optical, inertial, video-based</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan motion capture (optical, inertial, video-based secara tepat dalam rangkaian contoh penerapan gagasan motion capture (optical, inertial, video-based. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil motion capture (optical dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam motion capture (optical dalam contoh penerapan gagasan motion capture (optical, inertial, video-based</li>
    <li>Pokok inertial pada subbab ini</li>
    <li>Pokok video-based pada subbab ini</li>
    <li>Kerangka: motion capture merekam gerak aktor nyata; dimensi hitung terkait: tweening menginterpolasi gerak antar keyframe</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti motion capture (optical, inertial, video-based sebagaimana dirumuskan pakem kelompok Animasi 3D: motion capture merekam gerak aktor nyata. Pembaca dikenalkan pada kosakata pokoknya — motion capture (optical; inertial; video-based — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di contoh penerapan gagasan motion capture (optical, inertial, video-based, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur motion capture (optical, inertial, video-based diringkas oleh pakem kelompok berikut: dua belas prinsip animasi membuat gerak meyakinkan. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi motion capture (optical, inertial, video-based pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus motion capture (optical dari awal sampai akhir: rumusan soal, penerapan pakem graph editor menyetel kurva interpolasi antar bingkai pada motion capture (optical, inertial, video-based, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data motion capture (optical yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang motion capture (optical, inertial, video-based dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini contoh penerapan gagasan motion capture (optical, inertial, video-based dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang motion capture (optical, inertial, video-based") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang motion capture (optical, inertial, video-based" sebagai bekal masuk; tanpa bekal itu, motion capture (optical, inertial, video-based kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal contoh penerapan gagasan motion capture (optical, inertial, video-based untuk dipakai pada bab berikutnya, "Contoh penerapan gagasan cleanup)". Kedudukan subbab ini pada cabang Grafika, Antarmuka, dan Multimedia ditopang oleh pakem skinning mengikat mesh ke rig lewat bobot verteks; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil motion capture (optical, inertial, video-based sebagai bahan mentahnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 8: Contoh penerapan gagasan cleanup)</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Motion Capture: Mocap dan Retargeting" (Bidang Ilmu Komputer, cabang Grafika, Antarmuka, dan Multimedia, kelompok Animasi 3D). Isi bab bergerak melalui besaran penentu dan hubungan dasar cleanup); Batas keabsahan dan kegagalan model cleanup); Pertanyaan terbuka terkait cleanup); Sejarah singkat pemahaman tentang cleanup). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan contoh penerapan gagasan cleanup) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar cleanup)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan cleanup) secara tepat dalam rangkaian contoh penerapan gagasan cleanup). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai cleanup) — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam contoh penerapan gagasan cleanup)</li>
    <li>Pokok hubungan dasar cleanup) pada subbab ini</li>
    <li>Kerangka: tweening menginterpolasi gerak antar keyframe; dimensi hitung terkait: motion capture merekam gerak aktor nyata</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti cleanup) sebagaimana dirumuskan pakem kelompok Animasi 3D: pemetaan UV menentukan letak tekstur pada model. Istilah penyusunnya — cleanup) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam contoh penerapan gagasan cleanup). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur cleanup) diringkas oleh pakem kelompok berikut: skinning mengikat mesh ke rig lewat bobot verteks. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi cleanup) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus cleanup) dari awal sampai akhir: rumusan soal, penerapan pakem tweening menginterpolasi gerak antar keyframe pada cleanup), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data cleanup) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang cleanup) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini contoh penerapan gagasan cleanup) dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Batas keabsahan dan kegagalan model cleanup)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, cleanup) meletakkan bekal bagi seluruh rangkaian contoh penerapan gagasan cleanup). Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model cleanup)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Grafika, Antarmuka, dan Multimedia ditopang oleh pakem graph editor menyetel kurva interpolasi antar bingkai; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil cleanup) sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada cleanup) rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam contoh penerapan gagasan cleanup). Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem skinning mengikat mesh ke rig lewat bobot verteks, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>B. Batas keabsahan dan kegagalan model cleanup)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan cleanup) secara tepat dalam rangkaian contoh penerapan gagasan cleanup). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil cleanup) dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam contoh penerapan gagasan cleanup)</li>
    <li>Pokok kegagalan model cleanup) pada subbab ini</li>
    <li>Kerangka: pemetaan UV menentukan letak tekstur pada model; dimensi hitung terkait: motion capture merekam gerak aktor nyata</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti cleanup) sebagaimana dirumuskan pakem kelompok Animasi 3D: skinning mengikat mesh ke rig lewat bobot verteks. Unsur istilah yang menyusunnya (cleanup)) diurai lebih dulu, sebab kekeliruan pada contoh penerapan gagasan cleanup) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur cleanup) diringkas oleh pakem kelompok berikut: graph editor menyetel kurva interpolasi antar bingkai. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi cleanup) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus cleanup) dari awal sampai akhir: rumusan soal, penerapan pakem pemetaan UV menentukan letak tekstur pada model pada cleanup), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data cleanup) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang cleanup) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam contoh penerapan gagasan cleanup). Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar cleanup)") dan subbab berikutnya ("Pertanyaan terbuka terkait cleanup)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar cleanup)" sebagai bekal masuk; tanpa bekal itu, cleanup) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait cleanup)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Grafika, Antarmuka, dan Multimedia ditopang oleh pakem motion capture merekam gerak aktor nyata; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil cleanup) sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>C. Pertanyaan terbuka terkait cleanup)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan cleanup) secara tepat dalam rangkaian contoh penerapan gagasan cleanup). Pada akhir subbab, pembaca sanggup membedakan cleanup) dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam contoh penerapan gagasan cleanup).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait cleanup) dalam contoh penerapan gagasan cleanup)</li>
    <li>Kerangka: skinning mengikat mesh ke rig lewat bobot verteks; dimensi hitung terkait: dua belas prinsip animasi membuat gerak meyakinkan</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti cleanup) sebagaimana dirumuskan pakem kelompok Animasi 3D: dua belas prinsip animasi membuat gerak meyakinkan. Istilah penyusunnya — cleanup) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam contoh penerapan gagasan cleanup). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur cleanup) diringkas oleh pakem kelompok berikut: skinning mengikat mesh ke rig lewat bobot verteks. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi cleanup) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus cleanup) dari awal sampai akhir: rumusan soal, penerapan pakem pemetaan UV menentukan letak tekstur pada model pada cleanup), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data cleanup) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang cleanup) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam contoh penerapan gagasan cleanup). Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model cleanup)") dan subbab berikutnya ("Sejarah singkat pemahaman tentang cleanup)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model cleanup)" sebagai bekal masuk; tanpa bekal itu, cleanup) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang cleanup)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Grafika, Antarmuka, dan Multimedia ditopang oleh pakem tweening menginterpolasi gerak antar keyframe; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil cleanup) sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>D. Sejarah singkat pemahaman tentang cleanup)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan cleanup) secara tepat dalam rangkaian contoh penerapan gagasan cleanup). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok cleanup) tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang cleanup) dalam contoh penerapan gagasan cleanup)</li>
    <li>Kerangka: dua belas prinsip animasi membuat gerak meyakinkan; dimensi hitung terkait: tweening menginterpolasi gerak antar keyframe</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti cleanup) sebagaimana dirumuskan pakem kelompok Animasi 3D: pemetaan UV menentukan letak tekstur pada model. Unsur istilah yang menyusunnya (cleanup)) diurai lebih dulu, sebab kekeliruan pada contoh penerapan gagasan cleanup) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur cleanup) diringkas oleh pakem kelompok berikut: dua belas prinsip animasi membuat gerak meyakinkan. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi cleanup) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus cleanup) dari awal sampai akhir: rumusan soal, penerapan pakem skinning mengikat mesh ke rig lewat bobot verteks pada cleanup), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data cleanup) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang cleanup) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam contoh penerapan gagasan cleanup). Ruang subbab sebelumnya ("Pertanyaan terbuka terkait cleanup)") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam cleanup)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait cleanup)" sebagai bekal masuk; tanpa bekal itu, cleanup) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam cleanup)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Grafika, Antarmuka, dan Multimedia ditopang oleh pakem motion capture merekam gerak aktor nyata; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil cleanup) sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>E. Perbandingan dengan pendekatan lain dalam cleanup)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan cleanup) secara tepat dalam rangkaian contoh penerapan gagasan cleanup). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil cleanup) dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam cleanup) dalam contoh penerapan gagasan cleanup)</li>
    <li>Kerangka: tweening menginterpolasi gerak antar keyframe; dimensi hitung terkait: dua belas prinsip animasi membuat gerak meyakinkan</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti cleanup) sebagaimana dirumuskan pakem kelompok Animasi 3D: tweening menginterpolasi gerak antar keyframe. Istilah penyusunnya — cleanup) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam contoh penerapan gagasan cleanup). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur cleanup) diringkas oleh pakem kelompok berikut: graph editor menyetel kurva interpolasi antar bingkai. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi cleanup) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus cleanup) dari awal sampai akhir: rumusan soal, penerapan pakem motion capture merekam gerak aktor nyata pada cleanup), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data cleanup) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang cleanup) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini contoh penerapan gagasan cleanup) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang cleanup)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang cleanup)" sebagai bekal masuk; tanpa bekal itu, cleanup) kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal contoh penerapan gagasan cleanup) untuk dipakai pada bab berikutnya, "Salah tafsir yang lazim tentang aplikasi (film, game)". Kedudukan subbab ini pada cabang Grafika, Antarmuka, dan Multimedia ditopang oleh pakem dua belas prinsip animasi membuat gerak meyakinkan; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil cleanup) sebagai bahan mentahnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 9: Salah tafsir yang lazim tentang aplikasi (film, game)</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Motion Capture: Mocap dan Retargeting" (Bidang Ilmu Komputer, cabang Grafika, Antarmuka, dan Multimedia, kelompok Animasi 3D). Isi bab bergerak melalui pengertian aplikasi (film, game) dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar aplikasi (film, game); Bukti, data, dan contoh pendukung aplikasi (film, game); Penerapan aplikasi (film, game) pada kasus nyata. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan salah tafsir yang lazim tentang aplikasi (film, game) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian aplikasi (film, game) dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (film, game) secara tepat dalam rangkaian salah tafsir yang lazim tentang aplikasi (film, game). Pada akhir subbab, pembaca sanggup membedakan aplikasi (film dari game) dan memilih pendekatan yang tepat untuk masing-masing di dalam salah tafsir yang lazim tentang aplikasi (film, game).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian aplikasi (film dalam salah tafsir yang lazim tentang aplikasi (film, game)</li>
    <li>Pokok game) pada subbab ini</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: motion capture merekam gerak aktor nyata; dimensi hitung terkait: graph editor menyetel kurva interpolasi antar bingkai</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi (film, game), dibaca persis dalam pakem kelompok Animasi 3D: motion capture merekam gerak aktor nyata. Unsur istilah yang menyusunnya (aplikasi (film; game)) diurai lebih dulu, sebab kekeliruan pada salah tafsir yang lazim tentang aplikasi (film, game) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: graph editor menyetel kurva interpolasi antar bingkai. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi (film, game).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi (film, game), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang salah tafsir yang lazim tentang aplikasi (film, game) yang memuat aplikasi (film: diketahui dan ditanyakan ditulis lebih dulu, pakem tweening menginterpolasi gerak antar keyframe diterapkan pada aplikasi (film, game) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi (film diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi (film, game), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam salah tafsir yang lazim tentang aplikasi (film, game). Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar aplikasi (film, game)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, aplikasi (film, game) meletakkan bekal bagi seluruh rangkaian salah tafsir yang lazim tentang aplikasi (film, game). Ke depan, hasilnya diteruskan ke "Besaran penentu dan hubungan dasar aplikasi (film, game)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Grafika, Antarmuka, dan Multimedia, pokok ini bertumpu pada pakem dua belas prinsip animasi membuat gerak meyakinkan dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar aplikasi (film, game)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (film, game) secara tepat dalam rangkaian salah tafsir yang lazim tentang aplikasi (film, game). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai aplikasi (film — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam salah tafsir yang lazim tentang aplikasi (film, game)</li>
    <li>Pokok hubungan dasar aplikasi (film pada subbab ini</li>
    <li>Pokok game) pada subbab ini</li>
    <li>Kerangka: graph editor menyetel kurva interpolasi antar bingkai; dimensi hitung terkait: motion capture merekam gerak aktor nyata</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aplikasi (film, game) sebagaimana dirumuskan pakem kelompok Animasi 3D: dua belas prinsip animasi membuat gerak meyakinkan. Pembaca dikenalkan pada kosakata pokoknya — aplikasi (film; game) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di salah tafsir yang lazim tentang aplikasi (film, game), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aplikasi (film, game) diringkas oleh pakem kelompok berikut: graph editor menyetel kurva interpolasi antar bingkai. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aplikasi (film, game) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aplikasi (film dari awal sampai akhir: rumusan soal, penerapan pakem skinning mengikat mesh ke rig lewat bobot verteks pada aplikasi (film, game), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aplikasi (film yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aplikasi (film, game) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini salah tafsir yang lazim tentang aplikasi (film, game) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pengertian aplikasi (film, game) dan kedudukannya dalam bab ini") dan subbab berikutnya ("Bukti, data, dan contoh pendukung aplikasi (film, game)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian aplikasi (film, game) dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, aplikasi (film, game) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung aplikasi (film, game)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Grafika, Antarmuka, dan Multimedia ditopang oleh pakem motion capture merekam gerak aktor nyata; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aplikasi (film, game) sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada aplikasi (film, game) rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam salah tafsir yang lazim tentang aplikasi (film, game). Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem graph editor menyetel kurva interpolasi antar bingkai, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>C. Bukti, data, dan contoh pendukung aplikasi (film, game)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (film, game) secara tepat dalam rangkaian salah tafsir yang lazim tentang aplikasi (film, game). Pada akhir subbab, pembaca sanggup membedakan aplikasi (film dari game) dan memilih pendekatan yang tepat untuk masing-masing di dalam salah tafsir yang lazim tentang aplikasi (film, game).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam salah tafsir yang lazim tentang aplikasi (film, game)</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung aplikasi (film pada subbab ini</li>
    <li>Kerangka: motion capture merekam gerak aktor nyata; dimensi hitung terkait: pemetaan UV menentukan letak tekstur pada model</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi (film, game), dibaca persis dalam pakem kelompok Animasi 3D: graph editor menyetel kurva interpolasi antar bingkai. Istilah penyusunnya — aplikasi (film; game) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam salah tafsir yang lazim tentang aplikasi (film, game). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: dua belas prinsip animasi membuat gerak meyakinkan. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi (film, game).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi (film, game), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang salah tafsir yang lazim tentang aplikasi (film, game) yang memuat aplikasi (film: diketahui dan ditanyakan ditulis lebih dulu, pakem pemetaan UV menentukan letak tekstur pada model diterapkan pada aplikasi (film, game) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi (film diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi (film, game), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam salah tafsir yang lazim tentang aplikasi (film, game). Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar aplikasi (film, game)") dan subbab berikutnya ("Penerapan aplikasi (film, game) pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar aplikasi (film, game)" sebagai bekal masuk; tanpa bekal itu, aplikasi (film, game) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan aplikasi (film, game) pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Grafika, Antarmuka, dan Multimedia, pokok ini bertumpu pada pakem skinning mengikat mesh ke rig lewat bobot verteks dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>D. Penerapan aplikasi (film, game) pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (film, game) secara tepat dalam rangkaian salah tafsir yang lazim tentang aplikasi (film, game). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok aplikasi (film tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan aplikasi (film dalam salah tafsir yang lazim tentang aplikasi (film, game)</li>
    <li>Pokok game) pada kasus nyata pada subbab ini</li>
    <li>Kerangka: tweening menginterpolasi gerak antar keyframe; kerangka kerja terkait: skinning mengikat mesh ke rig lewat bobot verteks</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi (film, game) dipahami mengikuti pakem kelompok Animasi 3D — pemetaan UV menentukan letak tekstur pada model. Pembaca dikenalkan pada kosakata pokoknya — aplikasi (film; game) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di salah tafsir yang lazim tentang aplikasi (film, game), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi (film, game) bertumpu pada pakem kelompok ini: graph editor menyetel kurva interpolasi antar bingkai. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi (film, game) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi salah tafsir yang lazim tentang aplikasi (film, game) diambil kasus yang memuat aplikasi (film, lalu aplikasi (film, game) dikerjakan mengikuti pakem skinning mengikat mesh ke rig lewat bobot verteks sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi (film dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi (film, game) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini salah tafsir yang lazim tentang aplikasi (film, game) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung aplikasi (film, game)") dan subbab berikutnya ("Pertanyaan terbuka terkait aplikasi (film, game)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung aplikasi (film, game)" sebagai bekal masuk; tanpa bekal itu, aplikasi (film, game) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait aplikasi (film, game)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Grafika, Antarmuka, dan Multimedia, subbab ini menempati simpul yang menghubungkan salah tafsir yang lazim tentang aplikasi (film, game) dengan pakem motion capture merekam gerak aktor nyata; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada aplikasi (film, game), kekeliruan khas pembaca adalah tertukar antara aplikasi (film dan game), serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>E. Pertanyaan terbuka terkait aplikasi (film, game)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (film, game) secara tepat dalam rangkaian salah tafsir yang lazim tentang aplikasi (film, game). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil aplikasi (film dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait aplikasi (film dalam salah tafsir yang lazim tentang aplikasi (film, game)</li>
    <li>Pokok game) pada subbab ini</li>
    <li>Kerangka: graph editor menyetel kurva interpolasi antar bingkai; kerangka kerja terkait: motion capture merekam gerak aktor nyata</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aplikasi (film, game) sebagaimana dirumuskan pakem kelompok Animasi 3D: skinning mengikat mesh ke rig lewat bobot verteks. Unsur istilah yang menyusunnya (aplikasi (film; game)) diurai lebih dulu, sebab kekeliruan pada salah tafsir yang lazim tentang aplikasi (film, game) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aplikasi (film, game) diringkas oleh pakem kelompok berikut: tweening menginterpolasi gerak antar keyframe. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aplikasi (film, game) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aplikasi (film dari awal sampai akhir: rumusan soal, penerapan pakem dua belas prinsip animasi membuat gerak meyakinkan pada aplikasi (film, game), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aplikasi (film yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aplikasi (film, game) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam salah tafsir yang lazim tentang aplikasi (film, game). Ruang subbab sebelumnya ("Penerapan aplikasi (film, game) pada kasus nyata") dan subbab berikutnya ("Sintesis sementara mengenai aplikasi (film, game)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan aplikasi (film, game) pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, aplikasi (film, game) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai aplikasi (film, game)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Grafika, Antarmuka, dan Multimedia ditopang oleh pakem graph editor menyetel kurva interpolasi antar bingkai; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aplikasi (film, game) sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>F. Sintesis sementara mengenai aplikasi (film, game)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (film, game) secara tepat dalam rangkaian salah tafsir yang lazim tentang aplikasi (film, game). Pada akhir subbab, pembaca sanggup membedakan aplikasi (film dari game) dan memilih pendekatan yang tepat untuk masing-masing di dalam salah tafsir yang lazim tentang aplikasi (film, game).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai aplikasi (film dalam salah tafsir yang lazim tentang aplikasi (film, game)</li>
    <li>Pokok game) pada subbab ini</li>
    <li>Kerangka: dua belas prinsip animasi membuat gerak meyakinkan; dimensi hitung terkait: pemetaan UV menentukan letak tekstur pada model</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi (film, game) dipahami mengikuti pakem kelompok Animasi 3D — dua belas prinsip animasi membuat gerak meyakinkan. Istilah penyusunnya — aplikasi (film; game) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam salah tafsir yang lazim tentang aplikasi (film, game). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi (film, game) bertumpu pada pakem kelompok ini: skinning mengikat mesh ke rig lewat bobot verteks. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi (film, game) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi salah tafsir yang lazim tentang aplikasi (film, game) diambil kasus yang memuat aplikasi (film, lalu aplikasi (film, game) dikerjakan mengikuti pakem pemetaan UV menentukan letak tekstur pada model sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi (film dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi (film, game) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam salah tafsir yang lazim tentang aplikasi (film, game). Ruang subbab sebelumnya ("Pertanyaan terbuka terkait aplikasi (film, game)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait aplikasi (film, game)" sebagai bekal masuk; tanpa bekal itu, aplikasi (film, game) kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal salah tafsir yang lazim tentang aplikasi (film, game) untuk dipakai pada bab berikutnya, "Parameter penentu dan sensitivitasnya pada aplikasi (film, game)". Dalam susunan cabang Grafika, Antarmuka, dan Multimedia, subbab ini menempati simpul yang menghubungkan salah tafsir yang lazim tentang aplikasi (film, game) dengan pakem motion capture merekam gerak aktor nyata; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 10: Parameter penentu dan sensitivitasnya pada aplikasi (film, game)</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Motion Capture: Mocap dan Retargeting" (Bidang Ilmu Komputer, cabang Grafika, Antarmuka, dan Multimedia, kelompok Animasi 3D). Isi bab bergerak melalui besaran penentu dan hubungan dasar aplikasi (film, game); Pertanyaan terbuka terkait aplikasi (film, game); Sejarah singkat pemahaman tentang aplikasi (film, game); Teknik pengukuran yang terkait dengan aplikasi (film, game). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan parameter penentu dan sensitivitasnya pada aplikasi (film, game) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar aplikasi (film, game)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (film, game) secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada aplikasi (film, game). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok aplikasi (film tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam parameter penentu dan sensitivitasnya pada aplikasi (film, game)</li>
    <li>Pokok hubungan dasar aplikasi (film pada subbab ini</li>
    <li>Pokok game) pada subbab ini</li>
    <li>Kerangka: dua belas prinsip animasi membuat gerak meyakinkan; kerangka kerja terkait: graph editor menyetel kurva interpolasi antar bingkai</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi (film, game), dibaca persis dalam pakem kelompok Animasi 3D: graph editor menyetel kurva interpolasi antar bingkai. Unsur istilah yang menyusunnya (aplikasi (film; game)) diurai lebih dulu, sebab kekeliruan pada parameter penentu dan sensitivitasnya pada aplikasi (film, game) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: tweening menginterpolasi gerak antar keyframe. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi (film, game).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi (film, game), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang parameter penentu dan sensitivitasnya pada aplikasi (film, game) yang memuat aplikasi (film: diketahui dan ditanyakan ditulis lebih dulu, pakem motion capture merekam gerak aktor nyata diterapkan pada aplikasi (film, game) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi (film diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi (film, game), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam parameter penentu dan sensitivitasnya pada aplikasi (film, game). Ruang subbab berikutnya ("Pertanyaan terbuka terkait aplikasi (film, game)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, aplikasi (film, game) meletakkan bekal bagi seluruh rangkaian parameter penentu dan sensitivitasnya pada aplikasi (film, game). Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait aplikasi (film, game)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Grafika, Antarmuka, dan Multimedia, pokok ini bertumpu pada pakem dua belas prinsip animasi membuat gerak meyakinkan dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada aplikasi (film, game) ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (tweening menginterpolasi gerak antar keyframe); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>B. Pertanyaan terbuka terkait aplikasi (film, game)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (film, game) secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada aplikasi (film, game). Pada akhir subbab, pembaca sanggup membedakan aplikasi (film dari game) dan memilih pendekatan yang tepat untuk masing-masing di dalam parameter penentu dan sensitivitasnya pada aplikasi (film, game).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait aplikasi (film dalam parameter penentu dan sensitivitasnya pada aplikasi (film, game)</li>
    <li>Pokok game) pada subbab ini</li>
    <li>Kerangka: pemetaan UV menentukan letak tekstur pada model; dimensi hitung terkait: motion capture merekam gerak aktor nyata</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi (film, game), dibaca persis dalam pakem kelompok Animasi 3D: dua belas prinsip animasi membuat gerak meyakinkan. Istilah penyusunnya — aplikasi (film; game) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam parameter penentu dan sensitivitasnya pada aplikasi (film, game). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: skinning mengikat mesh ke rig lewat bobot verteks. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi (film, game).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi (film, game), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang parameter penentu dan sensitivitasnya pada aplikasi (film, game) yang memuat aplikasi (film: diketahui dan ditanyakan ditulis lebih dulu, pakem pemetaan UV menentukan letak tekstur pada model diterapkan pada aplikasi (film, game) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi (film diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi (film, game), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam parameter penentu dan sensitivitasnya pada aplikasi (film, game). Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar aplikasi (film, game)") dan subbab berikutnya ("Sejarah singkat pemahaman tentang aplikasi (film, game)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar aplikasi (film, game)" sebagai bekal masuk; tanpa bekal itu, aplikasi (film, game) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang aplikasi (film, game)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Grafika, Antarmuka, dan Multimedia, pokok ini bertumpu pada pakem graph editor menyetel kurva interpolasi antar bingkai dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>C. Sejarah singkat pemahaman tentang aplikasi (film, game)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (film, game) secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada aplikasi (film, game). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok aplikasi (film tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang aplikasi (film dalam parameter penentu dan sensitivitasnya pada aplikasi (film, game)</li>
    <li>Pokok game) pada subbab ini</li>
    <li>Kerangka: graph editor menyetel kurva interpolasi antar bingkai; kerangka kerja terkait: dua belas prinsip animasi membuat gerak meyakinkan</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi (film, game), dibaca persis dalam pakem kelompok Animasi 3D: skinning mengikat mesh ke rig lewat bobot verteks. Istilah penyusunnya — aplikasi (film; game) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam parameter penentu dan sensitivitasnya pada aplikasi (film, game). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: dua belas prinsip animasi membuat gerak meyakinkan. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi (film, game).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi (film, game), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang parameter penentu dan sensitivitasnya pada aplikasi (film, game) yang memuat aplikasi (film: diketahui dan ditanyakan ditulis lebih dulu, pakem graph editor menyetel kurva interpolasi antar bingkai diterapkan pada aplikasi (film, game) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi (film diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi (film, game), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini parameter penentu dan sensitivitasnya pada aplikasi (film, game) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait aplikasi (film, game)") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan aplikasi (film, game)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait aplikasi (film, game)" sebagai bekal masuk; tanpa bekal itu, aplikasi (film, game) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan aplikasi (film, game)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Grafika, Antarmuka, dan Multimedia, pokok ini bertumpu pada pakem tweening menginterpolasi gerak antar keyframe dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>D. Teknik pengukuran yang terkait dengan aplikasi (film, game)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (film, game) secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada aplikasi (film, game). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai aplikasi (film — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan aplikasi (film dalam parameter penentu dan sensitivitasnya pada aplikasi (film, game)</li>
    <li>Pokok game) pada subbab ini</li>
    <li>Kerangka: skinning mengikat mesh ke rig lewat bobot verteks; kerangka kerja terkait: dua belas prinsip animasi membuat gerak meyakinkan</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aplikasi (film, game) sebagaimana dirumuskan pakem kelompok Animasi 3D: skinning mengikat mesh ke rig lewat bobot verteks. Istilah penyusunnya — aplikasi (film; game) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam parameter penentu dan sensitivitasnya pada aplikasi (film, game). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aplikasi (film, game) diringkas oleh pakem kelompok berikut: tweening menginterpolasi gerak antar keyframe. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aplikasi (film, game) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aplikasi (film dari awal sampai akhir: rumusan soal, penerapan pakem motion capture merekam gerak aktor nyata pada aplikasi (film, game), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aplikasi (film yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aplikasi (film, game) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini parameter penentu dan sensitivitasnya pada aplikasi (film, game) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang aplikasi (film, game)") dan subbab berikutnya ("Sintesis sementara mengenai aplikasi (film, game)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang aplikasi (film, game)" sebagai bekal masuk; tanpa bekal itu, aplikasi (film, game) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai aplikasi (film, game)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Grafika, Antarmuka, dan Multimedia ditopang oleh pakem graph editor menyetel kurva interpolasi antar bingkai; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aplikasi (film, game) sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada aplikasi (film, game) rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam parameter penentu dan sensitivitasnya pada aplikasi (film, game). Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem tweening menginterpolasi gerak antar keyframe, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>E. Sintesis sementara mengenai aplikasi (film, game)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (film, game) secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada aplikasi (film, game). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai aplikasi (film — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai aplikasi (film dalam parameter penentu dan sensitivitasnya pada aplikasi (film, game)</li>
    <li>Pokok game) pada subbab ini</li>
    <li>Kerangka: tweening menginterpolasi gerak antar keyframe; dimensi hitung terkait: dua belas prinsip animasi membuat gerak meyakinkan</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi (film, game) dipahami mengikuti pakem kelompok Animasi 3D — motion capture merekam gerak aktor nyata. Pembaca dikenalkan pada kosakata pokoknya — aplikasi (film; game) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di parameter penentu dan sensitivitasnya pada aplikasi (film, game), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi (film, game) bertumpu pada pakem kelompok ini: pemetaan UV menentukan letak tekstur pada model. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi (film, game) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi parameter penentu dan sensitivitasnya pada aplikasi (film, game) diambil kasus yang memuat aplikasi (film, lalu aplikasi (film, game) dikerjakan mengikuti pakem dua belas prinsip animasi membuat gerak meyakinkan sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi (film dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi (film, game) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam parameter penentu dan sensitivitasnya pada aplikasi (film, game). Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan aplikasi (film, game)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan aplikasi (film, game)" sebagai bekal masuk; tanpa bekal itu, aplikasi (film, game) kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal parameter penentu dan sensitivitasnya pada aplikasi (film, game) untuk dipakai pada bab berikutnya, "Teknik analisis terkait retargeting". Dalam susunan cabang Grafika, Antarmuka, dan Multimedia, subbab ini menempati simpul yang menghubungkan parameter penentu dan sensitivitasnya pada aplikasi (film, game) dengan pakem tweening menginterpolasi gerak antar keyframe; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 11: Teknik analisis terkait retargeting</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Motion Capture: Mocap dan Retargeting" (Bidang Ilmu Komputer, cabang Grafika, Antarmuka, dan Multimedia, kelompok Animasi 3D). Isi bab bergerak melalui pengertian retargeting dan kedudukannya dalam bab ini; Batas keabsahan dan kegagalan model retargeting; Salah tafsir yang lazim mengenai retargeting; Sejarah singkat pemahaman tentang retargeting. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan teknik analisis terkait retargeting sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian retargeting dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan retargeting secara tepat dalam rangkaian teknik analisis terkait retargeting. Pada akhir subbab, pembaca sanggup membedakan retargeting dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam teknik analisis terkait retargeting.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian retargeting dalam teknik analisis terkait retargeting</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: skinning mengikat mesh ke rig lewat bobot verteks; dimensi hitung terkait: pemetaan UV menentukan letak tekstur pada model</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti retargeting sebagaimana dirumuskan pakem kelompok Animasi 3D: pemetaan UV menentukan letak tekstur pada model. Pembaca dikenalkan pada kosakata pokoknya — retargeting — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di teknik analisis terkait retargeting, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur retargeting diringkas oleh pakem kelompok berikut: skinning mengikat mesh ke rig lewat bobot verteks. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi retargeting pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus retargeting dari awal sampai akhir: rumusan soal, penerapan pakem tweening menginterpolasi gerak antar keyframe pada retargeting, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data retargeting yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang retargeting dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam teknik analisis terkait retargeting. Ruang subbab berikutnya ("Batas keabsahan dan kegagalan model retargeting") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, retargeting meletakkan bekal bagi seluruh rangkaian teknik analisis terkait retargeting. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model retargeting", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Grafika, Antarmuka, dan Multimedia ditopang oleh pakem dua belas prinsip animasi membuat gerak meyakinkan; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil retargeting sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>B. Batas keabsahan dan kegagalan model retargeting</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan retargeting secara tepat dalam rangkaian teknik analisis terkait retargeting. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai retargeting — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam teknik analisis terkait retargeting</li>
    <li>Pokok kegagalan model retargeting pada subbab ini</li>
    <li>Kerangka: motion capture merekam gerak aktor nyata; kerangka kerja terkait: graph editor menyetel kurva interpolasi antar bingkai</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti retargeting sebagaimana dirumuskan pakem kelompok Animasi 3D: motion capture merekam gerak aktor nyata. Pembaca dikenalkan pada kosakata pokoknya — retargeting — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di teknik analisis terkait retargeting, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur retargeting diringkas oleh pakem kelompok berikut: dua belas prinsip animasi membuat gerak meyakinkan. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi retargeting pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus retargeting dari awal sampai akhir: rumusan soal, penerapan pakem skinning mengikat mesh ke rig lewat bobot verteks pada retargeting, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data retargeting yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang retargeting dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam teknik analisis terkait retargeting. Ruang subbab sebelumnya ("Pengertian retargeting dan kedudukannya dalam bab ini") dan subbab berikutnya ("Salah tafsir yang lazim mengenai retargeting") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian retargeting dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, retargeting kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai retargeting", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Grafika, Antarmuka, dan Multimedia ditopang oleh pakem graph editor menyetel kurva interpolasi antar bingkai; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil retargeting sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>C. Salah tafsir yang lazim mengenai retargeting</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan retargeting secara tepat dalam rangkaian teknik analisis terkait retargeting. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil retargeting dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai retargeting dalam teknik analisis terkait retargeting</li>
    <li>Kerangka: skinning mengikat mesh ke rig lewat bobot verteks; dimensi hitung terkait: pemetaan UV menentukan letak tekstur pada model</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: retargeting dipahami mengikuti pakem kelompok Animasi 3D — pemetaan UV menentukan letak tekstur pada model. Unsur istilah yang menyusunnya (retargeting) diurai lebih dulu, sebab kekeliruan pada teknik analisis terkait retargeting umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada retargeting bertumpu pada pakem kelompok ini: graph editor menyetel kurva interpolasi antar bingkai. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal retargeting dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi teknik analisis terkait retargeting diambil kasus yang memuat retargeting, lalu retargeting dikerjakan mengikuti pakem motion capture merekam gerak aktor nyata sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data retargeting dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga retargeting harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam teknik analisis terkait retargeting. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model retargeting") dan subbab berikutnya ("Sejarah singkat pemahaman tentang retargeting") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model retargeting" sebagai bekal masuk; tanpa bekal itu, retargeting kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang retargeting", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Grafika, Antarmuka, dan Multimedia, subbab ini menempati simpul yang menghubungkan teknik analisis terkait retargeting dengan pakem tweening menginterpolasi gerak antar keyframe; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada retargeting, kekeliruan khas pembaca adalah tertukar antara retargeting dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>D. Sejarah singkat pemahaman tentang retargeting</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan retargeting secara tepat dalam rangkaian teknik analisis terkait retargeting. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil retargeting dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang retargeting dalam teknik analisis terkait retargeting</li>
    <li>Kerangka: pemetaan UV menentukan letak tekstur pada model; dimensi hitung terkait: motion capture merekam gerak aktor nyata</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: retargeting dipahami mengikuti pakem kelompok Animasi 3D — graph editor menyetel kurva interpolasi antar bingkai. Istilah penyusunnya — retargeting — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam teknik analisis terkait retargeting. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada retargeting bertumpu pada pakem kelompok ini: skinning mengikat mesh ke rig lewat bobot verteks. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal retargeting dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi teknik analisis terkait retargeting diambil kasus yang memuat retargeting, lalu retargeting dikerjakan mengikuti pakem tweening menginterpolasi gerak antar keyframe sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data retargeting dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga retargeting harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam teknik analisis terkait retargeting. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai retargeting") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan retargeting") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai retargeting" sebagai bekal masuk; tanpa bekal itu, retargeting kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan retargeting", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Grafika, Antarmuka, dan Multimedia, subbab ini menempati simpul yang menghubungkan teknik analisis terkait retargeting dengan pakem dua belas prinsip animasi membuat gerak meyakinkan; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>E. Teknik pengukuran yang terkait dengan retargeting</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan retargeting secara tepat dalam rangkaian teknik analisis terkait retargeting. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok retargeting tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan retargeting dalam teknik analisis terkait retargeting</li>
    <li>Kerangka: motion capture merekam gerak aktor nyata; dimensi hitung terkait: pemetaan UV menentukan letak tekstur pada model</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti retargeting sebagaimana dirumuskan pakem kelompok Animasi 3D: skinning mengikat mesh ke rig lewat bobot verteks. Pembaca dikenalkan pada kosakata pokoknya — retargeting — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di teknik analisis terkait retargeting, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur retargeting diringkas oleh pakem kelompok berikut: tweening menginterpolasi gerak antar keyframe. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi retargeting pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus retargeting dari awal sampai akhir: rumusan soal, penerapan pakem graph editor menyetel kurva interpolasi antar bingkai pada retargeting, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data retargeting yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang retargeting dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam teknik analisis terkait retargeting. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang retargeting") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam retargeting") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang retargeting" sebagai bekal masuk; tanpa bekal itu, retargeting kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam retargeting", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Grafika, Antarmuka, dan Multimedia ditopang oleh pakem dua belas prinsip animasi membuat gerak meyakinkan; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil retargeting sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada retargeting rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam teknik analisis terkait retargeting. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem tweening menginterpolasi gerak antar keyframe, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>F. Perbandingan dengan pendekatan lain dalam retargeting</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan retargeting secara tepat dalam rangkaian teknik analisis terkait retargeting. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok retargeting tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam retargeting dalam teknik analisis terkait retargeting</li>
    <li>Kerangka: tweening menginterpolasi gerak antar keyframe; kerangka kerja terkait: dua belas prinsip animasi membuat gerak meyakinkan</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti retargeting sebagaimana dirumuskan pakem kelompok Animasi 3D: skinning mengikat mesh ke rig lewat bobot verteks. Pembaca dikenalkan pada kosakata pokoknya — retargeting — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di teknik analisis terkait retargeting, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur retargeting diringkas oleh pakem kelompok berikut: dua belas prinsip animasi membuat gerak meyakinkan. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi retargeting pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus retargeting dari awal sampai akhir: rumusan soal, penerapan pakem motion capture merekam gerak aktor nyata pada retargeting, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data retargeting yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang retargeting dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam teknik analisis terkait retargeting. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan retargeting") dan subbab berikutnya ("Sintesis sementara mengenai retargeting") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan retargeting" sebagai bekal masuk; tanpa bekal itu, retargeting kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai retargeting", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Grafika, Antarmuka, dan Multimedia ditopang oleh pakem graph editor menyetel kurva interpolasi antar bingkai; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil retargeting sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>G. Sintesis sementara mengenai retargeting</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan retargeting secara tepat dalam rangkaian teknik analisis terkait retargeting. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok retargeting tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai retargeting dalam teknik analisis terkait retargeting</li>
    <li>Kerangka: pemetaan UV menentukan letak tekstur pada model; kerangka kerja terkait: motion capture merekam gerak aktor nyata</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah retargeting, dibaca persis dalam pakem kelompok Animasi 3D: dua belas prinsip animasi membuat gerak meyakinkan. Unsur istilah yang menyusunnya (retargeting) diurai lebih dulu, sebab kekeliruan pada teknik analisis terkait retargeting umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: graph editor menyetel kurva interpolasi antar bingkai. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks retargeting.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada retargeting, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang teknik analisis terkait retargeting yang memuat retargeting: diketahui dan ditanyakan ditulis lebih dulu, pakem pemetaan UV menentukan letak tekstur pada model diterapkan pada retargeting baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada retargeting diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada retargeting, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam teknik analisis terkait retargeting. Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam retargeting") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Perbandingan dengan pendekatan lain dalam retargeting" sebagai bekal masuk; tanpa bekal itu, retargeting kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal teknik analisis terkait retargeting untuk dipakai pada bab berikutnya, "Teknik analisis terkait aplikasi (film, game)". Pada peta cabang Grafika, Antarmuka, dan Multimedia, pokok ini bertumpu pada pakem tweening menginterpolasi gerak antar keyframe dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 12: Teknik analisis terkait aplikasi (film, game)</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Motion Capture: Mocap dan Retargeting" (Bidang Ilmu Komputer, cabang Grafika, Antarmuka, dan Multimedia, kelompok Animasi 3D). Isi bab bergerak melalui pengertian aplikasi (film, game) dan kedudukannya dalam bab ini; Batas keabsahan dan kegagalan model aplikasi (film, game); Salah tafsir yang lazim mengenai aplikasi (film, game); Pertanyaan terbuka terkait aplikasi (film, game). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan teknik analisis terkait aplikasi (film, game) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian aplikasi (film, game) dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (film, game) secara tepat dalam rangkaian teknik analisis terkait aplikasi (film, game). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai aplikasi (film — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian aplikasi (film dalam teknik analisis terkait aplikasi (film, game)</li>
    <li>Pokok game) pada subbab ini</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: dua belas prinsip animasi membuat gerak meyakinkan; kerangka kerja terkait: motion capture merekam gerak aktor nyata</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi (film, game) dipahami mengikuti pakem kelompok Animasi 3D — motion capture merekam gerak aktor nyata. Unsur istilah yang menyusunnya (aplikasi (film; game)) diurai lebih dulu, sebab kekeliruan pada teknik analisis terkait aplikasi (film, game) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi (film, game) bertumpu pada pakem kelompok ini: skinning mengikat mesh ke rig lewat bobot verteks. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi (film, game) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi teknik analisis terkait aplikasi (film, game) diambil kasus yang memuat aplikasi (film, lalu aplikasi (film, game) dikerjakan mengikuti pakem tweening menginterpolasi gerak antar keyframe sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi (film dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi (film, game) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini teknik analisis terkait aplikasi (film, game) dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Batas keabsahan dan kegagalan model aplikasi (film, game)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, aplikasi (film, game) meletakkan bekal bagi seluruh rangkaian teknik analisis terkait aplikasi (film, game). Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model aplikasi (film, game)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Grafika, Antarmuka, dan Multimedia, subbab ini menempati simpul yang menghubungkan teknik analisis terkait aplikasi (film, game) dengan pakem pemetaan UV menentukan letak tekstur pada model; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>B. Batas keabsahan dan kegagalan model aplikasi (film, game)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (film, game) secara tepat dalam rangkaian teknik analisis terkait aplikasi (film, game). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok aplikasi (film tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam teknik analisis terkait aplikasi (film, game)</li>
    <li>Pokok kegagalan model aplikasi (film pada subbab ini</li>
    <li>Pokok game) pada subbab ini</li>
    <li>Kerangka: dua belas prinsip animasi membuat gerak meyakinkan; dimensi hitung terkait: graph editor menyetel kurva interpolasi antar bingkai</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi (film, game) dipahami mengikuti pakem kelompok Animasi 3D — graph editor menyetel kurva interpolasi antar bingkai. Istilah penyusunnya — aplikasi (film; game) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam teknik analisis terkait aplikasi (film, game). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi (film, game) bertumpu pada pakem kelompok ini: motion capture merekam gerak aktor nyata. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi (film, game) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi teknik analisis terkait aplikasi (film, game) diambil kasus yang memuat aplikasi (film, lalu aplikasi (film, game) dikerjakan mengikuti pakem dua belas prinsip animasi membuat gerak meyakinkan sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi (film dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi (film, game) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini teknik analisis terkait aplikasi (film, game) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pengertian aplikasi (film, game) dan kedudukannya dalam bab ini") dan subbab berikutnya ("Salah tafsir yang lazim mengenai aplikasi (film, game)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian aplikasi (film, game) dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, aplikasi (film, game) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai aplikasi (film, game)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Grafika, Antarmuka, dan Multimedia, subbab ini menempati simpul yang menghubungkan teknik analisis terkait aplikasi (film, game) dengan pakem tweening menginterpolasi gerak antar keyframe; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>C. Salah tafsir yang lazim mengenai aplikasi (film, game)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (film, game) secara tepat dalam rangkaian teknik analisis terkait aplikasi (film, game). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil aplikasi (film dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai aplikasi (film dalam teknik analisis terkait aplikasi (film, game)</li>
    <li>Pokok game) pada subbab ini</li>
    <li>Kerangka: tweening menginterpolasi gerak antar keyframe; dimensi hitung terkait: motion capture merekam gerak aktor nyata</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi (film, game) dipahami mengikuti pakem kelompok Animasi 3D — tweening menginterpolasi gerak antar keyframe. Istilah penyusunnya — aplikasi (film; game) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam teknik analisis terkait aplikasi (film, game). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi (film, game) bertumpu pada pakem kelompok ini: skinning mengikat mesh ke rig lewat bobot verteks. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi (film, game) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi teknik analisis terkait aplikasi (film, game) diambil kasus yang memuat aplikasi (film, lalu aplikasi (film, game) dikerjakan mengikuti pakem dua belas prinsip animasi membuat gerak meyakinkan sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi (film dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi (film, game) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam teknik analisis terkait aplikasi (film, game). Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model aplikasi (film, game)") dan subbab berikutnya ("Pertanyaan terbuka terkait aplikasi (film, game)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model aplikasi (film, game)" sebagai bekal masuk; tanpa bekal itu, aplikasi (film, game) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait aplikasi (film, game)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Grafika, Antarmuka, dan Multimedia, subbab ini menempati simpul yang menghubungkan teknik analisis terkait aplikasi (film, game) dengan pakem pemetaan UV menentukan letak tekstur pada model; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada aplikasi (film, game), kekeliruan khas pembaca adalah tertukar antara aplikasi (film dan game), serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>D. Pertanyaan terbuka terkait aplikasi (film, game)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (film, game) secara tepat dalam rangkaian teknik analisis terkait aplikasi (film, game). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil aplikasi (film dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait aplikasi (film dalam teknik analisis terkait aplikasi (film, game)</li>
    <li>Pokok game) pada subbab ini</li>
    <li>Kerangka: tweening menginterpolasi gerak antar keyframe; kerangka kerja terkait: graph editor menyetel kurva interpolasi antar bingkai</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aplikasi (film, game) sebagaimana dirumuskan pakem kelompok Animasi 3D: tweening menginterpolasi gerak antar keyframe. Pembaca dikenalkan pada kosakata pokoknya — aplikasi (film; game) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di teknik analisis terkait aplikasi (film, game), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aplikasi (film, game) diringkas oleh pakem kelompok berikut: skinning mengikat mesh ke rig lewat bobot verteks. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aplikasi (film, game) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aplikasi (film dari awal sampai akhir: rumusan soal, penerapan pakem graph editor menyetel kurva interpolasi antar bingkai pada aplikasi (film, game), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aplikasi (film yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aplikasi (film, game) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini teknik analisis terkait aplikasi (film, game) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai aplikasi (film, game)") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan aplikasi (film, game)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai aplikasi (film, game)" sebagai bekal masuk; tanpa bekal itu, aplikasi (film, game) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan aplikasi (film, game)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Grafika, Antarmuka, dan Multimedia ditopang oleh pakem dua belas prinsip animasi membuat gerak meyakinkan; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aplikasi (film, game) sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>E. Teknik pengukuran yang terkait dengan aplikasi (film, game)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (film, game) secara tepat dalam rangkaian teknik analisis terkait aplikasi (film, game). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok aplikasi (film tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan aplikasi (film dalam teknik analisis terkait aplikasi (film, game)</li>
    <li>Pokok game) pada subbab ini</li>
    <li>Kerangka: pemetaan UV menentukan letak tekstur pada model; kerangka kerja terkait: tweening menginterpolasi gerak antar keyframe</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi (film, game), dibaca persis dalam pakem kelompok Animasi 3D: dua belas prinsip animasi membuat gerak meyakinkan. Unsur istilah yang menyusunnya (aplikasi (film; game)) diurai lebih dulu, sebab kekeliruan pada teknik analisis terkait aplikasi (film, game) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: skinning mengikat mesh ke rig lewat bobot verteks. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi (film, game).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi (film, game), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang teknik analisis terkait aplikasi (film, game) yang memuat aplikasi (film: diketahui dan ditanyakan ditulis lebih dulu, pakem pemetaan UV menentukan letak tekstur pada model diterapkan pada aplikasi (film, game) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi (film diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi (film, game), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam teknik analisis terkait aplikasi (film, game). Ruang subbab sebelumnya ("Pertanyaan terbuka terkait aplikasi (film, game)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait aplikasi (film, game)" sebagai bekal masuk; tanpa bekal itu, aplikasi (film, game) kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal teknik analisis terkait aplikasi (film, game) untuk dipakai pada bab berikutnya, "Pendalaman: aplikasi (film, game)". Pada peta cabang Grafika, Antarmuka, dan Multimedia, pokok ini bertumpu pada pakem motion capture merekam gerak aktor nyata dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada aplikasi (film, game) ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (skinning mengikat mesh ke rig lewat bobot verteks); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

</details>

<details>
<summary><h2>Bab 13: Pendalaman: aplikasi (film, game)</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Motion Capture: Mocap dan Retargeting" (Bidang Ilmu Komputer, cabang Grafika, Antarmuka, dan Multimedia, kelompok Animasi 3D). Isi bab bergerak melalui pengertian aplikasi (film, game) dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar aplikasi (film, game); Mekanisme aplikasi (film, game) langkah demi langkah; Penerapan aplikasi (film, game) pada kasus nyata. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan pendalaman: aplikasi (film, game) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian aplikasi (film, game) dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (film, game) secara tepat dalam rangkaian pendalaman: aplikasi (film, game). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil aplikasi (film dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian aplikasi (film dalam pendalaman: aplikasi (film, game)</li>
    <li>Pokok game) pada subbab ini</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: skinning mengikat mesh ke rig lewat bobot verteks; dimensi hitung terkait: dua belas prinsip animasi membuat gerak meyakinkan</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aplikasi (film, game) sebagaimana dirumuskan pakem kelompok Animasi 3D: motion capture merekam gerak aktor nyata. Istilah penyusunnya — aplikasi (film; game) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam pendalaman: aplikasi (film, game). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aplikasi (film, game) diringkas oleh pakem kelompok berikut: pemetaan UV menentukan letak tekstur pada model. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aplikasi (film, game) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aplikasi (film dari awal sampai akhir: rumusan soal, penerapan pakem skinning mengikat mesh ke rig lewat bobot verteks pada aplikasi (film, game), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aplikasi (film yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aplikasi (film, game) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini pendalaman: aplikasi (film, game) dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar aplikasi (film, game)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, aplikasi (film, game) meletakkan bekal bagi seluruh rangkaian pendalaman: aplikasi (film, game). Ke depan, hasilnya diteruskan ke "Besaran penentu dan hubungan dasar aplikasi (film, game)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Grafika, Antarmuka, dan Multimedia ditopang oleh pakem tweening menginterpolasi gerak antar keyframe; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aplikasi (film, game) sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar aplikasi (film, game)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (film, game) secara tepat dalam rangkaian pendalaman: aplikasi (film, game). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai aplikasi (film — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam pendalaman: aplikasi (film, game)</li>
    <li>Pokok hubungan dasar aplikasi (film pada subbab ini</li>
    <li>Pokok game) pada subbab ini</li>
    <li>Kerangka: tweening menginterpolasi gerak antar keyframe; kerangka kerja terkait: graph editor menyetel kurva interpolasi antar bingkai</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aplikasi (film, game) sebagaimana dirumuskan pakem kelompok Animasi 3D: motion capture merekam gerak aktor nyata. Pembaca dikenalkan pada kosakata pokoknya — aplikasi (film; game) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di pendalaman: aplikasi (film, game), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aplikasi (film, game) diringkas oleh pakem kelompok berikut: dua belas prinsip animasi membuat gerak meyakinkan. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aplikasi (film, game) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aplikasi (film dari awal sampai akhir: rumusan soal, penerapan pakem pemetaan UV menentukan letak tekstur pada model pada aplikasi (film, game), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aplikasi (film yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aplikasi (film, game) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini pendalaman: aplikasi (film, game) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pengertian aplikasi (film, game) dan kedudukannya dalam bab ini") dan subbab berikutnya ("Mekanisme aplikasi (film, game) langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian aplikasi (film, game) dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, aplikasi (film, game) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Mekanisme aplikasi (film, game) langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Grafika, Antarmuka, dan Multimedia ditopang oleh pakem tweening menginterpolasi gerak antar keyframe; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aplikasi (film, game) sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada aplikasi (film, game) rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam pendalaman: aplikasi (film, game). Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem dua belas prinsip animasi membuat gerak meyakinkan, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>C. Mekanisme aplikasi (film, game) langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (film, game) secara tepat dalam rangkaian pendalaman: aplikasi (film, game). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil aplikasi (film dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme aplikasi (film dalam pendalaman: aplikasi (film, game)</li>
    <li>Pokok game) langkah demi langkah pada subbab ini</li>
    <li>Kerangka: graph editor menyetel kurva interpolasi antar bingkai; kerangka kerja terkait: tweening menginterpolasi gerak antar keyframe</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aplikasi (film, game) sebagaimana dirumuskan pakem kelompok Animasi 3D: skinning mengikat mesh ke rig lewat bobot verteks. Pembaca dikenalkan pada kosakata pokoknya — aplikasi (film; game) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di pendalaman: aplikasi (film, game), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aplikasi (film, game) diringkas oleh pakem kelompok berikut: graph editor menyetel kurva interpolasi antar bingkai. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aplikasi (film, game) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aplikasi (film dari awal sampai akhir: rumusan soal, penerapan pakem dua belas prinsip animasi membuat gerak meyakinkan pada aplikasi (film, game), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aplikasi (film yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aplikasi (film, game) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pendalaman: aplikasi (film, game). Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar aplikasi (film, game)") dan subbab berikutnya ("Penerapan aplikasi (film, game) pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar aplikasi (film, game)" sebagai bekal masuk; tanpa bekal itu, aplikasi (film, game) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan aplikasi (film, game) pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Grafika, Antarmuka, dan Multimedia ditopang oleh pakem pemetaan UV menentukan letak tekstur pada model; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aplikasi (film, game) sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada aplikasi (film, game) rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam pendalaman: aplikasi (film, game). Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem graph editor menyetel kurva interpolasi antar bingkai, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>D. Penerapan aplikasi (film, game) pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (film, game) secara tepat dalam rangkaian pendalaman: aplikasi (film, game). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai aplikasi (film — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan aplikasi (film dalam pendalaman: aplikasi (film, game)</li>
    <li>Pokok game) pada kasus nyata pada subbab ini</li>
    <li>Kerangka: pemetaan UV menentukan letak tekstur pada model; dimensi hitung terkait: graph editor menyetel kurva interpolasi antar bingkai</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aplikasi (film, game) sebagaimana dirumuskan pakem kelompok Animasi 3D: dua belas prinsip animasi membuat gerak meyakinkan. Pembaca dikenalkan pada kosakata pokoknya — aplikasi (film; game) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di pendalaman: aplikasi (film, game), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aplikasi (film, game) diringkas oleh pakem kelompok berikut: tweening menginterpolasi gerak antar keyframe. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aplikasi (film, game) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aplikasi (film dari awal sampai akhir: rumusan soal, penerapan pakem motion capture merekam gerak aktor nyata pada aplikasi (film, game), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aplikasi (film yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aplikasi (film, game) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini pendalaman: aplikasi (film, game) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Mekanisme aplikasi (film, game) langkah demi langkah") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan aplikasi (film, game)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme aplikasi (film, game) langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, aplikasi (film, game) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan aplikasi (film, game)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Grafika, Antarmuka, dan Multimedia ditopang oleh pakem pemetaan UV menentukan letak tekstur pada model; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aplikasi (film, game) sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada aplikasi (film, game) rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam pendalaman: aplikasi (film, game). Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem tweening menginterpolasi gerak antar keyframe, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>E. Teknik pengukuran yang terkait dengan aplikasi (film, game)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (film, game) secara tepat dalam rangkaian pendalaman: aplikasi (film, game). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil aplikasi (film dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan aplikasi (film dalam pendalaman: aplikasi (film, game)</li>
    <li>Pokok game) pada subbab ini</li>
    <li>Kerangka: pemetaan UV menentukan letak tekstur pada model; kerangka kerja terkait: skinning mengikat mesh ke rig lewat bobot verteks</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi (film, game), dibaca persis dalam pakem kelompok Animasi 3D: graph editor menyetel kurva interpolasi antar bingkai. Istilah penyusunnya — aplikasi (film; game) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam pendalaman: aplikasi (film, game). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: dua belas prinsip animasi membuat gerak meyakinkan. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi (film, game).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi (film, game), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang pendalaman: aplikasi (film, game) yang memuat aplikasi (film: diketahui dan ditanyakan ditulis lebih dulu, pakem motion capture merekam gerak aktor nyata diterapkan pada aplikasi (film, game) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi (film diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi (film, game), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini pendalaman: aplikasi (film, game) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Penerapan aplikasi (film, game) pada kasus nyata") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam aplikasi (film, game)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan aplikasi (film, game) pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, aplikasi (film, game) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam aplikasi (film, game)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Grafika, Antarmuka, dan Multimedia, pokok ini bertumpu pada pakem tweening menginterpolasi gerak antar keyframe dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada aplikasi (film, game) ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (dua belas prinsip animasi membuat gerak meyakinkan); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>F. Perbandingan dengan pendekatan lain dalam aplikasi (film, game)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (film, game) secara tepat dalam rangkaian pendalaman: aplikasi (film, game). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai aplikasi (film — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam aplikasi (film dalam pendalaman: aplikasi (film, game)</li>
    <li>Pokok game) pada subbab ini</li>
    <li>Kerangka: pemetaan UV menentukan letak tekstur pada model; dimensi hitung terkait: dua belas prinsip animasi membuat gerak meyakinkan</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi (film, game), dibaca persis dalam pakem kelompok Animasi 3D: tweening menginterpolasi gerak antar keyframe. Istilah penyusunnya — aplikasi (film; game) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam pendalaman: aplikasi (film, game). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: skinning mengikat mesh ke rig lewat bobot verteks. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi (film, game).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi (film, game), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang pendalaman: aplikasi (film, game) yang memuat aplikasi (film: diketahui dan ditanyakan ditulis lebih dulu, pakem pemetaan UV menentukan letak tekstur pada model diterapkan pada aplikasi (film, game) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi (film diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi (film, game), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pendalaman: aplikasi (film, game). Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan aplikasi (film, game)") dan subbab berikutnya ("Sintesis sementara mengenai aplikasi (film, game)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan aplikasi (film, game)" sebagai bekal masuk; tanpa bekal itu, aplikasi (film, game) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai aplikasi (film, game)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Grafika, Antarmuka, dan Multimedia, pokok ini bertumpu pada pakem motion capture merekam gerak aktor nyata dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>G. Sintesis sementara mengenai aplikasi (film, game)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (film, game) secara tepat dalam rangkaian pendalaman: aplikasi (film, game). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok aplikasi (film tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai aplikasi (film dalam pendalaman: aplikasi (film, game)</li>
    <li>Pokok game) pada subbab ini</li>
    <li>Kerangka: pemetaan UV menentukan letak tekstur pada model; kerangka kerja terkait: skinning mengikat mesh ke rig lewat bobot verteks</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aplikasi (film, game) sebagaimana dirumuskan pakem kelompok Animasi 3D: motion capture merekam gerak aktor nyata. Unsur istilah yang menyusunnya (aplikasi (film; game)) diurai lebih dulu, sebab kekeliruan pada pendalaman: aplikasi (film, game) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aplikasi (film, game) diringkas oleh pakem kelompok berikut: tweening menginterpolasi gerak antar keyframe. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aplikasi (film, game) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aplikasi (film dari awal sampai akhir: rumusan soal, penerapan pakem skinning mengikat mesh ke rig lewat bobot verteks pada aplikasi (film, game), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aplikasi (film yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aplikasi (film, game) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pendalaman: aplikasi (film, game). Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam aplikasi (film, game)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Perbandingan dengan pendekatan lain dalam aplikasi (film, game)" sebagai bekal masuk; tanpa bekal itu, aplikasi (film, game) kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal pendalaman: aplikasi (film, game) untuk dipakai pada bab berikutnya, "Pertanyaan terbuka seputar aplikasi (film, game)". Kedudukan subbab ini pada cabang Grafika, Antarmuka, dan Multimedia ditopang oleh pakem dua belas prinsip animasi membuat gerak meyakinkan; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aplikasi (film, game) sebagai bahan mentahnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 14: Pertanyaan terbuka seputar aplikasi (film, game)</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Motion Capture: Mocap dan Retargeting" (Bidang Ilmu Komputer, cabang Grafika, Antarmuka, dan Multimedia, kelompok Animasi 3D). Isi bab bergerak melalui pengertian aplikasi (film, game) dan kedudukannya dalam bab ini; Batas keabsahan dan kegagalan model aplikasi (film, game); Teknik pengukuran yang terkait dengan aplikasi (film, game); Perbandingan dengan pendekatan lain dalam aplikasi (film, game). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan pertanyaan terbuka seputar aplikasi (film, game) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian aplikasi (film, game) dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (film, game) secara tepat dalam rangkaian pertanyaan terbuka seputar aplikasi (film, game). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil aplikasi (film dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian aplikasi (film dalam pertanyaan terbuka seputar aplikasi (film, game)</li>
    <li>Pokok game) pada subbab ini</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: pemetaan UV menentukan letak tekstur pada model; kerangka kerja terkait: motion capture merekam gerak aktor nyata</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi (film, game), dibaca persis dalam pakem kelompok Animasi 3D: graph editor menyetel kurva interpolasi antar bingkai. Pembaca dikenalkan pada kosakata pokoknya — aplikasi (film; game) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di pertanyaan terbuka seputar aplikasi (film, game), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: tweening menginterpolasi gerak antar keyframe. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi (film, game).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi (film, game), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang pertanyaan terbuka seputar aplikasi (film, game) yang memuat aplikasi (film: diketahui dan ditanyakan ditulis lebih dulu, pakem skinning mengikat mesh ke rig lewat bobot verteks diterapkan pada aplikasi (film, game) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi (film diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi (film, game), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pertanyaan terbuka seputar aplikasi (film, game). Ruang subbab berikutnya ("Batas keabsahan dan kegagalan model aplikasi (film, game)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, aplikasi (film, game) meletakkan bekal bagi seluruh rangkaian pertanyaan terbuka seputar aplikasi (film, game). Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model aplikasi (film, game)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Grafika, Antarmuka, dan Multimedia, pokok ini bertumpu pada pakem motion capture merekam gerak aktor nyata dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>B. Batas keabsahan dan kegagalan model aplikasi (film, game)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (film, game) secara tepat dalam rangkaian pertanyaan terbuka seputar aplikasi (film, game). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil aplikasi (film dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam pertanyaan terbuka seputar aplikasi (film, game)</li>
    <li>Pokok kegagalan model aplikasi (film pada subbab ini</li>
    <li>Pokok game) pada subbab ini</li>
    <li>Kerangka: graph editor menyetel kurva interpolasi antar bingkai; dimensi hitung terkait: motion capture merekam gerak aktor nyata</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi (film, game), dibaca persis dalam pakem kelompok Animasi 3D: pemetaan UV menentukan letak tekstur pada model. Pembaca dikenalkan pada kosakata pokoknya — aplikasi (film; game) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di pertanyaan terbuka seputar aplikasi (film, game), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: skinning mengikat mesh ke rig lewat bobot verteks. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi (film, game).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi (film, game), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang pertanyaan terbuka seputar aplikasi (film, game) yang memuat aplikasi (film: diketahui dan ditanyakan ditulis lebih dulu, pakem dua belas prinsip animasi membuat gerak meyakinkan diterapkan pada aplikasi (film, game) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi (film diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi (film, game), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini pertanyaan terbuka seputar aplikasi (film, game) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pengertian aplikasi (film, game) dan kedudukannya dalam bab ini") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan aplikasi (film, game)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian aplikasi (film, game) dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, aplikasi (film, game) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan aplikasi (film, game)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Grafika, Antarmuka, dan Multimedia, pokok ini bertumpu pada pakem graph editor menyetel kurva interpolasi antar bingkai dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>C. Teknik pengukuran yang terkait dengan aplikasi (film, game)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (film, game) secara tepat dalam rangkaian pertanyaan terbuka seputar aplikasi (film, game). Pada akhir subbab, pembaca sanggup membedakan aplikasi (film dari game) dan memilih pendekatan yang tepat untuk masing-masing di dalam pertanyaan terbuka seputar aplikasi (film, game).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan aplikasi (film dalam pertanyaan terbuka seputar aplikasi (film, game)</li>
    <li>Pokok game) pada subbab ini</li>
    <li>Kerangka: pemetaan UV menentukan letak tekstur pada model; kerangka kerja terkait: motion capture merekam gerak aktor nyata</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi (film, game) dipahami mengikuti pakem kelompok Animasi 3D — tweening menginterpolasi gerak antar keyframe. Pembaca dikenalkan pada kosakata pokoknya — aplikasi (film; game) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di pertanyaan terbuka seputar aplikasi (film, game), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi (film, game) bertumpu pada pakem kelompok ini: graph editor menyetel kurva interpolasi antar bingkai. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi (film, game) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi pertanyaan terbuka seputar aplikasi (film, game) diambil kasus yang memuat aplikasi (film, lalu aplikasi (film, game) dikerjakan mengikuti pakem pemetaan UV menentukan letak tekstur pada model sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi (film dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi (film, game) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pertanyaan terbuka seputar aplikasi (film, game). Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model aplikasi (film, game)") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam aplikasi (film, game)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model aplikasi (film, game)" sebagai bekal masuk; tanpa bekal itu, aplikasi (film, game) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam aplikasi (film, game)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Grafika, Antarmuka, dan Multimedia, subbab ini menempati simpul yang menghubungkan pertanyaan terbuka seputar aplikasi (film, game) dengan pakem motion capture merekam gerak aktor nyata; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada aplikasi (film, game), kekeliruan khas pembaca adalah tertukar antara aplikasi (film dan game), serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>D. Perbandingan dengan pendekatan lain dalam aplikasi (film, game)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (film, game) secara tepat dalam rangkaian pertanyaan terbuka seputar aplikasi (film, game). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil aplikasi (film dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam aplikasi (film dalam pertanyaan terbuka seputar aplikasi (film, game)</li>
    <li>Pokok game) pada subbab ini</li>
    <li>Kerangka: motion capture merekam gerak aktor nyata; kerangka kerja terkait: tweening menginterpolasi gerak antar keyframe</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi (film, game), dibaca persis dalam pakem kelompok Animasi 3D: graph editor menyetel kurva interpolasi antar bingkai. Unsur istilah yang menyusunnya (aplikasi (film; game)) diurai lebih dulu, sebab kekeliruan pada pertanyaan terbuka seputar aplikasi (film, game) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: skinning mengikat mesh ke rig lewat bobot verteks. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi (film, game).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi (film, game), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang pertanyaan terbuka seputar aplikasi (film, game) yang memuat aplikasi (film: diketahui dan ditanyakan ditulis lebih dulu, pakem motion capture merekam gerak aktor nyata diterapkan pada aplikasi (film, game) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi (film diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi (film, game), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini pertanyaan terbuka seputar aplikasi (film, game) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan aplikasi (film, game)") dan subbab berikutnya ("Sintesis sementara mengenai aplikasi (film, game)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan aplikasi (film, game)" sebagai bekal masuk; tanpa bekal itu, aplikasi (film, game) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai aplikasi (film, game)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Grafika, Antarmuka, dan Multimedia, pokok ini bertumpu pada pakem dua belas prinsip animasi membuat gerak meyakinkan dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>E. Sintesis sementara mengenai aplikasi (film, game)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (film, game) secara tepat dalam rangkaian pertanyaan terbuka seputar aplikasi (film, game). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok aplikasi (film tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai aplikasi (film dalam pertanyaan terbuka seputar aplikasi (film, game)</li>
    <li>Pokok game) pada subbab ini</li>
    <li>Kerangka: dua belas prinsip animasi membuat gerak meyakinkan; kerangka kerja terkait: pemetaan UV menentukan letak tekstur pada model</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aplikasi (film, game) sebagaimana dirumuskan pakem kelompok Animasi 3D: pemetaan UV menentukan letak tekstur pada model. Unsur istilah yang menyusunnya (aplikasi (film; game)) diurai lebih dulu, sebab kekeliruan pada pertanyaan terbuka seputar aplikasi (film, game) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aplikasi (film, game) diringkas oleh pakem kelompok berikut: graph editor menyetel kurva interpolasi antar bingkai. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aplikasi (film, game) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aplikasi (film dari awal sampai akhir: rumusan soal, penerapan pakem tweening menginterpolasi gerak antar keyframe pada aplikasi (film, game), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aplikasi (film yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aplikasi (film, game) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pertanyaan terbuka seputar aplikasi (film, game). Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam aplikasi (film, game)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Perbandingan dengan pendekatan lain dalam aplikasi (film, game)" sebagai bekal masuk; tanpa bekal itu, aplikasi (film, game) kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal pertanyaan terbuka seputar aplikasi (film, game) untuk dipakai pada bab berikutnya, "Besaran dan hubungan kunci pada motion capture (optical, inertial, video-based". Kedudukan subbab ini pada cabang Grafika, Antarmuka, dan Multimedia ditopang oleh pakem motion capture merekam gerak aktor nyata; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aplikasi (film, game) sebagai bahan mentahnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 15: Besaran dan hubungan kunci pada motion capture (optical, inertial, video-based</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Motion Capture: Mocap dan Retargeting" (Bidang Ilmu Komputer, cabang Grafika, Antarmuka, dan Multimedia, kelompok Animasi 3D). Isi bab bergerak melalui mekanisme motion capture (optical, inertial, video-based langkah demi langkah; Bukti, data, dan contoh pendukung motion capture (optical, inertial, video-based; Pertanyaan terbuka terkait motion capture (optical, inertial, video-based; Sejarah singkat pemahaman tentang motion capture (optical, inertial, video-based. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan besaran dan hubungan kunci pada motion capture (optical, inertial, video-based sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Mekanisme motion capture (optical, inertial, video-based langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan motion capture (optical, inertial, video-based secara tepat dalam rangkaian besaran dan hubungan kunci pada motion capture (optical, inertial, video-based. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil motion capture (optical dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme motion capture (optical dalam besaran dan hubungan kunci pada motion capture (optical, inertial, video-based</li>
    <li>Pokok inertial pada subbab ini</li>
    <li>Pokok video-based langkah demi langkah pada subbab ini</li>
    <li>Kerangka: tweening menginterpolasi gerak antar keyframe; dimensi hitung terkait: skinning mengikat mesh ke rig lewat bobot verteks</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti motion capture (optical, inertial, video-based sebagaimana dirumuskan pakem kelompok Animasi 3D: motion capture merekam gerak aktor nyata. Pembaca dikenalkan pada kosakata pokoknya — motion capture (optical; inertial; video-based — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di besaran dan hubungan kunci pada motion capture (optical, inertial, video-based, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur motion capture (optical, inertial, video-based diringkas oleh pakem kelompok berikut: graph editor menyetel kurva interpolasi antar bingkai. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi motion capture (optical, inertial, video-based pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus motion capture (optical dari awal sampai akhir: rumusan soal, penerapan pakem tweening menginterpolasi gerak antar keyframe pada motion capture (optical, inertial, video-based, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data motion capture (optical yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang motion capture (optical, inertial, video-based dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam besaran dan hubungan kunci pada motion capture (optical, inertial, video-based. Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung motion capture (optical, inertial, video-based") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, motion capture (optical, inertial, video-based meletakkan bekal bagi seluruh rangkaian besaran dan hubungan kunci pada motion capture (optical, inertial, video-based. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung motion capture (optical, inertial, video-based", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Grafika, Antarmuka, dan Multimedia ditopang oleh pakem skinning mengikat mesh ke rig lewat bobot verteks; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil motion capture (optical, inertial, video-based sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada motion capture (optical, inertial, video-based rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam besaran dan hubungan kunci pada motion capture (optical, inertial, video-based. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem graph editor menyetel kurva interpolasi antar bingkai, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung motion capture (optical, inertial, video-based</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan motion capture (optical, inertial, video-based secara tepat dalam rangkaian besaran dan hubungan kunci pada motion capture (optical, inertial, video-based. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil motion capture (optical dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam besaran dan hubungan kunci pada motion capture (optical, inertial, video-based</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung motion capture (optical pada subbab ini</li>
    <li>Kerangka: tweening menginterpolasi gerak antar keyframe; kerangka kerja terkait: dua belas prinsip animasi membuat gerak meyakinkan</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah motion capture (optical, inertial, video-based, dibaca persis dalam pakem kelompok Animasi 3D: motion capture merekam gerak aktor nyata. Unsur istilah yang menyusunnya (motion capture (optical; inertial; video-based) diurai lebih dulu, sebab kekeliruan pada besaran dan hubungan kunci pada motion capture (optical, inertial, video-based umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: pemetaan UV menentukan letak tekstur pada model. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks motion capture (optical, inertial, video-based.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada motion capture (optical, inertial, video-based, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang besaran dan hubungan kunci pada motion capture (optical, inertial, video-based yang memuat motion capture (optical: diketahui dan ditanyakan ditulis lebih dulu, pakem skinning mengikat mesh ke rig lewat bobot verteks diterapkan pada motion capture (optical, inertial, video-based baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada motion capture (optical diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada motion capture (optical, inertial, video-based, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam besaran dan hubungan kunci pada motion capture (optical, inertial, video-based. Ruang subbab sebelumnya ("Mekanisme motion capture (optical, inertial, video-based langkah demi langkah") dan subbab berikutnya ("Pertanyaan terbuka terkait motion capture (optical, inertial, video-based") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme motion capture (optical, inertial, video-based langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, motion capture (optical, inertial, video-based kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait motion capture (optical, inertial, video-based", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Grafika, Antarmuka, dan Multimedia, pokok ini bertumpu pada pakem tweening menginterpolasi gerak antar keyframe dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>C. Pertanyaan terbuka terkait motion capture (optical, inertial, video-based</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan motion capture (optical, inertial, video-based secara tepat dalam rangkaian besaran dan hubungan kunci pada motion capture (optical, inertial, video-based. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai motion capture (optical — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait motion capture (optical dalam besaran dan hubungan kunci pada motion capture (optical, inertial, video-based</li>
    <li>Pokok inertial pada subbab ini</li>
    <li>Pokok video-based pada subbab ini</li>
    <li>Kerangka: pemetaan UV menentukan letak tekstur pada model; kerangka kerja terkait: skinning mengikat mesh ke rig lewat bobot verteks</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti motion capture (optical, inertial, video-based sebagaimana dirumuskan pakem kelompok Animasi 3D: motion capture merekam gerak aktor nyata. Unsur istilah yang menyusunnya (motion capture (optical; inertial; video-based) diurai lebih dulu, sebab kekeliruan pada besaran dan hubungan kunci pada motion capture (optical, inertial, video-based umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur motion capture (optical, inertial, video-based diringkas oleh pakem kelompok berikut: pemetaan UV menentukan letak tekstur pada model. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi motion capture (optical, inertial, video-based pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus motion capture (optical dari awal sampai akhir: rumusan soal, penerapan pakem dua belas prinsip animasi membuat gerak meyakinkan pada motion capture (optical, inertial, video-based, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data motion capture (optical yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang motion capture (optical, inertial, video-based dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam besaran dan hubungan kunci pada motion capture (optical, inertial, video-based. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung motion capture (optical, inertial, video-based") dan subbab berikutnya ("Sejarah singkat pemahaman tentang motion capture (optical, inertial, video-based") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung motion capture (optical, inertial, video-based" sebagai bekal masuk; tanpa bekal itu, motion capture (optical, inertial, video-based kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang motion capture (optical, inertial, video-based", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Grafika, Antarmuka, dan Multimedia ditopang oleh pakem tweening menginterpolasi gerak antar keyframe; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil motion capture (optical, inertial, video-based sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>D. Sejarah singkat pemahaman tentang motion capture (optical, inertial, video-based</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan motion capture (optical, inertial, video-based secara tepat dalam rangkaian besaran dan hubungan kunci pada motion capture (optical, inertial, video-based. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil motion capture (optical dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang motion capture (optical dalam besaran dan hubungan kunci pada motion capture (optical, inertial, video-based</li>
    <li>Pokok inertial pada subbab ini</li>
    <li>Pokok video-based pada subbab ini</li>
    <li>Kerangka: tweening menginterpolasi gerak antar keyframe; kerangka kerja terkait: dua belas prinsip animasi membuat gerak meyakinkan</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti motion capture (optical, inertial, video-based sebagaimana dirumuskan pakem kelompok Animasi 3D: motion capture merekam gerak aktor nyata. Unsur istilah yang menyusunnya (motion capture (optical; inertial; video-based) diurai lebih dulu, sebab kekeliruan pada besaran dan hubungan kunci pada motion capture (optical, inertial, video-based umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur motion capture (optical, inertial, video-based diringkas oleh pakem kelompok berikut: skinning mengikat mesh ke rig lewat bobot verteks. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi motion capture (optical, inertial, video-based pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus motion capture (optical dari awal sampai akhir: rumusan soal, penerapan pakem pemetaan UV menentukan letak tekstur pada model pada motion capture (optical, inertial, video-based, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data motion capture (optical yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang motion capture (optical, inertial, video-based dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam besaran dan hubungan kunci pada motion capture (optical, inertial, video-based. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait motion capture (optical, inertial, video-based") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam motion capture (optical, inertial, video-based") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait motion capture (optical, inertial, video-based" sebagai bekal masuk; tanpa bekal itu, motion capture (optical, inertial, video-based kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam motion capture (optical, inertial, video-based", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Grafika, Antarmuka, dan Multimedia ditopang oleh pakem tweening menginterpolasi gerak antar keyframe; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil motion capture (optical, inertial, video-based sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>E. Perbandingan dengan pendekatan lain dalam motion capture (optical, inertial, video-based</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan motion capture (optical, inertial, video-based secara tepat dalam rangkaian besaran dan hubungan kunci pada motion capture (optical, inertial, video-based. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok motion capture (optical tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam motion capture (optical dalam besaran dan hubungan kunci pada motion capture (optical, inertial, video-based</li>
    <li>Pokok inertial pada subbab ini</li>
    <li>Pokok video-based pada subbab ini</li>
    <li>Kerangka: motion capture merekam gerak aktor nyata; dimensi hitung terkait: dua belas prinsip animasi membuat gerak meyakinkan</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti motion capture (optical, inertial, video-based sebagaimana dirumuskan pakem kelompok Animasi 3D: motion capture merekam gerak aktor nyata. Pembaca dikenalkan pada kosakata pokoknya — motion capture (optical; inertial; video-based — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di besaran dan hubungan kunci pada motion capture (optical, inertial, video-based, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur motion capture (optical, inertial, video-based diringkas oleh pakem kelompok berikut: pemetaan UV menentukan letak tekstur pada model. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi motion capture (optical, inertial, video-based pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus motion capture (optical dari awal sampai akhir: rumusan soal, penerapan pakem skinning mengikat mesh ke rig lewat bobot verteks pada motion capture (optical, inertial, video-based, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data motion capture (optical yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang motion capture (optical, inertial, video-based dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam besaran dan hubungan kunci pada motion capture (optical, inertial, video-based. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang motion capture (optical, inertial, video-based") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang motion capture (optical, inertial, video-based" sebagai bekal masuk; tanpa bekal itu, motion capture (optical, inertial, video-based kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal besaran dan hubungan kunci pada motion capture (optical, inertial, video-based untuk dipakai pada bab berikutnya, "Bukti dan data mengenai aplikasi (film, game)". Kedudukan subbab ini pada cabang Grafika, Antarmuka, dan Multimedia ditopang oleh pakem graph editor menyetel kurva interpolasi antar bingkai; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil motion capture (optical, inertial, video-based sebagai bahan mentahnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 16: Bukti dan data mengenai aplikasi (film, game)</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Motion Capture: Mocap dan Retargeting" (Bidang Ilmu Komputer, cabang Grafika, Antarmuka, dan Multimedia, kelompok Animasi 3D). Isi bab bergerak melalui pengertian aplikasi (film, game) dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar aplikasi (film, game); Salah tafsir yang lazim mengenai aplikasi (film, game); Sejarah singkat pemahaman tentang aplikasi (film, game). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan bukti dan data mengenai aplikasi (film, game) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian aplikasi (film, game) dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (film, game) secara tepat dalam rangkaian bukti dan data mengenai aplikasi (film, game). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai aplikasi (film — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian aplikasi (film dalam bukti dan data mengenai aplikasi (film, game)</li>
    <li>Pokok game) pada subbab ini</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: pemetaan UV menentukan letak tekstur pada model; kerangka kerja terkait: graph editor menyetel kurva interpolasi antar bingkai</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aplikasi (film, game) sebagaimana dirumuskan pakem kelompok Animasi 3D: dua belas prinsip animasi membuat gerak meyakinkan. Pembaca dikenalkan pada kosakata pokoknya — aplikasi (film; game) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di bukti dan data mengenai aplikasi (film, game), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aplikasi (film, game) diringkas oleh pakem kelompok berikut: graph editor menyetel kurva interpolasi antar bingkai. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aplikasi (film, game) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aplikasi (film dari awal sampai akhir: rumusan soal, penerapan pakem motion capture merekam gerak aktor nyata pada aplikasi (film, game), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aplikasi (film yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aplikasi (film, game) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam bukti dan data mengenai aplikasi (film, game). Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar aplikasi (film, game)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, aplikasi (film, game) meletakkan bekal bagi seluruh rangkaian bukti dan data mengenai aplikasi (film, game). Ke depan, hasilnya diteruskan ke "Besaran penentu dan hubungan dasar aplikasi (film, game)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Grafika, Antarmuka, dan Multimedia ditopang oleh pakem skinning mengikat mesh ke rig lewat bobot verteks; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aplikasi (film, game) sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar aplikasi (film, game)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (film, game) secara tepat dalam rangkaian bukti dan data mengenai aplikasi (film, game). Pada akhir subbab, pembaca sanggup membedakan aplikasi (film dari game) dan memilih pendekatan yang tepat untuk masing-masing di dalam bukti dan data mengenai aplikasi (film, game).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam bukti dan data mengenai aplikasi (film, game)</li>
    <li>Pokok hubungan dasar aplikasi (film pada subbab ini</li>
    <li>Pokok game) pada subbab ini</li>
    <li>Kerangka: graph editor menyetel kurva interpolasi antar bingkai; dimensi hitung terkait: tweening menginterpolasi gerak antar keyframe</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi (film, game), dibaca persis dalam pakem kelompok Animasi 3D: pemetaan UV menentukan letak tekstur pada model. Pembaca dikenalkan pada kosakata pokoknya — aplikasi (film; game) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di bukti dan data mengenai aplikasi (film, game), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: dua belas prinsip animasi membuat gerak meyakinkan. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi (film, game).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi (film, game), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang bukti dan data mengenai aplikasi (film, game) yang memuat aplikasi (film: diketahui dan ditanyakan ditulis lebih dulu, pakem skinning mengikat mesh ke rig lewat bobot verteks diterapkan pada aplikasi (film, game) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi (film diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi (film, game), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam bukti dan data mengenai aplikasi (film, game). Ruang subbab sebelumnya ("Pengertian aplikasi (film, game) dan kedudukannya dalam bab ini") dan subbab berikutnya ("Salah tafsir yang lazim mengenai aplikasi (film, game)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian aplikasi (film, game) dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, aplikasi (film, game) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai aplikasi (film, game)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Grafika, Antarmuka, dan Multimedia, pokok ini bertumpu pada pakem tweening menginterpolasi gerak antar keyframe dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada aplikasi (film, game) ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (dua belas prinsip animasi membuat gerak meyakinkan); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>C. Salah tafsir yang lazim mengenai aplikasi (film, game)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (film, game) secara tepat dalam rangkaian bukti dan data mengenai aplikasi (film, game). Pada akhir subbab, pembaca sanggup membedakan aplikasi (film dari game) dan memilih pendekatan yang tepat untuk masing-masing di dalam bukti dan data mengenai aplikasi (film, game).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai aplikasi (film dalam bukti dan data mengenai aplikasi (film, game)</li>
    <li>Pokok game) pada subbab ini</li>
    <li>Kerangka: tweening menginterpolasi gerak antar keyframe; dimensi hitung terkait: graph editor menyetel kurva interpolasi antar bingkai</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi (film, game), dibaca persis dalam pakem kelompok Animasi 3D: graph editor menyetel kurva interpolasi antar bingkai. Istilah penyusunnya — aplikasi (film; game) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam bukti dan data mengenai aplikasi (film, game). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: tweening menginterpolasi gerak antar keyframe. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi (film, game).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi (film, game), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang bukti dan data mengenai aplikasi (film, game) yang memuat aplikasi (film: diketahui dan ditanyakan ditulis lebih dulu, pakem dua belas prinsip animasi membuat gerak meyakinkan diterapkan pada aplikasi (film, game) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi (film diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi (film, game), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam bukti dan data mengenai aplikasi (film, game). Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar aplikasi (film, game)") dan subbab berikutnya ("Sejarah singkat pemahaman tentang aplikasi (film, game)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar aplikasi (film, game)" sebagai bekal masuk; tanpa bekal itu, aplikasi (film, game) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang aplikasi (film, game)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Grafika, Antarmuka, dan Multimedia, pokok ini bertumpu pada pakem skinning mengikat mesh ke rig lewat bobot verteks dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada aplikasi (film, game) ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (tweening menginterpolasi gerak antar keyframe); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>D. Sejarah singkat pemahaman tentang aplikasi (film, game)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (film, game) secara tepat dalam rangkaian bukti dan data mengenai aplikasi (film, game). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai aplikasi (film — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang aplikasi (film dalam bukti dan data mengenai aplikasi (film, game)</li>
    <li>Pokok game) pada subbab ini</li>
    <li>Kerangka: pemetaan UV menentukan letak tekstur pada model; dimensi hitung terkait: motion capture merekam gerak aktor nyata</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi (film, game), dibaca persis dalam pakem kelompok Animasi 3D: motion capture merekam gerak aktor nyata. Pembaca dikenalkan pada kosakata pokoknya — aplikasi (film; game) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di bukti dan data mengenai aplikasi (film, game), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: skinning mengikat mesh ke rig lewat bobot verteks. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi (film, game).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi (film, game), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang bukti dan data mengenai aplikasi (film, game) yang memuat aplikasi (film: diketahui dan ditanyakan ditulis lebih dulu, pakem graph editor menyetel kurva interpolasi antar bingkai diterapkan pada aplikasi (film, game) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi (film diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi (film, game), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam bukti dan data mengenai aplikasi (film, game). Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai aplikasi (film, game)") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan aplikasi (film, game)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai aplikasi (film, game)" sebagai bekal masuk; tanpa bekal itu, aplikasi (film, game) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan aplikasi (film, game)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Grafika, Antarmuka, dan Multimedia, pokok ini bertumpu pada pakem tweening menginterpolasi gerak antar keyframe dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>E. Teknik pengukuran yang terkait dengan aplikasi (film, game)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (film, game) secara tepat dalam rangkaian bukti dan data mengenai aplikasi (film, game). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil aplikasi (film dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan aplikasi (film dalam bukti dan data mengenai aplikasi (film, game)</li>
    <li>Pokok game) pada subbab ini</li>
    <li>Kerangka: skinning mengikat mesh ke rig lewat bobot verteks; dimensi hitung terkait: motion capture merekam gerak aktor nyata</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi (film, game) dipahami mengikuti pakem kelompok Animasi 3D — motion capture merekam gerak aktor nyata. Istilah penyusunnya — aplikasi (film; game) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam bukti dan data mengenai aplikasi (film, game). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi (film, game) bertumpu pada pakem kelompok ini: pemetaan UV menentukan letak tekstur pada model. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi (film, game) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi bukti dan data mengenai aplikasi (film, game) diambil kasus yang memuat aplikasi (film, lalu aplikasi (film, game) dikerjakan mengikuti pakem tweening menginterpolasi gerak antar keyframe sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi (film dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi (film, game) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam bukti dan data mengenai aplikasi (film, game). Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang aplikasi (film, game)") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam aplikasi (film, game)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang aplikasi (film, game)" sebagai bekal masuk; tanpa bekal itu, aplikasi (film, game) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam aplikasi (film, game)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Grafika, Antarmuka, dan Multimedia, subbab ini menempati simpul yang menghubungkan bukti dan data mengenai aplikasi (film, game) dengan pakem graph editor menyetel kurva interpolasi antar bingkai; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada aplikasi (film, game), kekeliruan khas pembaca adalah tertukar antara aplikasi (film dan game), serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>F. Perbandingan dengan pendekatan lain dalam aplikasi (film, game)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (film, game) secara tepat dalam rangkaian bukti dan data mengenai aplikasi (film, game). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok aplikasi (film tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam aplikasi (film dalam bukti dan data mengenai aplikasi (film, game)</li>
    <li>Pokok game) pada subbab ini</li>
    <li>Kerangka: dua belas prinsip animasi membuat gerak meyakinkan; dimensi hitung terkait: skinning mengikat mesh ke rig lewat bobot verteks</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi (film, game) dipahami mengikuti pakem kelompok Animasi 3D — tweening menginterpolasi gerak antar keyframe. Unsur istilah yang menyusunnya (aplikasi (film; game)) diurai lebih dulu, sebab kekeliruan pada bukti dan data mengenai aplikasi (film, game) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi (film, game) bertumpu pada pakem kelompok ini: dua belas prinsip animasi membuat gerak meyakinkan. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi (film, game) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi bukti dan data mengenai aplikasi (film, game) diambil kasus yang memuat aplikasi (film, lalu aplikasi (film, game) dikerjakan mengikuti pakem motion capture merekam gerak aktor nyata sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi (film dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi (film, game) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam bukti dan data mengenai aplikasi (film, game). Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan aplikasi (film, game)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan aplikasi (film, game)" sebagai bekal masuk; tanpa bekal itu, aplikasi (film, game) kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal bukti dan data mengenai aplikasi (film, game) untuk dipakai pada bab berikutnya, "Keterkaitan aplikasi industri (Jakarta studio) dengan bahasan lain di buku ini". Dalam susunan cabang Grafika, Antarmuka, dan Multimedia, subbab ini menempati simpul yang menghubungkan bukti dan data mengenai aplikasi (film, game) dengan pakem skinning mengikat mesh ke rig lewat bobot verteks; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 17: Keterkaitan aplikasi industri (Jakarta studio) dengan bahasan lain di buku ini</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Motion Capture: Mocap dan Retargeting" (Bidang Ilmu Komputer, cabang Grafika, Antarmuka, dan Multimedia, kelompok Animasi 3D). Isi bab bergerak melalui penerapan aplikasi industri (Jakarta studio) pada kasus nyata; Batas keabsahan dan kegagalan model aplikasi industri (Jakarta studio); Pertanyaan terbuka terkait aplikasi industri (Jakarta studio); Teknik pengukuran yang terkait dengan aplikasi industri (Jakarta studio). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan keterkaitan aplikasi industri (Jakarta studio) dengan bahasan lain di buku ini sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Penerapan aplikasi industri (Jakarta studio) pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi industri (Jakarta studio) secara tepat dalam rangkaian keterkaitan aplikasi industri (Jakarta studio) dengan bahasan lain di buku ini. Pada akhir subbab, pembaca sanggup membedakan aplikasi industri (Jakarta studio) dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam keterkaitan aplikasi industri (Jakarta studio) dengan bahasan lain di buku ini.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan aplikasi industri (Jakarta studio) pada kasus nyata dalam keterkaitan aplikasi industri (Jakarta studio) dengan bahasan lain di buku ini</li>
    <li>Kerangka: motion capture merekam gerak aktor nyata; dimensi hitung terkait: pemetaan UV menentukan letak tekstur pada model</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aplikasi industri (Jakarta studio) sebagaimana dirumuskan pakem kelompok Animasi 3D: pemetaan UV menentukan letak tekstur pada model. Pembaca dikenalkan pada kosakata pokoknya — aplikasi industri (Jakarta studio) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di keterkaitan aplikasi industri (Jakarta studio) dengan bahasan lain di buku ini, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aplikasi industri (Jakarta studio) diringkas oleh pakem kelompok berikut: dua belas prinsip animasi membuat gerak meyakinkan. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aplikasi industri (Jakarta studio) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aplikasi industri (Jakarta studio) dari awal sampai akhir: rumusan soal, penerapan pakem motion capture merekam gerak aktor nyata pada aplikasi industri (Jakarta studio), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aplikasi industri (Jakarta studio) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aplikasi industri (Jakarta studio) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam keterkaitan aplikasi industri (Jakarta studio) dengan bahasan lain di buku ini. Ruang subbab berikutnya ("Batas keabsahan dan kegagalan model aplikasi industri (Jakarta studio)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, aplikasi industri (Jakarta studio) meletakkan bekal bagi seluruh rangkaian keterkaitan aplikasi industri (Jakarta studio) dengan bahasan lain di buku ini. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model aplikasi industri (Jakarta studio)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Grafika, Antarmuka, dan Multimedia ditopang oleh pakem tweening menginterpolasi gerak antar keyframe; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aplikasi industri (Jakarta studio) sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada aplikasi industri (Jakarta studio) rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam keterkaitan aplikasi industri (Jakarta studio) dengan bahasan lain di buku ini. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem dua belas prinsip animasi membuat gerak meyakinkan, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>B. Batas keabsahan dan kegagalan model aplikasi industri (Jakarta studio)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi industri (Jakarta studio) secara tepat dalam rangkaian keterkaitan aplikasi industri (Jakarta studio) dengan bahasan lain di buku ini. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok aplikasi industri (Jakarta studio) tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam keterkaitan aplikasi industri (Jakarta studio) dengan bahasan lain di buku ini</li>
    <li>Pokok kegagalan model aplikasi industri (Jakarta studio) pada subbab ini</li>
    <li>Kerangka: dua belas prinsip animasi membuat gerak meyakinkan; dimensi hitung terkait: motion capture merekam gerak aktor nyata</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi industri (Jakarta studio), dibaca persis dalam pakem kelompok Animasi 3D: motion capture merekam gerak aktor nyata. Istilah penyusunnya — aplikasi industri (Jakarta studio) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam keterkaitan aplikasi industri (Jakarta studio) dengan bahasan lain di buku ini. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: tweening menginterpolasi gerak antar keyframe. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi industri (Jakarta studio).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi industri (Jakarta studio), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang keterkaitan aplikasi industri (Jakarta studio) dengan bahasan lain di buku ini yang memuat aplikasi industri (Jakarta studio): diketahui dan ditanyakan ditulis lebih dulu, pakem pemetaan UV menentukan letak tekstur pada model diterapkan pada aplikasi industri (Jakarta studio) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi industri (Jakarta studio) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi industri (Jakarta studio), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini keterkaitan aplikasi industri (Jakarta studio) dengan bahasan lain di buku ini dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Penerapan aplikasi industri (Jakarta studio) pada kasus nyata") dan subbab berikutnya ("Pertanyaan terbuka terkait aplikasi industri (Jakarta studio)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan aplikasi industri (Jakarta studio) pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, aplikasi industri (Jakarta studio) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait aplikasi industri (Jakarta studio)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Grafika, Antarmuka, dan Multimedia, pokok ini bertumpu pada pakem graph editor menyetel kurva interpolasi antar bingkai dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>C. Pertanyaan terbuka terkait aplikasi industri (Jakarta studio)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi industri (Jakarta studio) secara tepat dalam rangkaian keterkaitan aplikasi industri (Jakarta studio) dengan bahasan lain di buku ini. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil aplikasi industri (Jakarta studio) dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait aplikasi industri (Jakarta studio) dalam keterkaitan aplikasi industri (Jakarta studio) dengan bahasan lain di buku ini</li>
    <li>Kerangka: pemetaan UV menentukan letak tekstur pada model; kerangka kerja terkait: motion capture merekam gerak aktor nyata</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi industri (Jakarta studio) dipahami mengikuti pakem kelompok Animasi 3D — skinning mengikat mesh ke rig lewat bobot verteks. Unsur istilah yang menyusunnya (aplikasi industri (Jakarta studio)) diurai lebih dulu, sebab kekeliruan pada keterkaitan aplikasi industri (Jakarta studio) dengan bahasan lain di buku ini umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi industri (Jakarta studio) bertumpu pada pakem kelompok ini: motion capture merekam gerak aktor nyata. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi industri (Jakarta studio) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi keterkaitan aplikasi industri (Jakarta studio) dengan bahasan lain di buku ini diambil kasus yang memuat aplikasi industri (Jakarta studio), lalu aplikasi industri (Jakarta studio) dikerjakan mengikuti pakem tweening menginterpolasi gerak antar keyframe sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi industri (Jakarta studio) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi industri (Jakarta studio) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam keterkaitan aplikasi industri (Jakarta studio) dengan bahasan lain di buku ini. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model aplikasi industri (Jakarta studio)") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan aplikasi industri (Jakarta studio)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model aplikasi industri (Jakarta studio)" sebagai bekal masuk; tanpa bekal itu, aplikasi industri (Jakarta studio) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan aplikasi industri (Jakarta studio)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Grafika, Antarmuka, dan Multimedia, subbab ini menempati simpul yang menghubungkan keterkaitan aplikasi industri (Jakarta studio) dengan bahasan lain di buku ini dengan pakem dua belas prinsip animasi membuat gerak meyakinkan; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>D. Teknik pengukuran yang terkait dengan aplikasi industri (Jakarta studio)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi industri (Jakarta studio) secara tepat dalam rangkaian keterkaitan aplikasi industri (Jakarta studio) dengan bahasan lain di buku ini. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil aplikasi industri (Jakarta studio) dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan aplikasi industri (Jakarta studio) dalam keterkaitan aplikasi industri (Jakarta studio) dengan bahasan lain di buku ini</li>
    <li>Kerangka: dua belas prinsip animasi membuat gerak meyakinkan; dimensi hitung terkait: pemetaan UV menentukan letak tekstur pada model</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi industri (Jakarta studio) dipahami mengikuti pakem kelompok Animasi 3D — graph editor menyetel kurva interpolasi antar bingkai. Istilah penyusunnya — aplikasi industri (Jakarta studio) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam keterkaitan aplikasi industri (Jakarta studio) dengan bahasan lain di buku ini. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi industri (Jakarta studio) bertumpu pada pakem kelompok ini: motion capture merekam gerak aktor nyata. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi industri (Jakarta studio) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi keterkaitan aplikasi industri (Jakarta studio) dengan bahasan lain di buku ini diambil kasus yang memuat aplikasi industri (Jakarta studio), lalu aplikasi industri (Jakarta studio) dikerjakan mengikuti pakem tweening menginterpolasi gerak antar keyframe sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi industri (Jakarta studio) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi industri (Jakarta studio) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam keterkaitan aplikasi industri (Jakarta studio) dengan bahasan lain di buku ini. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait aplikasi industri (Jakarta studio)") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam aplikasi industri (Jakarta studio)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait aplikasi industri (Jakarta studio)" sebagai bekal masuk; tanpa bekal itu, aplikasi industri (Jakarta studio) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam aplikasi industri (Jakarta studio)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Grafika, Antarmuka, dan Multimedia, subbab ini menempati simpul yang menghubungkan keterkaitan aplikasi industri (Jakarta studio) dengan bahasan lain di buku ini dengan pakem skinning mengikat mesh ke rig lewat bobot verteks; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada aplikasi industri (Jakarta studio), kekeliruan khas pembaca adalah tertukar antara aplikasi industri (Jakarta studio) dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>E. Perbandingan dengan pendekatan lain dalam aplikasi industri (Jakarta studio)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi industri (Jakarta studio) secara tepat dalam rangkaian keterkaitan aplikasi industri (Jakarta studio) dengan bahasan lain di buku ini. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai aplikasi industri (Jakarta studio) — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam aplikasi industri (Jakarta studio) dalam keterkaitan aplikasi industri (Jakarta studio) dengan bahasan lain di buku ini</li>
    <li>Kerangka: tweening menginterpolasi gerak antar keyframe; dimensi hitung terkait: dua belas prinsip animasi membuat gerak meyakinkan</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi industri (Jakarta studio) dipahami mengikuti pakem kelompok Animasi 3D — dua belas prinsip animasi membuat gerak meyakinkan. Unsur istilah yang menyusunnya (aplikasi industri (Jakarta studio)) diurai lebih dulu, sebab kekeliruan pada keterkaitan aplikasi industri (Jakarta studio) dengan bahasan lain di buku ini umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi industri (Jakarta studio) bertumpu pada pakem kelompok ini: graph editor menyetel kurva interpolasi antar bingkai. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi industri (Jakarta studio) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi keterkaitan aplikasi industri (Jakarta studio) dengan bahasan lain di buku ini diambil kasus yang memuat aplikasi industri (Jakarta studio), lalu aplikasi industri (Jakarta studio) dikerjakan mengikuti pakem motion capture merekam gerak aktor nyata sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi industri (Jakarta studio) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi industri (Jakarta studio) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam keterkaitan aplikasi industri (Jakarta studio) dengan bahasan lain di buku ini. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan aplikasi industri (Jakarta studio)") dan subbab berikutnya ("Sintesis sementara mengenai aplikasi industri (Jakarta studio)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan aplikasi industri (Jakarta studio)" sebagai bekal masuk; tanpa bekal itu, aplikasi industri (Jakarta studio) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai aplikasi industri (Jakarta studio)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Grafika, Antarmuka, dan Multimedia, subbab ini menempati simpul yang menghubungkan keterkaitan aplikasi industri (Jakarta studio) dengan bahasan lain di buku ini dengan pakem pemetaan UV menentukan letak tekstur pada model; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>F. Sintesis sementara mengenai aplikasi industri (Jakarta studio)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi industri (Jakarta studio) secara tepat dalam rangkaian keterkaitan aplikasi industri (Jakarta studio) dengan bahasan lain di buku ini. Pada akhir subbab, pembaca sanggup membedakan aplikasi industri (Jakarta studio) dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam keterkaitan aplikasi industri (Jakarta studio) dengan bahasan lain di buku ini.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai aplikasi industri (Jakarta studio) dalam keterkaitan aplikasi industri (Jakarta studio) dengan bahasan lain di buku ini</li>
    <li>Kerangka: skinning mengikat mesh ke rig lewat bobot verteks; kerangka kerja terkait: dua belas prinsip animasi membuat gerak meyakinkan</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi industri (Jakarta studio) dipahami mengikuti pakem kelompok Animasi 3D — skinning mengikat mesh ke rig lewat bobot verteks. Unsur istilah yang menyusunnya (aplikasi industri (Jakarta studio)) diurai lebih dulu, sebab kekeliruan pada keterkaitan aplikasi industri (Jakarta studio) dengan bahasan lain di buku ini umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi industri (Jakarta studio) bertumpu pada pakem kelompok ini: graph editor menyetel kurva interpolasi antar bingkai. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi industri (Jakarta studio) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi keterkaitan aplikasi industri (Jakarta studio) dengan bahasan lain di buku ini diambil kasus yang memuat aplikasi industri (Jakarta studio), lalu aplikasi industri (Jakarta studio) dikerjakan mengikuti pakem pemetaan UV menentukan letak tekstur pada model sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi industri (Jakarta studio) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi industri (Jakarta studio) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam keterkaitan aplikasi industri (Jakarta studio) dengan bahasan lain di buku ini. Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam aplikasi industri (Jakarta studio)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Perbandingan dengan pendekatan lain dalam aplikasi industri (Jakarta studio)" sebagai bekal masuk; tanpa bekal itu, aplikasi industri (Jakarta studio) kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal keterkaitan aplikasi industri (Jakarta studio) dengan bahasan lain di buku ini untuk dipakai pada bab berikutnya, "Sintesis dan pertanyaan terbuka: motion Capture: Mocap dan Retargeting". Dalam susunan cabang Grafika, Antarmuka, dan Multimedia, subbab ini menempati simpul yang menghubungkan keterkaitan aplikasi industri (Jakarta studio) dengan bahasan lain di buku ini dengan pakem dua belas prinsip animasi membuat gerak meyakinkan; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 18: Sintesis dan pertanyaan terbuka: motion Capture: Mocap dan Retargeting</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Motion Capture: Mocap dan Retargeting" (Bidang Ilmu Komputer, cabang Grafika, Antarmuka, dan Multimedia, kelompok Animasi 3D). Isi bab bergerak melalui pengertian sintesis dan pertanyaan terbuka buku ini dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar sintesis dan pertanyaan terbuka buku ini; Mekanisme sintesis dan pertanyaan terbuka buku ini langkah demi langkah; Penerapan sintesis dan pertanyaan terbuka buku ini pada kasus nyata. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan sintesis dan pertanyaan terbuka: motion Capture: Mocap dan Retargeting sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian sintesis dan pertanyaan terbuka buku ini dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: motion Capture: Mocap dan Retargeting. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok sintesis tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian sintesis dalam sintesis dan pertanyaan terbuka: motion Capture: Mocap dan Retargeting</li>
    <li>Pokok pertanyaan terbuka buku ini pada subbab ini</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: tweening menginterpolasi gerak antar keyframe; dimensi hitung terkait: pemetaan UV menentukan letak tekstur pada model</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: sintesis dan pertanyaan terbuka buku ini dipahami mengikuti pakem kelompok Animasi 3D — motion capture merekam gerak aktor nyata. Pembaca dikenalkan pada kosakata pokoknya — sintesis; pertanyaan terbuka buku ini — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di sintesis dan pertanyaan terbuka: motion Capture: Mocap dan Retargeting, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada sintesis dan pertanyaan terbuka buku ini bertumpu pada pakem kelompok ini: pemetaan UV menentukan letak tekstur pada model. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal sintesis dan pertanyaan terbuka buku ini dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi sintesis dan pertanyaan terbuka: motion Capture: Mocap dan Retargeting diambil kasus yang memuat sintesis, lalu sintesis dan pertanyaan terbuka buku ini dikerjakan mengikuti pakem tweening menginterpolasi gerak antar keyframe sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data sintesis dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga sintesis dan pertanyaan terbuka buku ini harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam sintesis dan pertanyaan terbuka: motion Capture: Mocap dan Retargeting. Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, sintesis dan pertanyaan terbuka buku ini meletakkan bekal bagi seluruh rangkaian sintesis dan pertanyaan terbuka: motion Capture: Mocap dan Retargeting. Ke depan, hasilnya diteruskan ke "Besaran penentu dan hubungan dasar sintesis dan pertanyaan terbuka buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Grafika, Antarmuka, dan Multimedia, subbab ini menempati simpul yang menghubungkan sintesis dan pertanyaan terbuka: motion Capture: Mocap dan Retargeting dengan pakem dua belas prinsip animasi membuat gerak meyakinkan; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar sintesis dan pertanyaan terbuka buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: motion Capture: Mocap dan Retargeting. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok sintesis tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam sintesis dan pertanyaan terbuka: motion Capture: Mocap dan Retargeting</li>
    <li>Pokok hubungan dasar sintesis pada subbab ini</li>
    <li>Pokok pertanyaan terbuka buku ini pada subbab ini</li>
    <li>Kerangka: pemetaan UV menentukan letak tekstur pada model; dimensi hitung terkait: dua belas prinsip animasi membuat gerak meyakinkan</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti sintesis dan pertanyaan terbuka buku ini sebagaimana dirumuskan pakem kelompok Animasi 3D: motion capture merekam gerak aktor nyata. Unsur istilah yang menyusunnya (sintesis; pertanyaan terbuka buku ini) diurai lebih dulu, sebab kekeliruan pada sintesis dan pertanyaan terbuka: motion Capture: Mocap dan Retargeting umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur sintesis dan pertanyaan terbuka buku ini diringkas oleh pakem kelompok berikut: skinning mengikat mesh ke rig lewat bobot verteks. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi sintesis dan pertanyaan terbuka buku ini pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus sintesis dari awal sampai akhir: rumusan soal, penerapan pakem tweening menginterpolasi gerak antar keyframe pada sintesis dan pertanyaan terbuka buku ini, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data sintesis yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang sintesis dan pertanyaan terbuka buku ini dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini sintesis dan pertanyaan terbuka: motion Capture: Mocap dan Retargeting dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pengertian sintesis dan pertanyaan terbuka buku ini dan kedudukannya dalam bab ini") dan subbab berikutnya ("Mekanisme sintesis dan pertanyaan terbuka buku ini langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian sintesis dan pertanyaan terbuka buku ini dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, sintesis dan pertanyaan terbuka buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Mekanisme sintesis dan pertanyaan terbuka buku ini langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Grafika, Antarmuka, dan Multimedia ditopang oleh pakem pemetaan UV menentukan letak tekstur pada model; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil sintesis dan pertanyaan terbuka buku ini sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada sintesis dan pertanyaan terbuka buku ini rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam sintesis dan pertanyaan terbuka: motion Capture: Mocap dan Retargeting. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem skinning mengikat mesh ke rig lewat bobot verteks, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>C. Mekanisme sintesis dan pertanyaan terbuka buku ini langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: motion Capture: Mocap dan Retargeting. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai sintesis — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme sintesis dalam sintesis dan pertanyaan terbuka: motion Capture: Mocap dan Retargeting</li>
    <li>Pokok pertanyaan terbuka buku ini langkah demi langkah pada subbab ini</li>
    <li>Kerangka: dua belas prinsip animasi membuat gerak meyakinkan; kerangka kerja terkait: pemetaan UV menentukan letak tekstur pada model</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah sintesis dan pertanyaan terbuka buku ini, dibaca persis dalam pakem kelompok Animasi 3D: motion capture merekam gerak aktor nyata. Istilah penyusunnya — sintesis; pertanyaan terbuka buku ini — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam sintesis dan pertanyaan terbuka: motion Capture: Mocap dan Retargeting. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: graph editor menyetel kurva interpolasi antar bingkai. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks sintesis dan pertanyaan terbuka buku ini.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada sintesis dan pertanyaan terbuka buku ini, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang sintesis dan pertanyaan terbuka: motion Capture: Mocap dan Retargeting yang memuat sintesis: diketahui dan ditanyakan ditulis lebih dulu, pakem tweening menginterpolasi gerak antar keyframe diterapkan pada sintesis dan pertanyaan terbuka buku ini baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada sintesis diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada sintesis dan pertanyaan terbuka buku ini, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini sintesis dan pertanyaan terbuka: motion Capture: Mocap dan Retargeting dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar sintesis dan pertanyaan terbuka buku ini") dan subbab berikutnya ("Penerapan sintesis dan pertanyaan terbuka buku ini pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar sintesis dan pertanyaan terbuka buku ini" sebagai bekal masuk; tanpa bekal itu, sintesis dan pertanyaan terbuka buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan sintesis dan pertanyaan terbuka buku ini pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Grafika, Antarmuka, dan Multimedia, pokok ini bertumpu pada pakem skinning mengikat mesh ke rig lewat bobot verteks dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada sintesis dan pertanyaan terbuka buku ini ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (graph editor menyetel kurva interpolasi antar bingkai); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>D. Penerapan sintesis dan pertanyaan terbuka buku ini pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: motion Capture: Mocap dan Retargeting. Pada akhir subbab, pembaca sanggup membedakan sintesis dari pertanyaan terbuka buku ini dan memilih pendekatan yang tepat untuk masing-masing di dalam sintesis dan pertanyaan terbuka: motion Capture: Mocap dan Retargeting.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan sintesis dalam sintesis dan pertanyaan terbuka: motion Capture: Mocap dan Retargeting</li>
    <li>Pokok pertanyaan terbuka buku ini pada kasus nyata pada subbab ini</li>
    <li>Kerangka: graph editor menyetel kurva interpolasi antar bingkai; dimensi hitung terkait: tweening menginterpolasi gerak antar keyframe</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah sintesis dan pertanyaan terbuka buku ini, dibaca persis dalam pakem kelompok Animasi 3D: motion capture merekam gerak aktor nyata. Pembaca dikenalkan pada kosakata pokoknya — sintesis; pertanyaan terbuka buku ini — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di sintesis dan pertanyaan terbuka: motion Capture: Mocap dan Retargeting, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: graph editor menyetel kurva interpolasi antar bingkai. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks sintesis dan pertanyaan terbuka buku ini.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada sintesis dan pertanyaan terbuka buku ini, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang sintesis dan pertanyaan terbuka: motion Capture: Mocap dan Retargeting yang memuat sintesis: diketahui dan ditanyakan ditulis lebih dulu, pakem pemetaan UV menentukan letak tekstur pada model diterapkan pada sintesis dan pertanyaan terbuka buku ini baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada sintesis diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada sintesis dan pertanyaan terbuka buku ini, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam sintesis dan pertanyaan terbuka: motion Capture: Mocap dan Retargeting. Ruang subbab sebelumnya ("Mekanisme sintesis dan pertanyaan terbuka buku ini langkah demi langkah") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme sintesis dan pertanyaan terbuka buku ini langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, sintesis dan pertanyaan terbuka buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan sintesis dan pertanyaan terbuka buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Grafika, Antarmuka, dan Multimedia, pokok ini bertumpu pada pakem dua belas prinsip animasi membuat gerak meyakinkan dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada sintesis dan pertanyaan terbuka buku ini ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (graph editor menyetel kurva interpolasi antar bingkai); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>E. Teknik pengukuran yang terkait dengan sintesis dan pertanyaan terbuka buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: motion Capture: Mocap dan Retargeting. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil sintesis dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan sintesis dalam sintesis dan pertanyaan terbuka: motion Capture: Mocap dan Retargeting</li>
    <li>Pokok pertanyaan terbuka buku ini pada subbab ini</li>
    <li>Kerangka: graph editor menyetel kurva interpolasi antar bingkai; kerangka kerja terkait: motion capture merekam gerak aktor nyata</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah sintesis dan pertanyaan terbuka buku ini, dibaca persis dalam pakem kelompok Animasi 3D: motion capture merekam gerak aktor nyata. Pembaca dikenalkan pada kosakata pokoknya — sintesis; pertanyaan terbuka buku ini — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di sintesis dan pertanyaan terbuka: motion Capture: Mocap dan Retargeting, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: dua belas prinsip animasi membuat gerak meyakinkan. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks sintesis dan pertanyaan terbuka buku ini.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada sintesis dan pertanyaan terbuka buku ini, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang sintesis dan pertanyaan terbuka: motion Capture: Mocap dan Retargeting yang memuat sintesis: diketahui dan ditanyakan ditulis lebih dulu, pakem tweening menginterpolasi gerak antar keyframe diterapkan pada sintesis dan pertanyaan terbuka buku ini baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada sintesis diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada sintesis dan pertanyaan terbuka buku ini, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam sintesis dan pertanyaan terbuka: motion Capture: Mocap dan Retargeting. Ruang subbab sebelumnya ("Penerapan sintesis dan pertanyaan terbuka buku ini pada kasus nyata") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan sintesis dan pertanyaan terbuka buku ini pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, sintesis dan pertanyaan terbuka buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam sintesis dan pertanyaan terbuka buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Grafika, Antarmuka, dan Multimedia, pokok ini bertumpu pada pakem skinning mengikat mesh ke rig lewat bobot verteks dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada sintesis dan pertanyaan terbuka buku ini ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (dua belas prinsip animasi membuat gerak meyakinkan); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>F. Perbandingan dengan pendekatan lain dalam sintesis dan pertanyaan terbuka buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: motion Capture: Mocap dan Retargeting. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai sintesis — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam sintesis dalam sintesis dan pertanyaan terbuka: motion Capture: Mocap dan Retargeting</li>
    <li>Pokok pertanyaan terbuka buku ini pada subbab ini</li>
    <li>Kerangka: dua belas prinsip animasi membuat gerak meyakinkan; dimensi hitung terkait: pemetaan UV menentukan letak tekstur pada model</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti sintesis dan pertanyaan terbuka buku ini sebagaimana dirumuskan pakem kelompok Animasi 3D: motion capture merekam gerak aktor nyata. Istilah penyusunnya — sintesis; pertanyaan terbuka buku ini — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam sintesis dan pertanyaan terbuka: motion Capture: Mocap dan Retargeting. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur sintesis dan pertanyaan terbuka buku ini diringkas oleh pakem kelompok berikut: graph editor menyetel kurva interpolasi antar bingkai. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi sintesis dan pertanyaan terbuka buku ini pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus sintesis dari awal sampai akhir: rumusan soal, penerapan pakem tweening menginterpolasi gerak antar keyframe pada sintesis dan pertanyaan terbuka buku ini, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data sintesis yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang sintesis dan pertanyaan terbuka buku ini dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam sintesis dan pertanyaan terbuka: motion Capture: Mocap dan Retargeting. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan sintesis dan pertanyaan terbuka buku ini" sebagai bekal masuk; tanpa bekal itu, sintesis dan pertanyaan terbuka buku ini kehilangan titik berangkatnya. Sebagai subbab penutup, pokok ini menjadi bekal akhir buku dan jembatan ke buku lain dalam kelompok Animasi 3D. Kedudukan subbab ini pada cabang Grafika, Antarmuka, dan Multimedia ditopang oleh pakem dua belas prinsip animasi membuat gerak meyakinkan; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil sintesis dan pertanyaan terbuka buku ini sebagai bahan mentahnya.</p>

  </details>

</details>
